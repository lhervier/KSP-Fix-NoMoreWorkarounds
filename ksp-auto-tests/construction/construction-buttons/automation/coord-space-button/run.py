"""Plays the protocol of "Checking the coordinate space button": the turned nose cone selected with the Move tool of
the EVA construction mode, then the Rotate tool picked, the coordinate space button clicked, the Move tool picked, the
button clicked, the Rotate tool picked; the label of the button and the space of the gizmo read after each.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log coord-space-button-stock.log.gz > coord-space-button-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-buttons-snap-button-save-again from the
game construction-buttons. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running
is given: the spaces of the gizmos are static fields, kept until KSP quits, and the protocol needs them as a fresh KSP
sets them.

It does what a player does: load the save and wait until every craft lies still; read the craft and Bill's state, the
language of the game and the two labels of the button in it (Localizer.Format); open the construction panel with the
Move tool; aim the camera at the turned nose cone and click it; find the coordinate space button below the tools by
moving the pointer; then pick the Rotate tool, click the button, pick the Move tool, click the button, pick the Rotate
tool. After each, it reads the tool and the space of its gizmo (construction_tool), the label of the button, and
whether the gizmo lies along the axes of the nose cone (EVAConstructionModeEditor, by get_member). It closes the panel
last. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section, one JSON entry per reading. extract.py reads it with the KSP.log
of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionbuttons  # noqa: E402


def main():
    parser = constructionbuttons.GROUP.run_arguments(__doc__.splitlines()[0], constructionbuttons.COORD_PAGE)
    options = parser.parse_args()
    constructionbuttons.play(options, constructionbuttons.COORD_PAGE)


if __name__ == "__main__":
    main()
