"""Extracts the results of "Kerbal Planetary Base Systems: landing legs" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py landing-legs-kpbs-stock.txt landing-legs-kpbs-stock.log.gz > out.md

First the table of the landers, a row per launch and place: altitude, drift, how far it goes up and down, lean, legs on
the ground, their springs and compression, how high the collider of their feet is above the ground and what carries it.
Then a section the page does not show (validate.py reads both): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.extract_legs_main()
