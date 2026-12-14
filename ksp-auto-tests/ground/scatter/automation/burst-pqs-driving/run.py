"""Plays "Checking the scatter: under BurstPQS" (driving on while the world moves): the protocol of "Checking the
scatter: driving on while the world moves", BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-fix --log moves-burstpqs-fix.log.gz > moves-burstpqs-fix.txt

For each load of scatter-burst-pqs-driving-kerbin, the save of the driving page under another name (--loads), one move
of the origin of the world: the rover drives due south until it is --before metres from the origin, and the object of
scatter nearest to it is read by KSP Diag - Scatter just before the move, just after it, and as far on again with no
move, as the driving page does (scatter.play_moves). It starts KSP from KSPDIR when none answers, and quits it at the
end unless --keep-running is given. --log copies KSP.log, where the extraction reads what BurstPQS and this mod did with
the terrain, and the versions.

It never saves the game. Its output is the raw log of ksptest.py: sections "load <n> before", "after" and "again".
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], scatter.BURSTPQS_DRIVING)
    parser.add_argument("--loads", type=int, default=6, help="how many loads, one move of the origin each")
    parser.add_argument("--before", type=float, default=498.0,
                        help="how far from the origin the rover stops before the move, in metres (under 500)")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    scatter.play_moves(options, scatter.SAVES[scatter.BURSTPQS_DRIVING][options.install][0])


if __name__ == "__main__":
    main()
