"""Extracts the results of "Real Solar System: a CommNet ground station" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py ../../non-regression/real-solar-system/a-commnet-ground-station/rss-fix.txt ../../non-regression/real-solar-system/a-commnet-ground-station/rss-fix.log.gz > out.md

First the tables the page shows: at each reading, how far the rover stands from the station, the length of its first
CommNet hop, the first minus the second, and whether this mod has the station out of its sphere then; when this mod
took the station out and put it back; whether the ground threw the rover on the way, where, and how the drive after it
ended. Then a section the page does not show, for the non-regression tests only
(validate.py reads both): the protocol, what KSP.log says, its errors, the versions of the mods of Real Solar System,
and each reading as it was read. Python 3 alone.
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
    statics.extract_commnet_station(options.raw, options.log)
