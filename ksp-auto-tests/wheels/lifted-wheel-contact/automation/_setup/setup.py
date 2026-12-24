"""Sets up the install of KSPDIR for the page of Lifted Wheel Contact: the sandbox game and its save.

    python setup.py                     every step (there is one)

The step, KSP closed at its start:

    1   the game lifted-wheel-contact, its persistent.sfs from lifted-wheel-contact-lone-wheel, and that save, made
        without this mod: parts lying alone on the Mun, two TR-2L wheels among them. A game already there is kept, its
        save written again. It changes nothing but saves/.

The save is not made again with this mod: its wheels would already lie on their brackets, and their tyres would never
touch the ground, then leave it, which is what the page is about. The page's setup.py then puts the mods of its install.
Python 3 alone.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import liftedwheelcontact  # noqa: E402

if __name__ == "__main__":
    liftedwheelcontact.construction.setup_main(liftedwheelcontact, __doc__.splitlines()[0], HERE)
