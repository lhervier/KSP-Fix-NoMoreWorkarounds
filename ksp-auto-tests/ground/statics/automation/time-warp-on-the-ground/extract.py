"""Extracts the results of "Time warp", on the ground, from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py ../../non-regression/stock/time-warp/on-the-ground-stock.txt ../../non-regression/stock/time-warp/on-the-ground-stock.log.gz > out.md
    python extract.py on-the-ground-stock.txt on-the-ground-stock.log.gz --images <the Screenshots folder of KSP> > out.md

First the tables the page of time warp shows: the deck under the rover at each reading (Difference, the collision
surface minus the height KSP computes, in millimetres) with the time, the spread over the readings, and the time warp
itself. Then the screenshots the page of the lights of the KSC shows: with --images, it copies those the raw log names
from that folder into the folder of images of that page; without, it shows those already there. Then a section the
pages do not show, for the non-regression tests only (validate.py reads both): what KSP.log says, and each reading as
it was read. Python 3 alone.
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
    parser.add_argument("--images", help="the Screenshots folder of the KSP the run played in: copy them from there")
    options = parser.parse_args()
    statics.extract_time_warp(options.raw, options.log, options.images)
