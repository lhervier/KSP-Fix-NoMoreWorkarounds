"""Plays "Parallax: a rock that comes and goes": a kerbal standing on a rock of Parallax Continued on the Mun, loaded
48 times with nothing played in between, and at each load the colliders Parallax gives the rocks near him counted.
Each install plays both saves, one after the other in the same session.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install parallax-colliders-stock --log flips-parallax-colliders-stock.log.gz > flips-parallax-colliders-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
rock-flips-mun-bob --loads times, then rock-flips-nmw --loads times: in each, Bob Kerman on EVA standing on a rock. Parallax gives a rock its collider only when a craft stands within a few metres of it, and KSP Diag -
Colliders lists the colliders near the craft: after each load, the script waits until the count of those of Parallax
has not changed for --settle seconds, then writes it. When the rock under the kerbal did not grow, there is one fewer.
--log copies KSP.log, where the extraction reads whether this mod ran, the loads and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per load, "<save> load <n>".
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], scatter.FLIPS)
    parser.add_argument("--loads", type=int, default=scatter.FLIPS_LOADS, help="how many loads of the save")
    parser.add_argument("--settle", type=float, default=scatter.FLIPS_SETTLE_S,
                        help="seconds the count of the colliders of Parallax must hold before it is written")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    scatter.play_flips(options, scatter.SAVES[scatter.FLIPS][options.install])


if __name__ == "__main__":
    main()
