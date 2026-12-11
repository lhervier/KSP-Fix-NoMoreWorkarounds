"""Extracts the results of "Checking the scatter density: back from a beach" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py beach-stock.txt beach-stock.log.gz > out.md

First the tables the page shows: the three stops, with the objects of scatter listed at each; then the objects listed
at home, each found again or not home again, and how much higher or lower against the ground. Then a section the page
does not show, for the non-regression tests only (validate.py reads both): every stop reached, how far apart the two
visits home put the pod, what KSP.log says of this mod, the versions. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatterdensity  # noqa: E402

if __name__ == "__main__":
    scatterdensity.extract_beach(sys.argv[1], sys.argv[2])
