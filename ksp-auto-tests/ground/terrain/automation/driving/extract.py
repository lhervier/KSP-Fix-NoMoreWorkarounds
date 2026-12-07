"""Extracts the results of "Checking the ground: driving on while the world moves" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/driving/shifts-kerbin-stock.txt ../../checking/driving/shifts-kerbin-stock.log.gz > out.md

First the tables the page shows: across each shift of the floating origin, on the same spot, how much the ground under
the rover moved (the collision surface a ray hits), how much the height KSP computes there changed, and Difference (the
first minus the second); then the figures over the series, against the step of a float there. Then a section the page does not show,
for the non-regression tests only (validate.py reads both): what KSP.log says of this mod, and each line of the
protocol as Diag FloatingOrigin read it. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_shifts(sys.argv[1], sys.argv[2])
