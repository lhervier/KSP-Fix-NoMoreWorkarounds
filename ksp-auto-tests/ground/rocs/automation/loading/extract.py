"""Extracts the results of "Checking the ROCs: loading the same save" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py ../../checking/loading/loads-stock.txt ../../checking/loading/loads-stock.log.gz > out.md

First the tables the page shows, those of the loading page of the ground, one column for the Mun: Moved, one row per
load, marked where KSP moved the kerbal itself; the spread of On rails and Settled set against the step of a float at
that distance from the centre of the body; Difference (the collision surface under the kerbal minus the height KSP
computes), with its spread and that of the height KSP computes. Then a section the page does not show, for the
non-regression tests only (validate.py reads both), with what this mod writes about the surface features. Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rocs  # noqa: E402

if __name__ == "__main__":
    rocs.extract_loads(sys.argv[1], sys.argv[2])
