"""Plays "BurstPQS: the campaigns, the statics" (time warp, in flight): the protocol of "Time warp", in flight,
BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-kk-stock --log in-flight-burstpqs-kk-stock.log.gz > in-flight-burstpqs-kk-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It opens the game statics, loads statics-the-campaigns-time-warp-mun, a copy of the save of the time warp page,
the capsule landed on the launch pad Kerbal Konstructs places on the Mun, and plays the protocol of that page
(statics.play_time_warp_in_flight): the capsule read, Diag2-Rover launched onto the runway of the KSC and put on an
orbit of the Mun 9,000 m up, time warp on rails at 10x while it passes over the capsule, Switch To the capsule, and
the capsule read again.

Its output is the raw log of ksptest.py: one section per step ("loaded", "the pass", "after the pass"), one JSON entry
per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.CAMPAIGNS_TIME_WARP)
    options = parser.parse_args()
    statics.play_time_warp_in_flight(options, statics.CAMPAIGNS_ROVER, statics.CAMPAIGNS_SAVES["time-warp"])


if __name__ == "__main__":
    main()
