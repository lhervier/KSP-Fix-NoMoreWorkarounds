"""Extracts the results of "Checking autostruts across the ports" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py autostruts-fix.txt autostruts-fix.log.gz > out.md

First the tables the page shows: the dockings, the autostruts that go across the ports once docked, and with this mod
the alignments. Then a section the page does not show, for the non-regression tests only (validate.py reads both): the
gap between the docking nodes over each alignment, what KSP.log says of this mod, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dockingsnap  # noqa: E402

if __name__ == "__main__":
    dockingsnap.extract_autostruts(sys.argv[1], sys.argv[2])
