"""Extracts the results of "Checking the anchor: below 50 frames per second" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py below-50-frames-per-second-stock.txt below-50-frames-per-second-stock.log.gz > out.md

First the tables the page shows: the base at each of the ten loads: Moved (KSP Diag - Landed Vessel), in thousandths of
a millimetre, and its height above the ground. Then a section the page does not show, for the non-regression tests only
(validate.py reads both): what KSP.log says, the waits, the frame rate. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.extract_main(groundanchor.BELOW_50)
