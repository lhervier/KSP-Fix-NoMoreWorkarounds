"""Validates a save of Wheel Creep made again with this mod, from the Markdown of extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz parked-trike > out.md
    python validate-save-again.py out.md parked-trike

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, its craft at rest, loaded
and landed, this mod running, nothing of it left in the save but the setting of the suspensions, all set for the mass
they carry now, and the game's own setting of each as in the save it started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.construction.validate_save_again_main(wheelcreep, sys.argv[1:])
