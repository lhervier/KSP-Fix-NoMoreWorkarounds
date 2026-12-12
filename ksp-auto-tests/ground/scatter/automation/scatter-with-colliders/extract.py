"""Extracts the results of "Kopernicus: scatter with colliders" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py colliders-kopernicus-stock.txt colliders-kopernicus-stock.log.gz > out.md

First the tables the page shows: the gap between each collider and its object over every reading, load by load, and
object by object, with how far its root point moved over the loads. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): every load read, what KSP.log says of this mod, the versions.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_colliders(sys.argv[1], sys.argv[2])
