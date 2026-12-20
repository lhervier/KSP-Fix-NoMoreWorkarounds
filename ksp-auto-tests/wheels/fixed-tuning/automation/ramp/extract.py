"""Extracts the results of "Features: a change of spring spread over time" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py ramp-fix.txt ramp-fix.log.gz > out.md

The tables the page shows: each wheel's spring at the start and the end, the steps in between, the time it took, the largest step, whether it broke; the rover's top speed and parts. Then what KSP.log says, which the page does not show (validate.py reads both). Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.extract_main(fixedtuning.RAMP)
