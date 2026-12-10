"""Extracts the results of "BurstPQS: the campaigns, the statics" (scene changes) from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../non-regression/burst-pqs/the-campaigns/scenes-burstpqs-career-stock.txt ../../non-regression/burst-pqs/the-campaigns/scenes-burstpqs-career-stock.log.gz > out.md

First the tables of the scene changes page: the launchpad or the runway under the craft at each arrival, the spread
on each, and the buildings of the space centre, each opened and what closed it, as extracted for that page. Then the
section that page does not show, for the non-regression tests only (validate.py reads both), and in it what this
test adds: what BurstPQS and this mod's Terrain fix say in KSP.log of the terrain of Kerbin and the Mun, the
versions of BurstPQS and of what it requires, and each error or exception before the run quits KSP, with whether
this mod shows in its stack. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("raw", help="the raw log of run.py")
    parser.add_argument("log", help="the KSP.log of its session (plain or .gz)")
    options = parser.parse_args()
    statics.extract_scene_changes(options.raw, options.log)
    statics.extract_burstpqs(options.log, statics.CAMPAIGNS_BODIES)
