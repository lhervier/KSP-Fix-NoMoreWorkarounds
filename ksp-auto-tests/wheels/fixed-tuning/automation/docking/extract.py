"""Writes the Markdown of a run of "Checking the culprit: a rover docking to a base standing on girders", from its raw
log and the KSP.log of the session:

    python extract.py docking-stock.txt docking-stock.log.gz > out.md

The docking (whether it docked, the craft and parts at the end, the rover's top speeds after it, its wheels broken and
on the ground), each wheel (its spring just before the docking and at the end), then a section the page does not show,
for validate.py: the lines of KSP.log, and the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.extract_main(fixedtuning.DOCK)
