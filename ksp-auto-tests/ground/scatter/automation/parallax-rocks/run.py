"""Plays "Checking the scatter: a rock of Parallax": a craft resting on a rock of Parallax Continued on the Mun, loaded
twelve times with an hour of time warp before each load, then the same in a KSP started again.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install parallax-stock --log rocks-parallax-stock.log.gz > rocks-parallax-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
scatter-parallax-rocks, a Mk1 command pod on an empty FL-T100 fuel tank on top of a rock of the Mun
(--loads times), and after each load but the last warps through --warp seconds of game time: the body turns in the
scene, and the rock and the ground under it are placed again from another orientation. For each load it does what a
player does: load the save, wait until the craft lies still, watch the live line of both instruments, KSP Diag -
Landed Vessel and KSP Diag - Terrain Height, until their digits stop moving, then record in both. Then it quits KSP,
starts it again and plays the same (--sessions in all). --log copies the KSP.log of every session, one after the
other: the extraction reads there where KSP moved the craft itself, what this mod wrote, and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per load, "session<s> load <n>".
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], scatter.ROCK)
    parser.add_argument("--loads", type=int, default=scatter.ROCK_LOADS, help="how many loads in each session")
    parser.add_argument("--warp", type=float, default=scatter.ROCK_WARP_S,
                        help="seconds of game time to warp through after each load but the last")
    parser.add_argument("--sessions", type=int, default=scatter.ROCK_SESSIONS, help="how many sessions of KSP")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    save, = scatter.SAVES[scatter.ROCK][options.install]
    scatter.play_rock(options, save)


if __name__ == "__main__":
    main()
