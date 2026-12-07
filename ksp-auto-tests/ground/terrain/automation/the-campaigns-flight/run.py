"""Plays "BurstPQS: the campaigns" (in flight): the protocol of "Checking the ground: in flight" on
Kerbin, BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-fix --log flight-burstpqs-fix.log.gz > flight-burstpqs-fix.txt

It launches Quad-Rocket (a copy of the craft of the flight page) from the Vehicle Assembly Building onto the launchpad
of Kerbin, and lets it fly until it falls into the sea, with a Log of KSP Diag - Terrain Quads about once a second;
right after the flight, it reads the two files of the Logs (../quads.py) (terrain.play_flight). It starts KSP
from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It saves no save of its
own (KSP writes persistent.sfs as the craft is launched).

Its output is the raw log of ksptest.py: a section "flight", one entry "log" per Log; a section "files", the
measures of quads.py.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.CAMPAIGNS_FLIGHT)
    parser.add_argument("--period", type=float, default=1.0, help="seconds of real time between two Logs")
    parser.add_argument("--most", type=float, default=300.0, help="seconds of real time the flight may last at most")
    parser.add_argument("--keep-quads", help="a folder to copy the two files of the Logs into")
    options = parser.parse_args()
    terrain.play_flight(options, terrain.CRAFTS[terrain.CAMPAIGNS_FLIGHT][0])


if __name__ == "__main__":
    main()
