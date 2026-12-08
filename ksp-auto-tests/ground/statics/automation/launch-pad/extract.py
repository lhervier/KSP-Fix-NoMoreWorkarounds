"""Extracts the results of "Checking the culprit: launching from a launch pad of Making History" from the raw log of
run.py and the KSP.log of its sessions, as Markdown.

    python extract.py ../../checking/launch-pad/launches-stock.txt ../../checking/launch-pad/launches-stock.log.gz > out.md

First the tables the page shows: by launch, the deck under the capsule (Difference, the collision surface minus the
height KSP computes, in millimetres) and how far the launch pad lifted itself, as KSP.log says; then the spread over
the launches. Then a section the page does not show, for the non-regression tests only (validate.py reads both): what
each session's KSP.log says, and each launch as it was read. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.extract_launch_pad(sys.argv[1], sys.argv[2])
