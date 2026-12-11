"""Plays "The scatter holders": a pod on Kerbin put down where it stands, on a mountain 40 km away, home again and on
the mountain again, and at each visit the objects of scatter nearest to it read with KSP Diag - Scatter.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log holders-stock.log.gz > holders-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
scatter-the-scatter-holders, a Mk1 command pod landed on Kerbin about 8 km north-west of the KSC, and puts the pod
down, as Set Position of the Alt+F12 menu does, four times: where it stands ("home 1"), on a mountainside 40 km west
("the mountain 1"), where it stood ("home 2"), and on the mountainside again ("the mountain 2"). Each move takes the
pod far enough for stock to destroy the terrain quads it leaves, and hand their holders back to their pools, and to
build new ones where it lands, from its pools. After each visit, it waits for the list of the ten nearest objects of
scatter to settle, and reads it.

It never saves the game. Its output is the raw log of ksptest.py: one section per visit, with where the pod was put
down and the list read.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], scatter.HOLDERS)
    options = parser.parse_args()
    save, = scatter.SAVES[scatter.HOLDERS][options.install]
    scatter.play_holders(options, save)


if __name__ == "__main__":
    main()
