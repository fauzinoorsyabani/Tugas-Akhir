"""
Legacy ETL Entry-Point Wrapper (Delegated to Governed Scripts/run_etl.py)
=========================================================================
Maintains backward compatibility for workflows invoking Scripts/ETL/run_etl.py
while enforcing portable paths, chronological Dim_Waktu keys, 0-orphan Dim_Prodi,
and the 6-rule blocking ETL data quality assertion suite.
"""

import os
import sys

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PARENT_SCRIPTS = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.insert(0, PARENT_SCRIPTS)

from run_etl import run_etl


if __name__ == "__main__":
    run_etl()
