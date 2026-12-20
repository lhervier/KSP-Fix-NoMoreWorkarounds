"""Extracts the results of "Features: the warnings in flight" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py warnings-fix.txt warnings-fix.log.gz > out.md

The tables the page shows: the warning at each step. Then what KSP.log says, which the page does not show (validate.py reads both). Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.extract_main(fixedtuning.WARNINGS)
