"""Extracts the results of "Checking ports that align by themselves" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py auto-align-fix.txt auto-align-fix.log.gz > out.md

First the tables the page shows: the ports, from the docking to the end of their alignment, and the camera. Then a
section the page does not show, for the non-regression tests only (validate.py reads both): what KSP.log says of this
mod, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dockingsnap  # noqa: E402

if __name__ == "__main__":
    dockingsnap.extract_auto(sys.argv[1], sys.argv[2])
