"""Extracts the results of "Features: level on the ground" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py level-fix.txt level-fix.log.gz > out.md

The tables the page shows: the warning at each step, the piece and its wheels before and after, the levelling's status. Then what KSP.log says, which the page does not show (validate.py reads both). Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.extract_main(fixedtuning.LEVEL)
