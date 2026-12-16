"""Extracts the results of "Checking a kerbal walking off a crane after holding a part" from the raw log of run.py
and the KSP.log of its session, as Markdown.

    python extract.py ../../checking/walk-off/walk-off-stock.txt ../../checking/walk-off/walk-off-stock.log.gz > out.md

First the tables the page shows: for each gesture, the count of Harraud's contact with the panel he stands on, his
height above the ground, and whether he counts as landed: standing once loaded, the part in hand, the part dropped,
once walked off the crane and 10 s later. Then a section the page does not show, for the non-regression tests only
(validate.py reads both): what KSP.log says, the parts of each craft once loaded, the click on the part, his
inventory, where the part was dropped and the tool the game was on, how the walk ended, the waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionairwalk  # noqa: E402

if __name__ == "__main__":
    constructionairwalk.extract(sys.argv[1], sys.argv[2])
