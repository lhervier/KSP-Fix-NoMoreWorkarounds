"""Plays the protocol of "Walking along the crane", a non-regression test: Harraud, nothing held, walking east along
the top of the crane in short steps, as a player does with short presses of the forward key, from the solar panel he
stands on to the one on the other side of the docking port.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log walking-along-the-crane-stock.log.gz > walking-along-the-crane-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-air-walk-walk-off-save-again from the
game construction-air-walk. It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

It does what a player does: load the save and wait until every craft lies still; read the craft and Harraud (the
parts he touches and the count of each contact, whether he counts as landed, his height above the ground, his state);
turn him east, read him; then press the forward key for 0.1 s, release it, wait 1 s, and read him, again and again
until he stands on the other solar panel alone, 12 times at most.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionairwalk  # noqa: E402


def main():
    parser = constructionairwalk.GROUP.run_arguments(__doc__.splitlines()[0], constructionairwalk.WALK_ALONG)
    options = parser.parse_args()
    constructionairwalk.play(options, constructionairwalk.WALK_ALONG)


if __name__ == "__main__":
    main()
