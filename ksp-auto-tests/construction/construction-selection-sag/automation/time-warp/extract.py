"""Extracts the results of "Checking a selected part through a time warp" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py ../../checking/time-warp/time-warp-stock.txt ../../checking/time-warp/time-warp-stock.log.gz > out.md

First the table the page shows: for each gesture, how far the XL girder rises above flat once the save is loaded,
with the short girder selected, after the warp, once released and once the game saved is loaded again; how many of
the short girder's colliders are triggers while selected and once released. Then a section the page does not show,
for the non-regression tests only (validate.py reads both): what KSP.log says, the click on the girder and the tools
the game was on, the warps, the waits. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionselectionsag  # noqa: E402

if __name__ == "__main__":
    constructionselectionsag.extract(sys.argv[1], sys.argv[2])
