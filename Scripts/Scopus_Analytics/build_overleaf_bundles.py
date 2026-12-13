r"""
1-Click Ready-to-Upload Overleaf .zip Bundle Packager (Papers 1, 2, and 3)
==========================================================================
Packages each manuscript's Overleaf-ready .tex file (renamed to main.tex inside
the archive for immediate Overleaf auto-compilation) together with 100% of its
referenced figures/*.png images and official publisher class/bibliography assets
(sn-jnl.cls, sn-basic.bst, sn-apacite.bst, sn-bibliography.bib, IEEEtran.cls,
IEEEtran.bst), asserting zero missing \includegraphics paths.
"""

import os
import re
import zipfile

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
MS_ROOT = os.path.join(PROJECT_ROOT, "Skripsi", "Jurnal", "Publikasi_Jurnal_AJSTD", "Scopus_BI_Manuscript")
OFF_ROOT = os.path.join(MS_ROOT, "Official_Submissions")
OUT_ZIP_DIR = os.path.join(MS_ROOT, "Overleaf_Bundles")

BUNDLES = [
    (
        "Paper1_AJSTD_Overleaf_Bundle.zip",
        MS_ROOT,
        os.path.join(MS_ROOT, "05_Manuscript_AJSTD_Overleaf.tex"),
        [],
    ),
    (
        "Paper1_SpringerNature_EAIT_Official_snjnl.zip",
        MS_ROOT,
        os.path.join(OFF_ROOT, "Paper1_SpringerNature_EAIT_LaTeX", "main.tex"),
        [
            os.path.join(OFF_ROOT, "Paper1_SpringerNature_EAIT_LaTeX", "sn-jnl.cls"),
            os.path.join(OFF_ROOT, "Paper1_SpringerNature_EAIT_LaTeX", "sn-basic.bst"),
            os.path.join(OFF_ROOT, "Paper1_SpringerNature_EAIT_LaTeX", "sn-apacite.bst"),
            os.path.join(OFF_ROOT, "Paper1_SpringerNature_EAIT_LaTeX", "sn-bibliography.bib"),
        ],
    ),
    (
        "Paper2_SpringerNature_ISeB_Official_snjnl.zip",
        os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI"),
        os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "main.tex"),
        [
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-jnl.cls"),
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-basic.bst"),
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-apacite.bst"),
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-bibliography.bib"),
        ],
    ),
    (
        "Paper2_Springer_JIOS_Overleaf_Bundle.zip",
        os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI"),
        os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI", "03_Paper2_Overleaf_Springer_JIOS.tex"),
        [
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-jnl.cls"),
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-basic.bst"),
            os.path.join(OFF_ROOT, "Paper2_SpringerNature_ISeB_LaTeX", "sn-apacite.bst"),
            os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI", "sn-bibliography.bib"),
        ],
    ),
    (
        "Paper3_IEEEtran_Overleaf_Bundle.zip",
        os.path.join(MS_ROOT, "Paper3_IEEE_Conference_Optimization"),
        os.path.join(OFF_ROOT, "Paper3_IEEE_Conference", "main.tex"),
        [
            os.path.join(OFF_ROOT, "Paper3_IEEE_Conference", "IEEEtran.cls"),
            os.path.join(OFF_ROOT, "Paper3_IEEE_Conference", "IEEEtran.bst"),
        ],
    ),
]


def build_bundles():
    os.makedirs(OUT_ZIP_DIR, exist_ok=True)
    built = []
    for zip_name, fig_base_dir, tex_path, extra_assets in BUNDLES:
        with open(tex_path, "r", encoding="utf-8") as f:
            tex_src = f.read()

        # Extract all \includegraphics[...]{path} references
        fig_refs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex_src)
        assert len(fig_refs) > 0, f"No figures found in {tex_path}"

        zip_path = os.path.join(OUT_ZIP_DIR, zip_name)
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            # Store as main.tex at root of archive for instant Overleaf build!
            zf.write(tex_path, arcname="main.tex")
            for asset in extra_assets:
                assert os.path.exists(asset), f"Missing publisher asset for {zip_name}: {asset}"
                zf.write(asset, arcname=os.path.basename(asset))
            for rel_fig in fig_refs:
                abs_fig = os.path.join(fig_base_dir, rel_fig.replace("/", os.sep))
                assert os.path.exists(abs_fig), f"Missing figure referenced by {tex_path}: {abs_fig}"
                zf.write(abs_fig, arcname=rel_fig.replace("\\", "/"))

        sz_kb = os.path.getsize(zip_path) // 1024
        print(
            f"[BUNDLE OK] {zip_name} ({sz_kb:,} KB) -> main.tex + "
            f"{len(extra_assets)} assets + {len(fig_refs)} verified figures"
        )
        built.append((zip_path, len(fig_refs)))
    return built


if __name__ == "__main__":
    build_bundles()
