"""Extracts the results of "Checking the scatter: in flight" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py ../../checking/flight/flight-stock.txt ../../checking/flight/flight-stock.log.gz > out.md

First the tables the page shows: at each record of the flight, the object of scatter followed and its root point above
the ground as it is pinned, 1 s and 4 s later, and the range of the three. Then a section the page does not show, for
the non-regression tests only (validate.py reads both): what the protocol did, what KSP.log says of this mod, the
versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_flight(sys.argv[1], sys.argv[2])
