"""Sets up the install of KSPDIR for every page of the integration tests: the sandbox game and its saves.

    python setup.py                     every step (there is one)

The step, KSP closed at its start:

    1   the game integration, its persistent.sfs from integration-mun-base (a player's base of 750 parts on the Mun,
        made with this mod), integration-mun-crane (the crane of the bench of Vessel Bodies, on the Mun, made
        without this mod), integration-rover-on-a-truck (a truck on flat grass, a small rover parked on its deck),
        integration-aeris-3a and integration-stearwing-a300 (two planes of the game in the air), and the two crafts
        undocking-one-pair launches.
        A game already there is kept, its saves and crafts written again. It changes nothing but saves/.

No save is made again here: the runs of the base and the crane save their vessel with this mod first, and the truck's
save holds no setting of this mod. Each page's setup.py then puts the mods of its install. Python 3 alone.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import integration  # noqa: E402

if __name__ == "__main__":
    integration.construction.setup_main(integration, __doc__.splitlines()[0], HERE)
