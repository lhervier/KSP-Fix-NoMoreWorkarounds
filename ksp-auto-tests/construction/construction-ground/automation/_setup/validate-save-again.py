"""Validates a save of "Checking Construction Ground" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the base, Bill and the pod
at rest and landed, the anchor near where the save put it (the save made on stock is put back on the ground once),
this mod running, nothing of it left in the save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionground  # noqa: E402

if __name__ == "__main__":
    constructionground.construction.validate_save_again_main(constructionground, sys.argv[1:])
