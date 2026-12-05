"""Extracts the results of "Kopernicus: a landed craft reloaded in flight" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py reloads-kopernicus-stock.txt reloads-kopernicus-stock.log.gz > out.md

First the tables the page shows, those of "Checking the ground: loading the same save" (Moved, Settled, Difference)
and Highest, one row per load, one column per world, with the most of each. Then a section the page does not show, for
the non-regression tests only, which also counts in KSP.log the release of Kopernicus and what this mod wrote about
the terrain of each body (validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_loads(sys.argv[1], sys.argv[2], highest=True, log_counts=terrain.KOPERNICUS_LOG,
                          versions=terrain.KOPERNICUS_VERSIONS)
