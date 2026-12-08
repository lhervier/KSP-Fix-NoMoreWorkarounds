"""Plays the protocol of "Checking the culprit: launching from a launch pad of Making History": a capsule launched from
the Desert Launch Site in several sessions of KSP, one launch each, and the deck under it read each time.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run, KSP closed:

    python run.py --install stock --log launches-stock.log.gz > launches-stock.txt

For each session (--sessions), as the protocol asks a player: it starts KSP from KSPDIR, opens the game statics at
the space centre, sets the time of day (--ut at the first session, --step seconds later at each of the others), and
launches Capsule from the Desert Launch Site, as the Launch button of the editor does. It waits three seconds and for
the digits of KSP Diag - Terrain Height to stop moving, records the deck under the capsule, recovers the capsule (so
that the game holds no craft at the next session), and quits KSP. The launch pad sets itself on the ground once in a
session, at its first launch, and says in KSP.log when it lifts itself: the KSP.log of every session is kept, one after
the other, in the file --log names.

Its output is the raw log of ksptest.py: one section per session, "session <n>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], "launch-pad")
    parser.add_argument("--sessions", type=int, default=6, help="how many sessions of KSP, one launch each")
    parser.add_argument("--ut", type=float, default=48955.0,
                        help="the time of the first launch, in seconds of game time: daytime at the Desert Launch Site")
    parser.add_argument("--step", type=float, default=317.0, help="seconds of game time between two launches")
    options = parser.parse_args()
    statics.play_launch_pad(options, statics.LAUNCHED["launch-pad"][0])


if __name__ == "__main__":
    main()
