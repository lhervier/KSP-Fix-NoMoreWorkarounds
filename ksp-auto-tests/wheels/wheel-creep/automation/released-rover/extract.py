"""Extracts the results of "Checking the culprit: a rover rolling in a hollow" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py released-rover-fix.txt released-rover-fix.log.gz > out.md

First the tables the page shows: a row per stage (5 s brakes on, the 25 s after they are released), the heading on the
navball at its end and how far the rover turned during it, the share of the samples its six tyres all touch the
ground, the share of its weight they carry, its tilt, and its speed over the ground; then its turn and its speed every
5 s once released, and how far it turned as it went through rest. Then a section the page does not show (validate.py
reads both): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.extract_main(wheelcreep.ROVER)
