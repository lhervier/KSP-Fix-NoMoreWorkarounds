"""Plays the protocol of "Time warp", on the ground: a rover on the runway of the KSC through days of time warp at the
highest rate, then a night and a day, the deck under it read each time and the lights of the KSC shot.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log on-the-ground-stock.log.gz > on-the-ground-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
statics at the space centre, sets the time to --ut (daylight at the KSC), launches Diag2-Rover onto the runway and puts
its brakes on at once, as the B key does. Then:

    1. time warp on rails at the highest rate, 100,000x, as the . key does, for --days solar days of Kerbin, then back
       to normal time, as the , key does;
    2. Warp To the night at the KSC, nine tenths into its day, as Warp To of the map view does; twelve seconds for its
       lights to switch, then a screenshot along the runway towards the VAB, the game's interface hidden;
    3. Warp To the next noon at the KSC, the same way.

At the launch and at the end of each warp, once the rover lies still and the digits of KSP Diag - Terrain Height have
stopped moving, it records the deck under the rover. The screenshots go to the Screenshots folder of KSP; extract.py
--images copies them next to the page of the lights of the KSC.

Its output is the raw log of ksptest.py: one section per reading ("launched", "after the warp", "at night", "at
noon"), one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.TIME_WARP)
    parser.add_argument("--days", type=float, default=3.0,
                        help="how long to warp at the highest rate, in solar days of Kerbin (default 3)")
    parser.add_argument("--ut", type=float, default=3600.0,
                        help="the time of the launch, in seconds of game time: daylight at the KSC (default 3600)")
    options = parser.parse_args()
    statics.play_time_warp(options, statics.LAUNCHED[statics.TIME_WARP][0])


if __name__ == "__main__":
    main()
