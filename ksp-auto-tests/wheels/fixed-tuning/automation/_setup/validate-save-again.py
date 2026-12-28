"""Validates a save of Fixed Tuning made again with this mod, from the Markdown of extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz light-rover-eve > out.md
    python validate-save-again.py out.md light-rover-eve

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, its craft at rest, loaded and
landed, this mod running, nothing of it left in the save, every suspension with the setting of the save it started
from (left to the game, or set by hand with its spring and damper). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.construction.validate_save_again_main(fixedtuning, sys.argv[1:])
