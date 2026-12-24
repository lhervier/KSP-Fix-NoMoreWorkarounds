"""Validates a save of Terrain Grip made again with this mod, from the Markdown of extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz legs-on-grass > out.md
    python validate-save-again.py out.md legs-on-grass

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, its vessels at rest (on the
ice, Valentina alone), loaded and landed, this mod running, nothing of it left in the save but the setting of the
suspensions, all set for the mass they carry now, and the game's own setting of each as in the save it started from.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terraingrip  # noqa: E402

if __name__ == "__main__":
    terraingrip.construction.validate_save_again_main(terraingrip, sys.argv[1:])
