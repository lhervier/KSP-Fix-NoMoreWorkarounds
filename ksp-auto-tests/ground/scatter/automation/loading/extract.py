"""Extracts the results of "Checking the scatter: loading the same save" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py ../../checking/loading/loads-stock.txt ../../checking/loading/loads-stock.log.gz > out.md

First the tables the page shows: the object of scatter followed, the nearest to the craft, then for each series, Kerbin
and the Mun, its line after each load: its root point against the centre of the body and the ground under it, and the
range of each over the loads. Then a section the page does not show, for the non-regression tests only (validate.py
reads both): what the protocol did, what KSP.log says of this mod, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_loads(sys.argv[1], sys.argv[2])
