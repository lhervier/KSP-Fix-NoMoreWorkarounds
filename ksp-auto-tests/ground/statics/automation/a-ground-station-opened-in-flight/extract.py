"""Extracts the results of "Kerbal Konstructs: a ground station opened in flight" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-fix.txt ../../non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-fix.log.gz > out.md

First the tables the page shows: where the first CommNet hop of the pod goes, and its length, before the station is
opened and once it is; how far the station stands from the pod, when Kerbal Konstructs added it to CommNet, whether
this mod had its static out of its sphere then, what it did with it within a second after, and what it did with the
KSC. Then a section the page does not show, for the non-regression tests only (validate.py reads both): the protocol,
what KSP.log says, its errors after the station was added, and the versions of Kerbal Konstructs. Python 3 alone.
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
    statics.extract_ground_station_opened(options.raw, options.log)
