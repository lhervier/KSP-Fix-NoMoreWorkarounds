"""Plays the protocol of "Checking a kerbal walking off a crane after holding a part": the docking port on top of the
crane picked in EVA construction mode with the Place tool and dropped on the ground, then Harraud walking off the
crane; a second time with the solar panel of his inventory instead (inventory-held); and a third time with nothing
picked (nothing-held), the control. The save is loaded again before each.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log walk-off-stock.log.gz > walk-off-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-air-walk-walk-off-save-again from the
game construction-air-walk. It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

It does what a player does, three times: load the save and wait until every craft lies still; read the craft and Harraud
(his contacts as his part counts them, whether he counts as landed, his height above the ground); open the
construction panel with the Place tool, read his inventory; aim the camera at the docking port, as its Aim Camera
button does, 8 m away, turned to where it shows best, and click it where locate_part says the game sees the pointer
over it (port-held), or click the slot of the solar panel in his inventory (inventory-held), which puts it in
Harraud's hands, then read him; turn the camera back on him and click the ground left of the crane, which drops
the port there, then read him (not for nothing-held); close the panel, walk 4 m north, off the crane, read him; 10 s
later, read him again. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionairwalk  # noqa: E402


def main():
    parser = constructionairwalk.GROUP.run_arguments(__doc__.splitlines()[0], constructionairwalk.WALK_OFF)
    options = parser.parse_args()
    constructionairwalk.play(options, constructionairwalk.WALK_OFF)


if __name__ == "__main__":
    main()
