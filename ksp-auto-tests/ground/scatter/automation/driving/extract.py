"""Extracts the results of "Checking the scatter: driving on while the world moves" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/driving/moves-stock.txt ../../checking/driving/moves-stock.log.gz > out.md

First the tables the page shows: for each load, the object of scatter followed and how its root point, the ground under
it and the gap between them changed across the move of the origin of the world, and between the records after and again,
with no move. Then a section the page does not show, for the non-regression tests only (validate.py reads both): what
the protocol did, what KSP.log says of this mod, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_moves(sys.argv[1], sys.argv[2])
