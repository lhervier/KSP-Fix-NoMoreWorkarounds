"""Extracts the results of the save of "Checking Construction Selection Sag" made again with this mod, from the raw log of
run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md

First the table the page shows: how far the XL girder rises above flat, and the colliders of the short girder. Then a section the page does
not show (validate-save-again.py reads it): what KSP.log says, the time every craft took to come to rest, what was
taken out of the save, and the craft of the save as the game wrote it on the disk against those of the save it
started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionselectionsag  # noqa: E402

if __name__ == "__main__":
    constructionselectionsag.construction.extract_save_again_main(constructionselectionsag, sys.argv[1:])
