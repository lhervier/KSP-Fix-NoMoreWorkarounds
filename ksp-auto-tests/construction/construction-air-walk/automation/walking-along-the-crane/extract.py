"""Extracts the results of "Walking along the crane" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py walking-along-the-crane-stock.txt walking-along-the-crane-stock.log.gz > out.md

First the table the page shows: at each step, the parts Harraud touches with the count of each contact, his height
above the ground, whether he counts as landed, and his state. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): what KSP.log says, the craft once loaded, the wait. Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionairwalk  # noqa: E402

if __name__ == "__main__":
    constructionairwalk.extract_walk(sys.argv[1], sys.argv[2])
