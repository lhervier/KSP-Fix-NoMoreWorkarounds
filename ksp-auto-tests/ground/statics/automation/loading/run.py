"""Plays the protocol of "Checking the statics: loading the same save": two identical craft, one on a runway and one
on the ground beside it, the same save loaded again and again.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log loads-stock.log.gz > loads-stock.txt

--install names the install KSP runs, and so the save loaded: statics-loading-save-again-kerbin on stock and fix,
statics-loading-save-again-mun on kk-stock and kk-fix. It starts KSP from KSPDIR when none answers, and quits it at
the end unless --keep-running is given.

For each load it does what a player does: load the save, wait until both craft lie still, watch the live line of both
instruments until their digits stop moving, and record in both on the craft the save opens on, the one on the ground;
then switch to the craft on the runway, as the switch vessel key does, wait again, and record there. KSP Diag - Landed
Vessel reads the craft (On rails, where the save puts it; Settled, where it comes to rest; Moved, the difference), KSP
Diag - Terrain Height the first surface under it (Ground under craft: on the runway, its deck). On the Mun, it also
reads the list of KSP Diag - Colliders at each stop: the colliders of the statics near the craft, and whether each is
on. It never saves the game.

Its output is the raw log of ksptest.py: two sections per load, "<series> load <n> ground" and "... runway", one JSON
entry per reading. extract.py reads it with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], "loading")
    parser.add_argument("--loads", type=int, default=6, help="how many loads of the save")
    parser.add_argument("--save", nargs="+", help="other saves to load, without .sfs")
    options = parser.parse_args()
    statics.play_loads(options, options.save or statics.SAVES["loading"][options.install])


if __name__ == "__main__":
    main()
