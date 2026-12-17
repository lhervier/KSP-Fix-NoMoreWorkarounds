"""Validates the save of "Checking Construction Air Walk" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the crane and Harraud at
rest, the crane with all its parts, Harraud standing on its panel in the air, this mod running, nothing of it left
in the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionairwalk  # noqa: E402

if __name__ == "__main__":
    constructionairwalk.construction.validate_save_again_main(constructionairwalk, sys.argv[1:])
