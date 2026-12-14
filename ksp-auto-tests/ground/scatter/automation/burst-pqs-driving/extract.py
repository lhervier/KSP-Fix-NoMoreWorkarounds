"""Extracts the results of "Checking the scatter: under BurstPQS" (driving on while the world moves) from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py ../../checking/burst-pqs/moves-burstpqs-fix.txt ../../checking/burst-pqs/moves-burstpqs-fix.log.gz > out.md

The tables of the driving page (scatter.extract_moves), and in the section the page does not show, what BurstPQS and this mod wrote in KSP.log of
the terrain of Kerbin and the Mun, and the versions of BurstPQS and what it requires. validate.py reads both. Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.extract_moves(sys.argv[1], sys.argv[2], burstpqs=True)
