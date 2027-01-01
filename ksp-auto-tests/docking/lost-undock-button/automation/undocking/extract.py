"""Extracts the results of "Checking the undocking of several pairs" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py undocking-fix.txt undocking-fix.log.gz > out.md

First the table the page shows: the ports of the pair left, once the first one is undocked. Then a section the page does not
show, for the non-regression tests only (validate.py reads both): what KSP.log says, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lostundock  # noqa: E402

if __name__ == "__main__":
    lostundock.extract_undocking(sys.argv[1], sys.argv[2])
