"""Extracts the results of "Checking the culprit: a rover lowered onto its wheels on Eve" from the raw log of run.py and
the KSP.log of its session, as Markdown.

    python extract.py hinge-rover-stock.txt hinge-rover-stock.log.gz > out.md

First the table the page shows: for each scene, the top speed over the ground, the share of the time off the ground, the
top speed over the last seconds, the highest the vessel rose over its altitude at the start, and its parts kept. Then a
section the page does not show (validate.py reads both): what KSP.log says, the samples taken, the window of the
KAL-1000 once played. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402

if __name__ == "__main__":
    damperbounce.extract_main(damperbounce.HINGE)
