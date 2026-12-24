"""Extracts the results of "Checking the culprit: a probe struck by a piston" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py struck-probe-fix.txt struck-probe-fix.log.gz > out.md

First the table the page shows, a row per blow: the lean of the probe before it, the speed it takes, the most its three
tyres push and how long after the blow, how far its feet slide and how far they then come back, how long it keeps
moving, its lean at most and at the end, its parts. Then the first blow, every tenth of a second for two seconds. Then a
section the page does not show (validate.py reads them all): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tyrelag  # noqa: E402

if __name__ == "__main__":
    tyrelag.extract_main(tyrelag.PROBE)
