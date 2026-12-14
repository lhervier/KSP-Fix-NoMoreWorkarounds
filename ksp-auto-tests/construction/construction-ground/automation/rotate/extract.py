"""Extracts the results of "Checking the ground: turning a part into it" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py ../../checking/rotate/rotate-stock.txt ../../checking/rotate/rotate-stock.log.gz > out.md

First the tables the page shows: the gizmos (asked, and how far the segment went or turned); the tilt of each part of
the base at the start, after the gizmos, released, and loaded again; how much each turned since it was placed; the
anchor at both loads (KSP Diag - Landed Vessel). Then a section the page does not show, for the non-regression tests
only (validate.py reads both): what KSP.log says, the clicks, the waits, the edited save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionground  # noqa: E402

if __name__ == "__main__":
    constructionground.extract(sys.argv[1], sys.argv[2])
