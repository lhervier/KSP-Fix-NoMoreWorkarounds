"""Plays the protocol of "Checking a part in hand through a time warp": the ladder of Rover A held in EVA construction
mode with the Place tool, time warped at 5x while it is in hand, the ladder released, the game saved and loaded again;
and a second time with nothing in hand (nothing-held), the control. The save is loaded again before each.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log time-warp-stock.log.gz > time-warp-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-warp-fall-time-warp-save-again from the
game construction-warp-fall. It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

It does what a player does, twice: load the save and wait until every craft lies still; read the physicsless parts of
both rovers; open the construction panel with the Place tool; aim the camera at the ladder of Rover A, as its Aim
Camera button does, 10 m away, turned to where it shows best, and click it where locate_part says the game sees the
pointer over it, which puts it in Bill's hands (not for nothing-held); read the parts; warp time at 5x for 3 s, then
back to normal time; wait until every craft lies still, read the parts; close the panel, which drops the ladder; wait
until every craft lies still, read the parts; save the game as <save>-<gesture>, load that save, wait until every
craft lies still, read the parts. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionwarpfall  # noqa: E402


def main():
    parser = constructionwarpfall.GROUP.run_arguments(__doc__.splitlines()[0], constructionwarpfall.TIME_WARP)
    options = parser.parse_args()
    constructionwarpfall.play(options, constructionwarpfall.TIME_WARP)


if __name__ == "__main__":
    main()
