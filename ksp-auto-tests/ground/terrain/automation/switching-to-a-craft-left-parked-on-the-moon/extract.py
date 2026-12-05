"""Extracts the results of "Real Solar System: switching to a craft left parked, on the Moon" from the raw log of
run.py and the KSP.log of its session, as Markdown.

    python extract.py switches-rss-stock.txt switches-rss-stock.log.gz > out.md

First the tables of "Checking the culprit: switching to a craft far away", line 1 left out (the capsule is not loaded
as the save opens): the capsule, Moved once the switch has handed it to physics and Highest, how far above it went
before coming to rest, round by round; the ground, Difference after the switch; the spreads over the whole series. Then a section the page does not show, for the
non-regression tests only, which also counts in KSP.log the runs of Real Solar System's ground workaround, the moves
of a craft written there, and what this mod wrote about the terrain of each body (validate.py reads both). Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_switches(sys.argv[1], sys.argv[2], highest=True, log_counts=terrain.RSS_MOVES_LOG,
                             versions=terrain.RSS_VERSIONS)
