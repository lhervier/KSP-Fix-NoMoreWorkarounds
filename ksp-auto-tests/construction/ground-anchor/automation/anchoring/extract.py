"""Extracts the results of "Checking the anchor: anchoring a base" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py anchoring-stock.txt anchoring-stock.log.gz > out.md

First the tables the page shows: the anchor alone and the anchor with a battery, each when deployed and at each load:
Moved (KSP Diag - Landed Vessel) and its height above the ground (Settled less the radius of Kerbin, less the ground
under it read by KSP Diag - Terrain Height). Then a section the page does not show, for the non-regression tests only
(validate.py reads both): what KSP.log says, the waits, the anchors deployed, the battery. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.extract_main(groundanchor.ANCHORING)
