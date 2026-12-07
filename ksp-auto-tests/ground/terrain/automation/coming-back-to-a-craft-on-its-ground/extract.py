"""Extracts the results of "Parallax: coming back to a craft on its ground" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py trips-parallax-stock.txt trips-parallax-stock.log.gz > out.md

The tables of "Checking the culprit: coming back to a craft left parked"; then a section the page does not show, for
the non-regression tests only, which also counts in KSP.log the releases of Parallax and what it requires, and what
this mod wrote about the terrain of each body (validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_trips(sys.argv[1], sys.argv[2], log_counts=terrain.PARALLAX_LOG,
                          versions=terrain.PARALLAX_VERSIONS)
