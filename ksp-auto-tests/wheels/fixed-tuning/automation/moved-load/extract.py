"""Extracts the results of "Features: a truck whose load is moved" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py moved-load-fix.txt moved-load-fix.log.gz > out.md

The tables the page is made from, then what KSP.log says, which the page does not show (validate.py reads both).
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.extract_main(automatic.MOVED_LOAD)
