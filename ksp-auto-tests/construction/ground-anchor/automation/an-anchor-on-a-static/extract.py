"""Extracts the results of "An anchor on a static" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py an-anchor-on-a-static-stock.txt an-anchor-on-a-static-stock.log.gz > out.md

First the tables the page shows: for each runway, the height of each anchor above the runway when deployed and at each
load (Settled of KSP Diag - Landed Vessel less the radius of Kerbin, less the runway under it read by KSP Diag - Terrain
Height), and how far the runway under the anchor alone moved. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): what KSP.log says, the waits, the anchors taken from the cabin and
deployed, the batteries. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.extract_main(groundanchor.STATIC)
