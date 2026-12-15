"""Extracts the results of "Checking the snapping: two arms sagging each its own way" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/two-arms/two-arms-stock.txt ../../checking/two-arms/two-arms-stock.log.gz > out.md

First the tables the page shows: the clicks (how far each moved its TD-12), and how each TD-12 sits on its tank at
the start and after the clicks on each (along the arm, aside its axis, the angle between their nodes). Then a section
the page does not show, for the non-regression tests only (validate.py reads both): what KSP.log says, the clicks on
the parts and the gizmo's space, the waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionsnap  # noqa: E402

if __name__ == "__main__":
    constructionsnap.extract_two_arms(sys.argv[1], sys.argv[2])
