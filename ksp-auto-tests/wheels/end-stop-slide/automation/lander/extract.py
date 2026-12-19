"""Extracts the results of "Checking the culprit: a lander dropped onto its end-stops" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py lander-stock.txt lander-stock.log.gz > out.md

First the tables the page shows: its speed at the touch, the fastest it went back up, how often a leg rested on its end-stop and how
often no leg touched the ground over the first 3 s, then at rest the share of its weight the feet read, how far it
turned, its top speed over the last 10 s and its parts. Then a section the page does not show (validate.py reads both): what
KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.extract_main(endstopslide.LANDER_PAGE)
