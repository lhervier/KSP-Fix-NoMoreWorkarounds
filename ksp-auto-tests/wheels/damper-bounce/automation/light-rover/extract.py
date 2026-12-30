"""Extracts the results of "Checking the culprit: a light rover on Eve" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py light-rover-stock.txt light-rover-stock.log.gz > out.md

First the tables the page shows: how often no wheel touched the ground, its top speed, its top speed over the last 10 s and its parts. Then a section the page does not show (validate.py reads both): what KSP.log says,
the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels  # noqa: E402

if __name__ == "__main__":
    lightvessels.extract_main(lightvessels.ROVER)
