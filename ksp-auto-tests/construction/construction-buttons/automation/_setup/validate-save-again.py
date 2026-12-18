"""Validates the save of "Checking Construction Buttons" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the pages can load, the tripod and Bill
at rest, the tripod with all its parts, Bill standing idle, nothing in hand, this mod running, nothing of it
left in the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionbuttons  # noqa: E402

if __name__ == "__main__":
    constructionbuttons.construction.validate_save_again_main(constructionbuttons, sys.argv[1:])
