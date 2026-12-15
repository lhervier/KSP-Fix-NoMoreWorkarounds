"""Extracts the results of "Checking a foot switched between tools" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py ../../checking/tool-switch/tool-switch-stock.txt ../../checking/tool-switch/tool-switch-stock.log.gz > out.md

First the table the page shows: for each gesture, how far the pod leans before it, how many of the foot's colliders
are triggers once it is released and after Bill stepped into the stand, and how far the pod leans then. Then a section
the page does not show, for the non-regression tests only (validate.py reads both): what KSP.log says, the click on
the foot and the tools the game was on, Bill's step, the waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructioncollider  # noqa: E402

if __name__ == "__main__":
    constructioncollider.extract(sys.argv[1], sys.argv[2])
