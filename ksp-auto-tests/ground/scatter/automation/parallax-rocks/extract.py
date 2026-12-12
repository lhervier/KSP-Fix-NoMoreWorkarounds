"""Extracts the results of "Checking the scatter: a rock of Parallax" from the raw log of run.py and the KSP.log of its
sessions, as Markdown.

    python extract.py rocks-parallax-stock.txt rocks-parallax-stock.log.gz > out.md

The tables of "Checking the ground: loading the same save", one column per session: Moved by load, the spread of
Settled set against the step of a float, and Difference by load, the top of the rock under the craft against the
ground KSP computes, with its spread. Then a section the page does not show, for the non-regression tests only
(validate.py reads both): what KSP.log says of this mod, the versions of Parallax Continued and what it requires,
every load. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_rock(sys.argv[1], sys.argv[2])
