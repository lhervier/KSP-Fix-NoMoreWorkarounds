"""Extracts the results of "Integration: one pair of two undocked" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py undocking-one-pair-fix.txt undocking-one-pair-fix.log.gz > out.md

The table the page shows, trial by trial: how far and how fast the craft went up, its parts, the ports still docked, the
vessels. Then what the page does not show (validate.py reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import onepair  # noqa: E402

if __name__ == "__main__":
    onepair.extract_main()
