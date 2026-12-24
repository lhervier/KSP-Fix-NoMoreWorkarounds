"""Extracts the results of "Checking the culprit: a rocket on its legs, on grass" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py legs-on-grass-fix.txt legs-on-grass-fix.log.gz > out.md

First the table the page shows, a row per load: the slope under the vessel, how far it slides in a minute, its speed at
the end, the share of its weight its four legs carry, how many are on the ground at the end, how far Valentina moved,
its parts. Then how far it has slid every ten seconds. Then a section the page does not show (validate.py reads them
all): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terraingrip  # noqa: E402

if __name__ == "__main__":
    terraingrip.extract_main(terraingrip.GRASS)
