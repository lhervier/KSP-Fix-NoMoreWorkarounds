"""Extracts the results of "Checking the culprit: a crane parked on the Mun" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py parked-crane-fix.txt parked-crane-fix.log.gz > out.md

First the table the page shows, a row per stage (the first 2 minutes, the next 2, the 2 after): how far the crane moved
over the ground, how fast, towards which bearing, how far it turned, the share of the samples its six tyres all touch
the ground, the share of its weight they carry, its parts. Then two tables of its six wheels: how they
really move against what their velocity says, and their loads and the forces of their tyres. Then a section the page
does not show (validate.py reads them all): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import phantomslide  # noqa: E402

if __name__ == "__main__":
    phantomslide.extract_main(phantomslide.CRANE)
