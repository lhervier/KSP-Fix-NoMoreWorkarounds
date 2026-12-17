"""Extracts the results of "Checking a part hidden while it touches another" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/over-the-window/over-the-window-stock.txt
        ../../checking/over-the-window/over-the-window-stock.log.gz > out.md

First the tables the page shows: for each gesture, the jetpack at its first spot, over the window and back on the
grass (whether it shows, whether the game would place it there, what it is listed as touching); then what the click
on the grass left in hand, and the jetpack on the ground. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): what KSP.log says, the parts of each craft, the jetpack taken, the
waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionpanelhover  # noqa: E402

if __name__ == "__main__":
    constructionpanelhover.extract(sys.argv[1], sys.argv[2])
