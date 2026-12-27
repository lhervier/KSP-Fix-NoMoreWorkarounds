"""Extracts the results of "Checking the culprit: a plane loaded in the air" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py loaded-in-flight-mechjeb-stock.txt loaded-in-flight-mechjeb-stock.log.gz > out.md

First the tables the page shows: the landing (its speeds, the time back in the air, how far the gears are pushed in), the
spring of each gear one physics step before the touch, and the vertical speed at the first steps. Then a section the page
does not show (validate.py reads both): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.extract_main(fixedtuning.PLANE)
