"""Validates a save of Ground Anchor made again with this mod, from the Markdown of extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz anchoring > out.md
    python validate-save-again.py out.md anchoring

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, its craft at rest, loaded and
landed, the base of below-50-frames-per-second where the save put it, this mod running, nothing of it left in the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.construction.validate_save_again_main(groundanchor, sys.argv[1:])
