"""Plays "Checking the scatter density: back from a beach": a pod on Kerbin put down where it stands, then on an
island, then back where it stood, and at each stop the objects of scatter nearest to it read with KSP Diag - Scatter.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log beach-stock.log.gz > beach-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
scatter-density-back-from-a-beach, a Mk1 command pod landed on Kerbin about 8 km north-west of the KSC, and puts the
pod down, as Set Position of the Alt+F12 menu does, three times: where it stands ("home"), in the middle of the island
of the Island Airfield, about 30 km away ("the island"), then where it stood ("home again"). After each, it waits for
the list of the ten nearest objects of scatter to settle, and reads it.

It never saves the game. Its output is the raw log of ksptest.py: one section per stop, with where the pod was put down
and the list read.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatterdensity  # noqa: E402


def main():
    parser = scatterdensity.GROUP.run_arguments(__doc__.splitlines()[0], scatterdensity.BEACH)
    options = parser.parse_args()
    save, = scatterdensity.SAVES[scatterdensity.BEACH][options.install]
    scatterdensity.play_beach(options, save)


if __name__ == "__main__":
    main()
