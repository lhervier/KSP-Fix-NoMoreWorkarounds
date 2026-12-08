"""Plays the protocol of "Time warp", in flight: a capsule on a launch pad Kerbal Konstructs places on the Mun, read
before and after a rover passes low over it in time warp on rails.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install kk-stock --log in-flight-kk-stock.log.gz > in-flight-kk-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
statics, loads the save statics-time-warp-mun, the capsule landed on the launch pad near the highest point of the
Mun's equator, and reads it. Then:

    1. the space centre, and Diag2-Rover launched onto the runway: not from the launchpad, which KSP clears before a
       launch, recovering whatever stands on a launch pad, this one included;
    2. the rover put by Set Orbit on a circular orbit of the Mun 9,000 m up, inclined by the capsule's latitude, its
       southernmost point over the capsule, 60 km before it;
    3. time warp on rails at 10x, as the . key does, until the rover has passed the capsule and is 40 km from it, then
       back to normal time, as the , key does; the distance to the capsule and the rate read about seven times a second;
    4. Switch To the capsule, as from the map view, and the capsule read again.

A reading: once the capsule lies still and the digits of KSP Diag - Terrain Height have stopped moving, it records the
launch pad under the capsule.

Its output is the raw log of ksptest.py: one section per step ("loaded", "the pass", "after the pass"), one JSON entry
per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.TIME_WARP_IN_FLIGHT)
    options = parser.parse_args()
    statics.play_time_warp_in_flight(options, statics.LAUNCHED[statics.TIME_WARP_IN_FLIGHT][0])


if __name__ == "__main__":
    main()
