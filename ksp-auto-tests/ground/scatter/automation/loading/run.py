"""Plays the protocol of "Checking the scatter: loading the same save": a Mk1 command pod landed on Kerbin, where the
scatter is grass and trees, then one landed on the Mun, where it is rocks, each loaded again and again, and the object
of scatter nearest to it read by KSP Diag - Scatter after each load.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log loads-stock.log.gz > loads-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. For each save,
scatter-loading-kerbin then scatter-loading-mun, and each load (--loads): it loads the save, waits for the list of the
nearest objects of scatter to settle (its first line the same object, at the same root point, twice a second apart),
pins the first and records its line: its root point against the centre of the body and against the ground under it.
--log copies KSP.log, where the extraction reads what this mod wrote and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per load, "<series> load <n>".
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], "loading")
    parser.add_argument("--loads", type=int, default=12, help="how many loads of each save")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    scatter.play_loads(options, scatter.SAVES["loading"][options.install])


if __name__ == "__main__":
    main()
