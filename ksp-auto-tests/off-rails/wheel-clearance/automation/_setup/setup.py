"""Sets up the install of KSPDIR for every page of Wheel Clearance: the sandbox game and its saves.

    python setup.py                     every step (there is one)

The step, KSP closed at its start:

    1   the game wheel-clearance, its persistent.sfs from wheel-clearance-contract-rover, and the three saves of the
        pages, made without this mod: the rover of a contract, never loaded, as it is, with one wheel broken, with four.
        A game already there is kept, its saves written again. It changes nothing but saves/.

No save is made again with this mod: it would hold a rover already set down on the ground. Each page's setup.py then
puts the mods of its install. Python 3 alone.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import wheelclearance  # noqa: E402

if __name__ == "__main__":
    wheelclearance.construction.setup_main(wheelclearance, __doc__.splitlines()[0], HERE)
