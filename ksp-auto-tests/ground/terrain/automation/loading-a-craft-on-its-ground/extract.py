"""Extracts the results of "Parallax: loading a craft on its ground" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py loads-parallax-stock.txt loads-parallax-stock.log.gz > out.md

The tables of "Checking the ground: loading the same save", plus Highest, how far the craft rose above where the save
put it; then a section the page does not show, for the non-regression tests only, which also counts in KSP.log what
this mod wrote about the terrain of each body, and gives the versions of Parallax Continued and what it requires
(validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_loads(sys.argv[1], sys.argv[2], highest=True, log_counts=terrain.PARALLAX_LOG,
                          versions=terrain.PARALLAX_VERSIONS)
