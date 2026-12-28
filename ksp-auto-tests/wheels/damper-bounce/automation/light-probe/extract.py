"""Extracts the results of "Checking the culprit: a light probe on the runway" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py light-probe-stock.txt light-probe-stock.log.gz > out.md

First the tables the page shows: how often no leg touched the ground, its top speed and its parts at the end. Then a section the page does not show (validate.py reads both): what KSP.log says,
the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels  # noqa: E402

if __name__ == "__main__":
    lightvessels.extract_main(lightvessels.PROBE)
