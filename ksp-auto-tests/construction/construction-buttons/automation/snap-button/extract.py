"""Extracts the results of "Checking the snap button" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py ../../checking/snap-button/snap-button-stock.txt
        ../../checking/snap-button/snap-button-stock.log.gz > out.md

First the tables the page shows; then a section the page does not show, for the non-regression tests only
(validate.py reads both): what KSP.log says, the parts of each craft, the clicks, the run. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionbuttons  # noqa: E402

if __name__ == "__main__":
    constructionbuttons.extract(sys.argv[1], sys.argv[2], constructionbuttons.SNAP_PAGE)
