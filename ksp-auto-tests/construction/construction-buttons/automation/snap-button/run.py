"""Plays the protocol of "Checking the snap button": the EVA construction mode opened with the Place tool, then the
game paused and resumed; the snap button clicked, the game paused and resumed, twice; the icon of the button and the
snap setting read after each.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log snap-button-stock.log.gz > snap-button-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-buttons-snap-button-save-again from the
game construction-buttons. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running
is given.

It does what a player does: load the save and wait until every craft lies still; read the craft and Bill's state;
open the construction panel with the Place tool; find the snap button by moving the pointer over the bottom left of
the screen; read the sprite of its icon and the snap setting (GameSettings.VAB_USE_ANGLE_SNAP); pause the game and
resume it, as Escape does without the menu; click the button, pause and resume; click it again, pause and resume;
read the icon and the setting after each; close the panel. The mouse pointer moves: nobody may use the mouse
meanwhile.

Its output is the raw log of ksptest.py: one section, one JSON entry per reading. extract.py reads it with the KSP.log
of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionbuttons  # noqa: E402


def main():
    parser = constructionbuttons.GROUP.run_arguments(__doc__.splitlines()[0], constructionbuttons.SNAP_PAGE)
    options = parser.parse_args()
    constructionbuttons.play(options, constructionbuttons.SNAP_PAGE)


if __name__ == "__main__":
    main()
