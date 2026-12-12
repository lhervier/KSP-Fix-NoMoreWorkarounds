"""Plays "Kopernicus: scatter with colliders": a kerbal standing on a boulder in a desert of Kerbin, under Kopernicus
with the patch that gives the stock scatter colliders, loaded again and again, and after each load the collider of
every object of scatter near it read against the object drawn, with KSP Diag - Scatter.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install kopernicus-stock --log colliders-kopernicus-stock.log.gz > colliders-kopernicus-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
scatter-scatter-with-colliders, Jebediah out on EVA on a boulder next to his Mk1 command pod (--loads times). After
each load, it waits for the list of the ten nearest objects of scatter to settle (the same objects, at the same root
points, three times a second apart), then pins each one that carries a collider and records its line: its root point,
and the gap between where the physics engine holds its collider and where it is drawn. --log copies KSP.log, where
the extraction reads what this mod wrote and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per load, "load <n>".
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], scatter.COLLIDERS)
    parser.add_argument("--loads", type=int, default=scatter.COLLIDER_LOADS, help="how many loads of the save")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    save, = scatter.SAVES[scatter.COLLIDERS][options.install]
    scatter.play_colliders(options, save)


if __name__ == "__main__":
    main()
