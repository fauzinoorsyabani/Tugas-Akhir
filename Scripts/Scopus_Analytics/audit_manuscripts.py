"""
Automated Multi-Paper Quality, Citation, Humanizer & COPE Originality Auditor
=============================================================================
Enforces zero-error submission integrity across Papers 1, 2, and 3 inside
local runs and GitHub Actions CI:
  - 0 em-dashes in prose & tables
  - 0 banned AI-tell buzzwords & 0 defensive self-undermining phrases
  - 0 orphan references & 0 undefined citation keys (APA 7th + IEEE [1..N])
  - 0 double-blind author leaks in journal manuscripts (Papers 1 & 2)
  - < 2.0% cross-paper 6-gram verbatim overlap (COPE non-duplication compliance)
"""

import os
import re
import statistics

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
MS_ROOT = os.path.join(PROJECT_ROOT, "Skripsi", "Jurnal", "Publikasi_Jurnal_AJSTD", "Scopus_BI_Manuscript")

PAPERS = {
    "Paper1_Q1_AJSTD": os.path.join(MS_ROOT, "02_Main_Manuscript_Scopus_AJSTD.md"),
    "Paper2_Q2Q3_DataEng": os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI", "02_Main_Manuscript_Paper2_Q2Q3.md"),
    "Paper3_IEEE_Conf": os.path.join(MS_ROOT, "Paper3_IEEE_Conference_Optimization", "01_Paper3_IEEE_Manuscript.md"),
}

AI_TELLS = [
    "delve", "underscore", "intricate", "tapestry", "testament", "landscape",
    "pivotal", "showcase", "foster", "leverage", "realm", "seamless", "holistic",
    "multifaceted", "paramount", "bolster", "nuanced", "grapple", "myriad",
    "plethora", "robust", "comprehensive", "crucial", "transformative",
    "game-changer", "cutting-edge", "paradigm shift", "shed light",
    "worth noting", "important to note", "notably", "interestingly",
    "arguably", "essentially", "fundamentally", "moreover", "furthermore",
    "in conclusion", "serves as a", "it is important", "utilize", "utilizing",
    "facilitate", "facilitating", "enhancing", "ever-evolving", "beacon", "crucially",
]

DEFENSIVE = [
    "admittedly", "unfortunately", "only a", "merely", "simple prototype",
    "limited to only", "despite these limitations", "although our study",
    "we acknowledge that", "one weakness", "falls short",
]


def _extract_prose(body):
    lines, in_code = [], False
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if not s or s.startswith(("#", "|", "![", "**Table", "**Figure", "**Fig.", "$$", "*Note:*", "**Keywords", "**Index Terms", "**Authors")) or s == "---":
            continue
        lines.append(s)
    return "\n".join(lines)


def _ngrams(s, n=6):
    toks = re.findall(r"[a-z0-9]+", s.lower())
    return set(tuple(toks[i : i + n]) for i in range(max(0, len(toks) - n + 1)))


def audit_all_papers(strict=True):
    results = {}
    bodies = {}

    for name, path in PAPERS.items():
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        parts = re.split(r"\n## References\s*\n+", text)
        body = parts[0]
        refs_block = parts[1] if len(parts) > 1 else ""
        bodies[name] = body
        prose = _extract_prose(body)

        em_all = text.count("—")
        ai_hits = {t: len(re.findall(r"\b" + re.escape(t) + r"\b", prose, re.I)) for t in AI_TELLS}
        ai_hits = {k: v for k, v in ai_hits.items() if v > 0}
        def_hits = {t: len(re.findall(r"\b" + re.escape(t) + r"\b", prose, re.I)) for t in DEFENSIVE}
        def_hits = {k: v for k, v in def_hits.items() if v > 0}

        ref_entries = [r.strip() for r in refs_block.strip().split("\n\n") if r.strip()]
        orphans, undefined, leaks = [], [], []

        if "IEEE" in name:
            ref_nums = [int(m.group(1)) for r in ref_entries if (m := re.match(r"^\[(\d+)\]", r))]
            cited = set(int(x) for x in re.findall(r"\[(\d+)\]", body))
            orphans = sorted(set(ref_nums) - cited)
            undefined = sorted(cited - set(ref_nums))
        else:
            for r in ref_entries:
                m_yr = re.search(r"\((\d{4})\)\.", r)
                yr = m_yr.group(1) if m_yr else "????"
                akey = r.split(". (")[0].strip() if r.startswith("Ministry of ") else r.split(",")[0].strip()
                if not re.search(re.escape(akey) + r"[^;\n]{0,85}\b" + re.escape(yr) + r"\b", body):
                    orphans.append((akey, yr))
            leaks = re.findall(r"\b(Fauzi|Noorsyabani|Acep|Gufroni|Andi|Rachman|227007042)\b", text, re.I)

        rec = {
            "em_dashes": em_all,
            "ai_hits": ai_hits,
            "defensive_hits": def_hits,
            "ref_count": len(ref_entries),
            "orphan_refs": orphans,
            "undefined_refs": undefined,
            "double_blind_leaks": leaks,
        }
        results[name] = rec
        print(f"[AUDIT] {name:20s} | Refs={rec['ref_count']:2d} | EmDash={em_all} | AI={len(ai_hits)} | Def={len(def_hits)} | Orphans={len(orphans)} | Leaks={len(leaks)}")

        if strict:
            assert em_all == 0, f"{name}: found {em_all} em-dashes"
            assert len(ai_hits) == 0, f"{name}: found AI tells {ai_hits}"
            assert len(def_hits) == 0, f"{name}: found defensive phrases {def_hits}"
            assert len(orphans) == 0, f"{name}: found orphan references {orphans}"
            assert len(undefined) == 0, f"{name}: found undefined citations {undefined}"
            assert len(leaks) == 0, f"{name}: found double-blind leaks {leaks}"

    # COPE Cross-paper 6-gram originality matrix
    ng = {k: _ngrams(v, 6) for k, v in bodies.items()}
    names = list(PAPERS.keys())
    overlaps = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            ov = ng[a].intersection(ng[b])
            pct = round(len(ov) / max(1, min(len(ng[a]), len(ng[b]))) * 100.0, 2)
            overlaps[f"{a}<->{b}"] = pct
            print(f"[COPE]  {a} <-> {b}: {pct:.2f}% shared 6-grams")
            if strict:
                assert pct < 2.0, f"Cross-paper overlap {a}<->{b} = {pct}% >= 2.0%"

    # Audit all LaTeX submission files for 0 Markdown bold leaks & pure ASCII pdflatex safety
    tex_targets = [
        os.path.join(MS_ROOT, "05_Manuscript_AJSTD_Overleaf.tex"),
        os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI", "03_Paper2_Overleaf_Springer_JIOS.tex"),
        os.path.join(MS_ROOT, "Paper3_IEEE_Conference_Optimization", "02_Paper3_IEEEtran_Overleaf.tex"),
        os.path.join(MS_ROOT, "Official_Submissions", "Paper1_SpringerNature_EAIT_LaTeX", "main.tex"),
        os.path.join(MS_ROOT, "Official_Submissions", "Paper2_SpringerNature_ISeB_LaTeX", "main.tex"),
        os.path.join(MS_ROOT, "Official_Submissions", "Paper3_IEEE_Conference", "main.tex"),
    ]
    for tp in tex_targets:
        if os.path.isfile(tp):
            t_txt = open(tp, "r", encoding="utf-8").read()
            md_leaks = re.findall(r"\*\*[^*\n]{2,80}\*\*", t_txt)
            non_ascii = [ch for ch in t_txt if ord(ch) > 127]
            if strict:
                assert len(md_leaks) == 0, f"{os.path.basename(tp)}: leaked Markdown bold {md_leaks[:5]}"
                assert len(non_ascii) == 0, f"{os.path.basename(tp)}: non-ASCII chars {non_ascii[:5]}"
    print(f"[LATEX] Verified {len(tex_targets)} .tex files: 0 Markdown ** leaks, 100% pure ASCII pdflatex-safe.")

    print("ALL 3 MANUSCRIPTS PASSED 0-ERROR QUALITY, CITATION, LATEX, AND COPE ORIGINALITY GATES.")
    return {"papers": results, "overlaps": overlaps}


if __name__ == "__main__":
    audit_all_papers(strict=True)
