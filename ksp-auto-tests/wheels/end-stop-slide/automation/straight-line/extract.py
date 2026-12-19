"""Extracts the results of "A rover driving in a straight line" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py straight-line-stock.txt straight-line-stock.log.gz > out.md

First the tables the page shows: how far the rover turned in 30 s, its fastest turn, how often a wheel left the ground, its speed at
the end. Then a section the page does not show (validate.py reads both): what
KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.extract_main(endstopslide.STRAIGHT)
