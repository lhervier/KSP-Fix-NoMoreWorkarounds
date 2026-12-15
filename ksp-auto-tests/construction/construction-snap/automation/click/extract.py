"""Extracts the results of "Checking the snapping: a click on a handle in Absolute mode" from the raw log of run.py and
the KSP.log of its session, as Markdown.

    python extract.py ../../checking/click/click-stock.txt ../../checking/click/click-stock.log.gz > out.md

First the tables the page shows: the clicks (how far each moved or turned the TD-12), and how the TD-12 sits on its
tank at the start, after the Move click, loaded again, and after the Rotate click (along the arm, aside its axis, the
angle between their nodes). Then a section the page does not show, for the non-regression tests only (validate.py
reads both): what KSP.log says, the clicks on the part and the gizmo's space, the waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionsnap  # noqa: E402

if __name__ == "__main__":
    constructionsnap.extract(sys.argv[1], sys.argv[2])
