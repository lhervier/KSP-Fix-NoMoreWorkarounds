"""Extracts the results of "Checking parts lying alone: loading the same save" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/loading/loads-fix.txt ../../checking/loading/loads-fix.log.gz > out.md

First the tables the page shows: Highest and Moved, one row per load, one column per part. Then a section the page
does not show, for the non-regression tests only (validate.py reads both): which of this mod's fixes KSP.log says
were installed, and for each load the time the parts took to come to rest and whether each wheel touched the
ground. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import loneparts  # noqa: E402

if __name__ == "__main__":
    loneparts.extract_loads(sys.argv[1], sys.argv[2])
