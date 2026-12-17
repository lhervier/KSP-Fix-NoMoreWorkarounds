"""Extracts the results of "Checking an engineer attaching a part, in French" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/weld/weld-stock.txt ../../checking/weld/weld-stock.log.gz > out.md

First the tables the page shows: Bill's states after the click that attaches the cone, each with when it starts and
ends; whether he turned to the cone, how long he welded it, and how many times KSP.log reads "Kerbal is not an
engineer!". Then a section the page does not show, for the non-regression tests only (validate.py reads both): what
KSP.log says, the parts of each craft, the cone picked and attached, the waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionlaser  # noqa: E402

if __name__ == "__main__":
    constructionlaser.extract(sys.argv[1], sys.argv[2])
