"""Extracts the results of a save of "Checking Construction Ground" made again with this mod, from the raw log of
run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md

First the tables the page shows: where the anchor came to rest, read by KSP Diag - Landed Vessel, and the tilt of every
part of the base. Then a section the page does not show (validate-save-again.py reads it): what KSP.log says, the
time every craft took to come to rest, what was taken out of the save, and the landed craft of the save as the game
wrote it on the disk against those of the save it started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionground  # noqa: E402

if __name__ == "__main__":
    constructionground.construction.extract_save_again_main(constructionground, sys.argv[1:])
