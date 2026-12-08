"""Extracts the results of "Real Solar System: the runway fix" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py ../../non-regression/real-solar-system/the-runway-fix/runway-rss-stock.txt ../../non-regression/real-solar-system/the-runway-fix/runway-rss-stock.log.gz > out.md

First the tables the page shows: by load, the deck before the edge between End09 and Section4 and past it (Difference,
the collision surface minus the height KSP computes, in millimetres), the step between them and the colliders of the
runway that were on; the spread over the loads; across each move of the world, whether the world moved and how much the
deck under the rover moved. Then a section the page does not show, for the non-regression tests only (validate.py
reads both): what KSP.log says of this mod and of Real Solar System, the versions, and each line of the protocol.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.extract_runway_fix(sys.argv[1], sys.argv[2])
