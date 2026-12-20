"""Extracts the results of "Features: a spring set in the part's window" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py by-hand-fix.txt by-hand-fix.log.gz > out.md

The tables the page shows: the piece and its wheels before and after. Then what KSP.log says, which the page does not show (validate.py reads both). Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.extract_main(fixedtuning.BY_HAND)
