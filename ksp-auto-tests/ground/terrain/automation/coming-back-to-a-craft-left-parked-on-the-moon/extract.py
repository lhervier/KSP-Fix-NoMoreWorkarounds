"""Extracts the results of "Real Solar System: coming back to a craft left parked, on the Moon" from the raw log of
run.py and the KSP.log of its session, as Markdown.

    python extract.py trips-rss-stock.txt trips-rss-stock.log.gz > out.md

First the tables of "Checking the culprit: coming back to a craft left parked": the capsule, Moved once physics has
taken it over again, round trip by round trip; the ground, Difference before each round trip, back in range and once
settled; the spreads over the whole series. Then a section the page does not show, for the non-regression tests
only, which also counts in KSP.log the runs of Real Solar System's ground workaround, the moves of a craft written
there, and what this mod wrote about the terrain of each body (validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_trips(sys.argv[1], sys.argv[2], log_counts=terrain.RSS_MOVES_LOG,
                          versions=terrain.RSS_VERSIONS)
