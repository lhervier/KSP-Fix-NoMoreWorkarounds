"""Extracts the results of "Checking a part in hand through a time warp" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py ../../checking/time-warp/time-warp-stock.txt ../../checking/time-warp/time-warp-stock.log.gz > out.md

First the tables the page shows: for each gesture and each rover, how far its farthest physicsless part went from
where it sat once the save was loaded, then how many left their place and how many are gone from the rover, with the
ladder in hand (or nothing, for the control), after the warp, once released and once the game saved is loaded again.
Then a section the page does not show, for the non-regression tests only (validate.py reads both): what KSP.log says,
the parts of each rover once loaded, the click on the ladder and the tool the game was on, the warps, the waits.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionwarpfall  # noqa: E402

if __name__ == "__main__":
    constructionwarpfall.extract(sys.argv[1], sys.argv[2])
