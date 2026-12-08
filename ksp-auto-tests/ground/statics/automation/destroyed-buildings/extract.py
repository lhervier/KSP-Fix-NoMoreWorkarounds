"""Extracts the results of "Destroyed buildings" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py ../../non-regression/stock/destroyed-buildings/career-stock.txt ../../non-regression/stock/destroyed-buildings/career-stock.log.gz > out.md

First the tables the page shows: the launchpad or the runway under the craft at each arrival (Difference, the
collision surface minus the height KSP computes, in millimetres) and the VAB then, the spread on each, and the VAB and
its menu step by step. Then a section the page does not show, for the non-regression tests only (validate.py reads
both): what KSP.log says, flight by flight, its errors, and each reading as it was read. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("raw", help="the raw log of run.py")
    parser.add_argument("log", help="the KSP.log of its session (plain or .gz)")
    options = parser.parse_args()
    statics.extract_destroyed_buildings(options.raw, options.log)
