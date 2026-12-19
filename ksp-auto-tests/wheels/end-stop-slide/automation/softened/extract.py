"""Extracts the results of "Checking the culprit: a rover softened onto its end-stops" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py softened-stock.txt softened-stock.log.gz > out.md

First the tables the page shows: for each step, the springs set, the deepest compression of a wheel (1 on its end-stop), the load of
the wheels, the share of the rover's weight the tyres read and its top speed, over the last 2 s of the step. Then a section the page does not show (validate.py reads both): what
KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.extract_main(endstopslide.SOFTENED)
