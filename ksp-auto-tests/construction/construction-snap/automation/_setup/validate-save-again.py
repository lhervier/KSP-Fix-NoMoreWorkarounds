"""Validates the save of "Checking Construction Snap" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md [page]

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the arm and Bill at rest
on the pad, the TD-12 on its node, this mod running, nothing of it left in the save. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionsnap  # noqa: E402

if __name__ == "__main__":
    constructionsnap.construction.validate_save_again_main(constructionsnap, sys.argv[1:])
