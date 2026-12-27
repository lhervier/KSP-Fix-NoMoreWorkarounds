"""Extracts the results of "Integration: a rover on a truck" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py rover-on-a-truck-fix.txt rover-on-a-truck-fix.log.gz > out.md

The table the page shows, scene by scene: whether the rover is still on the deck, how far it slid and leaned, how fast
the truck went, the parts of each. Then what the page does not show (validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rovertruck  # noqa: E402

if __name__ == "__main__":
    rovertruck.extract_main()
