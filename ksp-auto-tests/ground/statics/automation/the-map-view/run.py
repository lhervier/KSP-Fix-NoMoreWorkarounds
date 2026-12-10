"""Plays the protocol of "The map view": a rover on the runway of the KSC, the map opened and closed three times, the
deck under it read before, while the map is open, and after.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log stock.log.gz > stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
statics at the space centre, sets the time to --ut (daylight at the KSC), launches Diag2-Rover onto the runway and puts
its brakes on at once, as the B key does, and reads the deck under it once the rover lies still. Then, --cycles times:

    1. the deck and the rover read once, then the map opened, as the M key does; for --seconds, about once a second,
       the live line of KSP Diag - Terrain Height (it measures at every frame, map or not) and where the rover lies;
    2. the map closed, as the M key does, and the deck read again once the rover lies still.

Its output is the raw log of ksptest.py: one section per step ("launched", "map open 1", "map closed 1", ...), one
JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.MAP_VIEW)
    parser.add_argument("--cycles", type=int, default=statics.MAP_CYCLES,
                        help="how many times to open the map (default %d)" % statics.MAP_CYCLES)
    parser.add_argument("--seconds", type=float, default=statics.MAP_OPEN_S,
                        help="how long the map stays open, in seconds (default %g)" % statics.MAP_OPEN_S)
    parser.add_argument("--ut", type=float, default=3600.0,
                        help="the time of the launch, in seconds of game time: daylight at the KSC (default 3600)")
    options = parser.parse_args()
    statics.play_map_view(options, statics.LAUNCHED[statics.MAP_VIEW][0])


if __name__ == "__main__":
    main()
