"""
IEEE Xplore Developer API v1 Client & Reference Verification Utility
====================================================================
Implements official IEEE Xplore API endpoints documented at:
  https://developer.ieee.org/docs

Supported IEEE Xplore APIs:
  1. Metadata Search API  : https://ieeexploreapi.ieee.org/api/v1/search/articles
     (Simple fielded search, Boolean logic, filtering, sorting, and paging)
  2. DOI Metadata API     : Batch lookup of up to 25 DOIs per call
  3. Open Access Full-Text: https://ieeexploreapi.ieee.org/api/v1/search/document/{article_number}/fulltext

Security & Credentials:
  - Reads IEEE_API_KEY from environment or ~/.env (never prints or logs keys).
  - Register a free developer key at: https://developer.ieee.org/member/register

Usage Examples:
  # Search IEEE Xplore Metadata API with Boolean query
  python Scripts/Scopus_Analytics/ieee_xplore_api_client.py search ^
      --query '("business intelligence" AND "higher education")' ^
      --start-year 2018 --max-records 10

  # Verify all 10.1109/* DOIs in the portfolio reference registry via IEEE API
  python Scripts/Scopus_Analytics/ieee_xplore_api_client.py verify-registry

  # Look up specific IEEE DOIs and export BibTeX / APA / IEEE citation strings
  python Scripts/Scopus_Analytics/ieee_xplore_api_client.py doi ^
      10.1109/ACCESS.2024.3475577 10.1109/ACCESS.2021.3096662 --format bibtex
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.parse
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

import requests

IEEE_ARTICLES_ENDPOINT = "https://ieeexploreapi.ieee.org/api/v1/search/articles"
IEEE_FULLTEXT_ENDPOINT = "https://ieeexploreapi.ieee.org/api/v1/search/document/{article_number}/fulltext"

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
DEFAULT_REGISTRY = (
    PROJECT_ROOT
    / "Skripsi"
    / "Jurnal"
    / "Publikasi_Jurnal_AJSTD"
    / "Scopus_BI_Manuscript"
    / "verified_references_scite_scispace.json"
)


def load_ieee_api_key(env_var: str = "IEEE_API_KEY") -> Optional[str]:
    """Load IEEE_API_KEY safely from environment or ~/.env without exposing it."""
    val = os.environ.get(env_var)
    if val and val.strip():
        return val.strip()

    for candidate in (Path.home() / ".env", PROJECT_ROOT / ".env"):
        if candidate.is_file():
            try:
                for line in candidate.read_text(encoding="utf-8").splitlines():
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    k, v = line.split("=", 1)
                    if k.strip() == env_var and v.strip():
                        return v.strip().strip('"').strip("'")
            except OSError:
                continue
    return None


class IEEEXploreClient:
    """Thin, rate-limit-aware wrapper for the official IEEE Xplore REST API v1."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        timeout: int = 30,
        min_interval_sec: float = 0.25,
    ) -> None:
        self.api_key = api_key or load_ieee_api_key()
        if not self.api_key:
            raise RuntimeError(
                "IEEE_API_KEY not found in environment or ~/.env.\n"
                "1. Register a free developer account at https://developer.ieee.org/member/register\n"
                "2. Create an application to obtain an API key (Metadata Search + DOI + Open Access).\n"
                "3. Save IEEE_API_KEY securely to ~/.env without pasting it into chat."
            )
        self.timeout = timeout
        self.min_interval_sec = min_interval_sec
        self._last_call = 0.0
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json", "User-Agent": "TugasAkhir-IEEE-Client/1.0"})

    def _throttle(self) -> None:
        elapsed = time.monotonic() - self._last_call
        if elapsed < self.min_interval_sec:
            time.sleep(self.min_interval_sec - elapsed)
        self._last_call = time.monotonic()

    def _get(self, url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        self._throttle()
        payload = {k: v for k, v in params.items() if v is not None and v != ""}
        payload["apikey"] = self.api_key
        payload.setdefault("format", "json")
        resp = self.session.get(url, params=payload, timeout=self.timeout)
        if resp.status_code == 403:
            raise RuntimeError(
                "IEEE Xplore API returned HTTP 403 (Forbidden). "
                "Verify that your IEEE_API_KEY is active and within its daily quota (200 calls/day default)."
            )
        resp.raise_for_status()
        return resp.json()

    def search_metadata(
        self,
        querytext: Optional[str] = None,
        *,
        article_title: Optional[str] = None,
        abstract: Optional[str] = None,
        author: Optional[str] = None,
        affiliation: Optional[str] = None,
        publication_title: Optional[str] = None,
        index_terms: Optional[str] = None,
        content_type: Optional[str] = None,
        start_year: Optional[int] = None,
        end_year: Optional[int] = None,
        open_access: Optional[bool] = None,
        max_records: int = 25,
        start_record: int = 1,
        sort_field: Optional[str] = None,
        sort_order: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Query the IEEE Xplore Metadata Search API (supports simple & Boolean search)."""
        params: Dict[str, Any] = {
            "querytext": querytext,
            "article_title": article_title,
            "abstract": abstract,
            "author": author,
            "affiliation": affiliation,
            "publication_title": publication_title,
            "index_terms": index_terms,
            "content_type": content_type,
            "start_year": start_year,
            "end_year": end_year,
            "open_access": "True" if open_access is True else ("False" if open_access is False else None),
            "max_records": min(max(1, int(max_records)), 200),
            "start_record": max(1, int(start_record)),
            "sort_field": sort_field,
            "sort_order": sort_order,
        }
        return self._get(IEEE_ARTICLES_ENDPOINT, params)

    def lookup_dois(self, dois: Iterable[str]) -> List[Dict[str, Any]]:
        """Query metadata & abstracts for DOIs via the IEEE DOI API (batches of up to 25)."""
        clean = [
            d.strip().replace("https://doi.org/", "").replace("http://doi.org/", "")
            for d in dois
            if d and d.strip()
        ]
        articles: List[Dict[str, Any]] = []
        for idx in range(0, len(clean), 25):
            batch = clean[idx : idx + 25]
            data = self._get(IEEE_ARTICLES_ENDPOINT, {"doi": ",".join(batch), "max_records": 25})
            articles.extend(data.get("articles", []))
        return articles

    def get_open_access_fulltext(self, article_number: str) -> str:
        """Fetch full-text XML for an Open Access article via IEEE Open Access API."""
        self._throttle()
        url = IEEE_FULLTEXT_ENDPOINT.format(article_number=urllib.parse.quote(str(article_number)))
        resp = self.session.get(url, params={"apikey": self.api_key}, timeout=self.timeout)
        resp.raise_for_status()
        return resp.text


def _extract_authors(article: Dict[str, Any]) -> List[str]:
    authors_obj = article.get("authors") or {}
    raw = authors_obj.get("authors") if isinstance(authors_obj, dict) else []
    return [a.get("full_name", "").strip() for a in raw if a.get("full_name")]


def format_ieee_citation(article: Dict[str, Any], index: int = 1) -> str:
    """Format an IEEE Xplore API article record into IEEE conference/journal citation style."""
    authors = _extract_authors(article)
    if len(authors) == 2:
        author_str = f"{authors[0]} and {authors[1]}"
    elif len(authors) > 2:
        author_str = ", ".join(authors[:-1]) + ", and " + authors[-1]
    else:
        author_str = authors[0] if authors else "Unknown Author"
    title = article.get("title", "").strip().rstrip(".")
    venue = article.get("publication_title", "").strip()
    year = article.get("publication_year", "")
    vol = article.get("volume", "")
    issue = article.get("issue", "")
    sp = article.get("start_page", "")
    ep = article.get("end_page", "")
    doi = article.get("doi", "").strip()
    ctype = (article.get("content_type") or "").lower()

    parts = [f'[{index}] {author_str}, "{title},"']
    if "conference" in ctype:
        parts.append(f"in *{venue}*,")
    else:
        parts.append(f"*{venue}*,")
    if vol:
        parts.append(f"vol. {vol},")
    if issue:
        parts.append(f"no. {issue},")
    if sp and ep:
        parts.append(f"pp. {sp}--{ep},")
    elif sp:
        parts.append(f"p. {sp},")
    if year:
        parts.append(f"{year},")
    if doi:
        parts.append(f"doi: {doi}.")
    return " ".join(parts).replace(",.", ".")


def format_bibtex(article: Dict[str, Any]) -> str:
    """Format an IEEE Xplore API article record as an ASCII BibTeX entry."""
    authors = _extract_authors(article)
    first_surname = authors[0].split()[-1] if authors else "IEEE"
    year = str(article.get("publication_year") or "0000")
    key = f"{first_surname}{year}IEEE"
    ctype = (article.get("content_type") or "").lower()
    entry_type = "inproceedings" if "conference" in ctype else "article"
    venue_field = "booktitle" if entry_type == "inproceedings" else "journal"
    sp = article.get("start_page", "")
    ep = article.get("end_page", "")
    pages = f"{sp}--{ep}" if sp and ep else sp

    lines = [
        f"@{entry_type}{{{key},",
        f"  author  = {{{' and '.join(authors)}}},",
        f"  title   = {{{article.get('title', '').strip()}}},",
        f"  {venue_field} = {{{article.get('publication_title', '').strip()}}},",
        f"  year    = {{{year}}},",
    ]
    if article.get("volume"):
        lines.append(f"  volume  = {{{article['volume']}}},")
    if article.get("issue"):
        lines.append(f"  number  = {{{article['issue']}}},")
    if pages:
        lines.append(f"  pages   = {{{pages}}},")
    if article.get("doi"):
        lines.append(f"  doi     = {{{article['doi']}}},")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("}")
    return "\n".join(lines)


def verify_registry_ieee_dois(registry_path: Path = DEFAULT_REGISTRY) -> Dict[str, Any]:
    """Verify all 10.1109/* DOIs in verified_references_scite_scispace.json via IEEE DOI API."""
    data = json.loads(registry_path.read_text(encoding="utf-8"))
    ieee_dois: List[str] = []
    for bucket in data.values():
        if isinstance(bucket, list):
            for rec in bucket:
                doi = (rec.get("doi") or "").strip()
                if doi.lower().startswith("10.1109/"):
                    ieee_dois.append(doi)
    ieee_dois = sorted(set(ieee_dois))
    client = IEEEXploreClient()
    articles = client.lookup_dois(ieee_dois)
    found_map = {(a.get("doi") or "").lower(): a for a in articles}
    report = {
        "total_ieee_dois_in_registry": len(ieee_dois),
        "verified_via_ieee_api": len(found_map),
        "missing": [d for d in ieee_dois if d.lower() not in found_map],
        "records": [
            {
                "doi": a.get("doi"),
                "article_number": a.get("article_number"),
                "title": a.get("title"),
                "publication_title": a.get("publication_title"),
                "publication_year": a.get("publication_year"),
                "citing_paper_count": a.get("citing_paper_count"),
                "access_type": a.get("access_type"),
                "html_url": a.get("html_url"),
                "pdf_url": a.get("pdf_url"),
            }
            for a in articles
        ],
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="IEEE Xplore Developer API v1 CLI Client")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Run Metadata Search API query")
    p_search.add_argument("--query", required=True, help="Boolean or free-text querytext")
    p_search.add_argument("--title", default=None, help="Filter by article_title")
    p_search.add_argument("--content-type", default=None, help="Journals, Conferences, Books, etc.")
    p_search.add_argument("--start-year", type=int, default=None)
    p_search.add_argument("--end-year", type=int, default=None)
    p_search.add_argument("--max-records", type=int, default=10)
    p_search.add_argument("--sort-field", default=None)
    p_search.add_argument("--sort-order", default=None, choices=["asc", "desc"])
    p_search.add_argument("--format", default="summary", choices=["summary", "ieee", "bibtex", "json"])

    p_doi = sub.add_parser("doi", help="Lookup metadata for up to 25 DOIs via IEEE DOI API")
    p_doi.add_argument("dois", nargs="+", help="One or more 10.1109/... DOIs")
    p_doi.add_argument("--format", default="summary", choices=["summary", "ieee", "bibtex", "json"])

    p_ver = sub.add_parser("verify-registry", help="Verify all 10.1109/* DOIs in manuscript registry")
    p_ver.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    p_ver.add_argument("--out", type=Path, default=None, help="Optional JSON output path")

    args = parser.parse_args()
    try:
        if args.command == "verify-registry":
            rep = verify_registry_ieee_dois(args.registry)
            text = json.dumps(rep, indent=2, ensure_ascii=False)
            if args.out:
                args.out.write_text(text, encoding="utf-8")
                print(f"[IEEE API] Verified {rep['verified_via_ieee_api']}/{rep['total_ieee_dois_in_registry']} IEEE DOIs -> {args.out}")
            else:
                print(text)
            return 0

        client = IEEEXploreClient()
        if args.command == "search":
            res = client.search_metadata(
                querytext=args.query,
                article_title=args.title,
                content_type=args.content_type,
                start_year=args.start_year,
                end_year=args.end_year,
                max_records=args.max_records,
                sort_field=args.sort_field,
                sort_order=args.sort_order,
            )
            articles = res.get("articles", [])
        else:
            articles = client.lookup_dois(args.dois)

        if args.format == "json":
            print(json.dumps(articles, indent=2, ensure_ascii=False))
        elif args.format == "bibtex":
            for a in articles:
                print(format_bibtex(a))
                print()
        elif args.format == "ieee":
            for i, a in enumerate(articles, 1):
                print(format_ieee_citation(a, i))
        else:
            for i, a in enumerate(articles, 1):
                print(
                    f"[{i}] ({a.get('publication_year')}) {a.get('title')} | "
                    f"{a.get('publication_title')} | DOI: {a.get('doi')} | "
                    f"Cites: {a.get('citing_paper_count')} | URL: {a.get('html_url')}"
                )
        return 0
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
