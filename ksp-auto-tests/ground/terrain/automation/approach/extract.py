"""Extracts the results of "Checking the culprit: coming back to a craft left parked" from the raw log of run.py and
the KSP.log of its session, as Markdown.

    python extract.py ../../checking/approach/trips-stock.txt ../../checking/approach/trips-stock.log.gz > out.md

First the tables the page shows: the craft, Moved once physics has taken it over again, round trip by round trip;
the ground, Difference (the collision surface minus the height KSP computes) before each round trip, back in range
and once settled; the spreads over the whole series, against the step of a float there. Then a section the page does
not show, for the non-regression tests only (validate.py reads both): what KSP.log says of this mod, and each line
of the protocol with the distance it was recorded at. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_trips(sys.argv[1], sys.argv[2])
