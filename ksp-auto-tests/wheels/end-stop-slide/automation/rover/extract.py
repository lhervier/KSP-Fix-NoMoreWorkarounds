"""Extracts the results of "Checking the culprit: a rover on its end-stops" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py rover-stock.txt rover-stock.log.gz > out.md

First the tables the page shows: on flat ground above 20 m/s, the share of the rover's weight the tyres read, its speed across its
heading and the angle between them; on the slope, the share of the weight, its top speed, how far it turned, its top
speed over the last 10 s, its parts. Then a section the page does not show (validate.py reads both): what
KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.extract_main(endstopslide.ROVER_PAGE)
