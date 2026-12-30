"""Extracts the results of "Checking the culprit: a landing leg swung against a fuel tank" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py tank-graze-stock.txt tank-graze-stock.log.gz > out.md

First the tables the page shows: per trial, its top speed, whether the foot touched and its parts; over the trials, how many broke apart and the top speeds. Then a section the page does not show (validate.py reads both): what KSP.log says,
the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels  # noqa: E402

if __name__ == "__main__":
    lightvessels.extract_main(lightvessels.TANK)
