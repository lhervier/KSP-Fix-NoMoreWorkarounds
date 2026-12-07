"""Extracts the results of "Checking the ground: in flight" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py ../../checking/flight/flight-kerbin-stock.txt ../../checking/flight/flight-kerbin-stock.log.gz > out.md

First the tables the page shows: the flight (its Logs, how high and fast it went, how often the world moved, the
body and the step of a float there), then the quads of the highest level, the four measures of quads.py in
millimetres. Then a section the page does not show, for the non-regression tests only (validate.py reads both): what
KSP.log says of this mod, and each Log. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_flight(sys.argv[1], sys.argv[2])
