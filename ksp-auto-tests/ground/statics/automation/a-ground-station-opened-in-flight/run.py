"""Plays the protocol of "Kerbal Konstructs: a ground station opened in flight": a ground station of Kerbal Konstructs,
31 m from a pod on the launchpad, opened for funds in flight, while this mod has its static out of its sphere.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install kk-career-fix --log kk-career-fix.log.gz > kk-career-fix.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the
career game statics-kk-career, loads statics-a-ground-station-opened-in-flight (a Mk1 pod on the launchpad of the KSC)
and reads it; turns the camera until the water tower of the station shows (locate_static), clicks it, which opens the
facility manager of Kerbal Konstructs, and clicks its button Open for 1000 funds, at a fixed point of the window; then
reads the pod again. A reading: the time of day (KSP.log stamps its lines with the same clock), and each hop of the
pod's CommNet control path, the first of which the part action window of its cabin shows. The clicks move the
pointer of Windows.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.GROUND_STATION_OPENED)
    options = parser.parse_args()
    statics.play_ground_station_opened(options)


if __name__ == "__main__":
    main()
