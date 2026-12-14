"""Extracts the results of "Parallax: a rock that comes and goes" from the raw log of run.py and its KSP.log, as
Markdown.

    python extract.py flips-parallax-colliders-stock.txt flips-parallax-colliders-stock.log.gz > out.md

Save by save: the loads with the rock and without it (the colliders of Parallax near the kerbal fewer than at most for
that save), then load by load. Then a section the page does not show, for the claims only (validate.py reads both): the vessel at each load,
what KSP.log says of this mod and of the loads, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_flips(sys.argv[1], sys.argv[2])
