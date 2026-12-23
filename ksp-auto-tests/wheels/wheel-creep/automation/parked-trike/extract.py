"""Extracts the results of "Checking the culprit: a trike parked across a slope" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py parked-trike-fix.txt parked-trike-fix.log.gz > out.md

First the table the page shows, a row per stage (the first seconds, the next 5 minutes, the 5 minutes after): the
heading on the navball at its end and how far the trike turned during it, the share of the samples its three tyres all
touch the ground, the share of its weight they carry, its tilt at its end, when it went over, and its speed over the
ground over its last 10 s. Then a section the page does not show (validate.py reads both): what KSP.log says, the
samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.extract_main(wheelcreep.TRIKE)
