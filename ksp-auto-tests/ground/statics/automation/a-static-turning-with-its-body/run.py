"""Plays the protocol of "A static turning with its body": a rover moved from orbit to orbit, body by body, to read
the altitude above which KSP turns the body rather than the world around the craft.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log stock.log.gz > stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
of the install at the space centre, launches Diag2-Rover onto the runway, puts its brakes on and waits until it lies
still, then turns on the cheats Ignore Max Temperature and No Crash Damage. Then, for each body of the system of the
install, the home body first (statics.TURNING_BODIES), it puts the rover on a circular equatorial orbit, as Set Orbit
of Alt+F12 does, lets it fly two seconds and reads the Frame column of KSP Diag - Floating Origin: Rotating while KSP
turns the world with the body, Inertial once it turns the body. It starts above the body's relief and, where the body
has an atmosphere, 2 km above its top; doubles the altitude until the frame is inertial, never past the body's sphere
of influence; then halves the interval down to 500 m. It stops if the rover is lost or leaves the body.

Its output is the raw log of ksptest.py: one section per body, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.TURNING)
    options = parser.parse_args()
    statics.play_turning(options)


if __name__ == "__main__":
    main()
