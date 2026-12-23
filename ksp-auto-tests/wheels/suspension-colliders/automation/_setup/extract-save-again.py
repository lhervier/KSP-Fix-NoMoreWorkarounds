"""Extracts the results of a save of Suspension Colliders made again with this mod, from the raw log of
run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz lone-wheel > out.md

First the table of the craft loaded. Then a section the page does not show (validate-save-again.py reads it): what
KSP.log says, the time every craft took to come to rest, what was taken out of the save, the landed craft of the save as
the game wrote it on the disk against those of the save it started from, and the setting of every suspension in both.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.construction.extract_save_again_main(suspensioncolliders, sys.argv[1:])
