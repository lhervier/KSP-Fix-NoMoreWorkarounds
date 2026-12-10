"""Extracts the results of "The map view" from the raw log of run.py and the KSP.log of its session, as Markdown.

    python extract.py ../../non-regression/stock/the-map-view/stock.txt ../../non-regression/stock/the-map-view/stock.log.gz > out.md

First the tables the page shows: the deck under the rover (Difference, the collision surface minus the height KSP
computes, in millimetres) before each opening of the map, while it is open and after it is closed; how far the rover
moved while the map was open; the spread over the readings. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): what KSP.log says, the lines of the KSC at logLevel = Debug by
opening of the map, and each reading as it was read. Python 3 alone.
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
    statics.extract_map_view(options.raw, options.log)
