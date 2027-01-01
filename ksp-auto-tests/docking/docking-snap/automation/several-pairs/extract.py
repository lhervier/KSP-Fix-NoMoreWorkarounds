"""Extracts the results of "Checking several pairs of ports at once" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py several-pairs-fix.txt several-pairs-fix.log.gz > out.md

First the tables the page shows: every pair of ports, once docked and at the end, and the pair left when the first one is
undocked. Then a section the page does not show, for the non-regression tests only (validate.py reads both): what
KSP.log says of this mod, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dockingsnap  # noqa: E402

if __name__ == "__main__":
    dockingsnap.extract_pairs(sys.argv[1], sys.argv[2])
