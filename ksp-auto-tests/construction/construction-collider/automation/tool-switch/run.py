"""Plays the protocol of "Checking a foot switched between tools": a foot of the stand selected in EVA construction
mode with one tool, the other tool picked while it is still selected, the foot released; then Bill steps into the
stand from its side. Twice, Move then Rotate and Rotate then Move; and a third time with the Rotate tool alone, the
control. The save is loaded again before each, and the same foot edited, the one alone.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log tool-switch-stock.log.gz > tool-switch-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-collider-tool-switch-save-again from the
game construction-collider. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running
is given.

It does what a player does, three times: load the save and wait until every craft lies still; read the pod and the
feet; open the construction panel with the first tool; aim the camera at the foot, as its Aim Camera button does, 6 m
away, turned to where the foot shows best, and click it where locate_part says the game sees the pointer over it; move
the pointer aside; pick the other tool (not for the control), then the Place tool, which releases the foot; close the
panel; read the foot; walk Bill 1.2 m straight at the stand, from where he stands in the save, a step that ends
against the frame; wait until every craft lies still, and read the pod and the feet again. The mouse pointer moves:
nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructioncollider  # noqa: E402


def main():
    parser = constructioncollider.GROUP.run_arguments(__doc__.splitlines()[0], constructioncollider.TOOL_SWITCH)
    options = parser.parse_args()
    constructioncollider.play(options, constructioncollider.TOOL_SWITCH)


if __name__ == "__main__":
    main()
