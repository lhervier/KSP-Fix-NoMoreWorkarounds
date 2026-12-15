"""Extracts the results of "Checking the drift: a part attached again at the end of a sagging arm" from the raw log of
run.py and the KSP.log of its session, as Markdown.

    python extract.py ../../checking/attach/attach-stock.txt ../../checking/attach/attach-stock.log.gz > out.md

First the tables the page shows: the clicks (the TD-12 detached, held, attached again); how the TD-12 sits on its
tank at the start, attached and loaded again after each attach (the gap and the angle between their nodes), and the
sag of the tank. Then a section the page does not show, for the non-regression tests only (validate.py reads both):
what KSP.log says, the parent of the TD-12, the waits, the saves. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiondrift  # noqa: E402

if __name__ == "__main__":
    constructiondrift.extract(sys.argv[1], sys.argv[2], constructiondrift.ATTACH)
