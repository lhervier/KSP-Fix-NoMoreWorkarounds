"""Extracts the results of "BurstPQS: the campaigns" (loading the same save), from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py loads-burstpqs-fix.txt loads-burstpqs-fix.log.gz > out.md

The tables of "Checking the ground: loading the same save", then the ground under the craft against that of the run of
this mod without BurstPQS on the same saves (terrain.CAMPAIGNS_AGAINST). Then a section the page does not show, for
the non-regression tests only (validate.py reads both): what KSP.log says of this mod, what BurstPQS and this mod did
with the terrain of each body, and the release of BurstPQS and what it requires. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_loads(sys.argv[1], sys.argv[2], log_counts=terrain.burstpqs_log(terrain.BURSTPQS_BODIES),
                          versions=terrain.BURSTPQS_VERSIONS, against=terrain.CAMPAIGNS_AGAINST,
                          against_title="Against this mod without BurstPQS",
                          against_column="this mod, without BurstPQS")
