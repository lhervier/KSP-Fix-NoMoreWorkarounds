"""Extracts the results of "Real Solar System: the ground workaround" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py reloads-rss-stock.txt reloads-rss-stock.log.gz > out.md

First the tables of "Checking the ground: loading the same save" (Moved, Settled, Difference), one row per load, one
column per world, a load where KSP moved the craft marked. Then a section the page does not show, for the
non-regression tests only, which also counts in KSP.log the runs of Real Solar System's workaround and what this mod
wrote about the terrain of each body (validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_loads(sys.argv[1], sys.argv[2], log_counts=terrain.RSS_LOG,
                          versions=terrain.RSS_VERSIONS)
