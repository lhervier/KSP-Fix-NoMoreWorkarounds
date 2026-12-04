"""Extracts the results of "Checking the culprit: switching to a craft far away" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/switching/switches-stock.txt ../../checking/switching/switches-stock.log.gz > out.md

First the tables the page shows: the capsule, Moved once the switch has handed it to physics, round by round; the
ground, Difference (the collision surface minus the height KSP computes) as the save opens and after the switch; the
spreads over the whole series, against the step of a float there. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): what KSP.log says of this mod, and each line of the protocol with
the craft flown when it was recorded. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_switches(sys.argv[1], sys.argv[2])
