"""Plays the protocol of "Real Solar System: a CommNet ground station": a rover driven toward the CommNet ground
station of Kourou, across the distance at which this mod takes the station out of its sphere, its first CommNet hop
read on the way.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install rss-fix --log rss-fix.log.gz > rss-fix.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
statics-rss, loads statics-a-commnet-ground-station-earth (the rover landed on Earth 27.83 km due west of the station)
and reads it; drives it due east at 2 m/s and reads it 27.6 km, 27.4 km and 27.3 km from the station, either side of
the 27.5 km at which this mod takes the station out; lets it stand 30 seconds and reads it again; then leaves the
flight for the space centre, where this mod puts the station back under its sphere. Each reading, once the rover
lies still: the time of day (KSP.log stamps its lines with the same clock), the rover's position, and the length of
its first CommNet hop, which the part action window of its cabin shows.

Its output is the raw log of ksptest.py: one section per reading, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.COMMNET_STATION)
    options = parser.parse_args()
    statics.play_commnet_station(options)


if __name__ == "__main__":
    main()
