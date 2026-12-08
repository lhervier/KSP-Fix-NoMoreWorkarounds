"""Extracts the results of "Time warp", in flight, from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py ../../non-regression/stock/time-warp/in-flight-kk-stock.txt ../../non-regression/stock/time-warp/in-flight-kk-stock.log.gz > out.md

First the tables the page of time warp shows: the launch pad under the capsule at each reading (Difference, the
collision surface minus the height KSP computes, in millimetres) and how far it moved between them; the pass. Then a
section the page does not show, for the non-regression tests only (validate.py reads both): what KSP.log says, by
phase of the run (before the rover is launched, the pass, after it, as KSP quits), the errors before the rover, the
versions of the mods of Kerbal Konstructs, and each reading as it was read. Python 3 alone.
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
    rover = os.path.splitext(os.path.basename(statics.LAUNCHED[statics.TIME_WARP_IN_FLIGHT][0]))[0]
    statics.extract_time_warp_in_flight(options.raw, options.log, rover)
