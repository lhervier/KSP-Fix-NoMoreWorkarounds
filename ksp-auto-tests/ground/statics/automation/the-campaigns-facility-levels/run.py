"""Plays "BurstPQS: the campaigns, the statics" (facility levels): the protocol of "Facility levels" BurstPQS
installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-career-stock --log levels-burstpqs-career-stock.log.gz > levels-burstpqs-career-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It opens the career game statics-career at the space centre, and plays the protocol of the facility levels
page (statics.play_facility_levels): at each level of the launchpad and the runway, Diag3-Rocket launched onto the
launchpad, reverted to launch twice and quickloaded, the same with Diag3-Rover on the runway, then both facilities
upgraded from their menu; the launchpad or the runway under the craft recorded at each arrival.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.CAMPAIGNS_LEVELS)
    options = parser.parse_args()
    statics.play_facility_levels(options)


if __name__ == "__main__":
    main()
