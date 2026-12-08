"""Extracts the results of "Checking the statics: loading the same save" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py ../../checking/loading/loads-stock.txt ../../checking/loading/loads-stock.log.gz > out.md

First the tables the page shows: Settled, one row per load, the craft on the ground, the craft on the runway and the
step between them, with their spread; the spread of On rails; Moved; Ground under craft, the same three columns, and
the spread of the height KSP computes; on the Mun, the spreads again from the second load on, and the colliders of the
statics not on at every reading. Then a section the page does not show, for validate.py. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.extract_loads(sys.argv[1], sys.argv[2], versions=statics.KK_VERSIONS)
