"""Extracts the results of "BurstPQS: the bodies it leaves to stock", from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py loads-burstpqs-rss-fix.txt loads-burstpqs-rss-fix.log.gz > out.md

The tables of "Checking the ground: loading the same save", for the Moon and Earth. Then a section the page does not
show, for the non-regression tests only (validate.py reads both): what KSP.log says of this mod, what BurstPQS and
this mod did with the terrain of each body, and the release of BurstPQS and what it requires. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.extract_loads(sys.argv[1], sys.argv[2], log_counts=terrain.burstpqs_log(terrain.BURSTPQS_RSS_BODIES) + [
                              ("BurstPQS gives a body back to stock", terrain.BURSTPQS_FALLBACK)],
                          versions=terrain.BURSTPQS_RSS_VERSIONS)
