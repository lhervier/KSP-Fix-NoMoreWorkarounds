"""Extracts the results of "A rover and a crane turning", from the raw log of run.py and its KSP.log, as Markdown.

    python extract.py turning-stock.txt turning-stock.log.gz > out.md

First the table the page shows: the radius of each turn against the one geometry gives, how far the wheels point from
it, how far the craft turned, its speed at the end, the sideways force of its tyres. Then the angle of each wheel, and
a section the page does not show (validate.py reads both): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import steeringscrub  # noqa: E402

if __name__ == "__main__":
    steeringscrub.extract_main(steeringscrub.TURNING)
