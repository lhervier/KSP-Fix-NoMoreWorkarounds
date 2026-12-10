"""Plays the protocol of "Checking the scatter: in flight": a Mk1 command pod in a circular equatorial orbit 5 km over
the Mun, loaded once, and at a few moments of its flight the object of scatter nearest to it read by KSP Diag -
Scatter, then followed for a few seconds while the pod flies on and the origin of the world follows it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log flight-stock.log.gz > flight-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
scatter-flight; --first seconds after the load, then every --every seconds, --records times, it pins the nearest
object of scatter and records its line as it is pinned, 1 s later and 4 s later. --log copies KSP.log, where the
extraction reads what this mod wrote and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per record, "record <n>", with the
seconds since the load.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], "flight")
    parser.add_argument("--records", type=int, default=5, help="how many records along the flight")
    parser.add_argument("--first", type=float, default=30, help="seconds after the load of the first record")
    parser.add_argument("--every", type=float, default=120, help="seconds between two records")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    scatter.play_flight(options, scatter.SAVES["flight"][options.install][0])


if __name__ == "__main__":
    main()
