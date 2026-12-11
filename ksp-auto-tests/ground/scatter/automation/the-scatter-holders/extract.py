"""Extracts the results of "The scatter holders" from the raw log of run.py and the KSP.log of its session, as Markdown.

    python extract.py holders-stock.txt holders-stock.log.gz > out.md

First the tables the page shows: the four visits, with the objects of scatter listed at each; then, for each point,
the objects of its first visit, each found again or not at the second, and how much higher or lower against the
ground. Then a section the page does not show, for the non-regression tests only (validate.py reads both): every
visit reached, how far apart the two visits of each point put the pod, what KSP.log says of this mod, the versions.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_holders(sys.argv[1], sys.argv[2])
