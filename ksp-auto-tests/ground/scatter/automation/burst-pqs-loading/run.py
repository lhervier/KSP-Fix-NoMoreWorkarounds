"""Plays "Checking the scatter: under BurstPQS" (loading the same save): the protocol of "Checking the scatter: loading
the same save", BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-fix --log loads-burstpqs-fix.log.gz > loads-burstpqs-fix.txt

It loads scatter-burst-pqs-loading-kerbin then scatter-burst-pqs-loading-mun, the saves of the loading page under
other names, again and again (--loads), and after each load reads the object of scatter nearest to the craft with
KSP Diag - Scatter, as the loading page does (scatter.play_loads). It starts KSP from KSPDIR when none answers, and
quits it at the end unless --keep-running is given. --log copies KSP.log, where the extraction reads what BurstPQS and
this mod did with the terrain, and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per load, "<series> load <n>".
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], scatter.BURSTPQS_LOADING)
    parser.add_argument("--loads", type=int, default=12, help="how many loads of each save")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    scatter.play_loads(options, scatter.SAVES[scatter.BURSTPQS_LOADING][options.install])


if __name__ == "__main__":
    main()
