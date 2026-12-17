"""Validates the save of "Checking Construction Panel Hover" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, Rover A, Bill and
Jebediah at rest, Rover A with all its parts, Bill standing idle, nothing in hand, this mod running, nothing of it
left in the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionpanelhover  # noqa: E402

if __name__ == "__main__":
    constructionpanelhover.construction.validate_save_again_main(constructionpanelhover, sys.argv[1:])
