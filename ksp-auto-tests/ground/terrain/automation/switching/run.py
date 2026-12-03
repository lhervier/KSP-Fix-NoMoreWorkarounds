"""Plays the protocol of "Checking the culprit: switching to a craft far away": load a save flying a rover, its target a
capsule landed 1.97 km away, then switch to the capsule, round after round.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log switches-stock.log.gz > switches-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Each round loads
terrain-switching, which opens on the rover with the capsule as its target, loaded but packed, held where the save
put it; it records in both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain Height, three seconds after
the scene opens (line 1). Then it switches to the capsule as the ] key does, waits four seconds and for the digits of
both instruments to stop moving, and records again (line 2). It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "round <n> line <k>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def record(round_, line):
    """One line of the protocol: Record in both instruments, and the craft flown."""
    ksptest.section("round %d line %d" % (round_, line))
    ksptest.read("landedvessel_record")
    ksptest.read("terrainheight_record")
    ksptest.entry("flying", ksptest.call("get_state")["vessel"]["name"])


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "switching")
    parser.add_argument("--rounds", type=int, default=6, help="how many rounds")
    options = parser.parse_args()

    ksptest.begin(options)
    folder = terrain.GROUP.folder(options)
    ksptest.open_game(folder)
    for round_ in range(1, options.rounds + 1):
        ksptest.section("round %d load" % round_)
        ksptest.read("load_save", folder=folder, save=terrain.SAVES["switching"][options.install][0])
        for instrument in terrain.INSTRUMENTS:
            ksptest.call(instrument + "_clear")
            ksptest.call(instrument + "_show_window", visible=False)
        targets = [v for v in ksptest.call("list_vessels") if v["target"]]
        if len(targets) != 1:
            raise SystemExit("the save should open with the capsule as the target of the rover")
        ksptest.entry("target", {"name": targets[0]["name"], "distance": round(targets[0]["distance"], 1)})
        # Line 1: flying the rover, the capsule packed, held where the save put it.
        ksptest.wait(3)
        record(round_, 1)
        # Line 2: the capsule flown, physics running on it, its digits still.
        ksptest.call("switch_vessel", vessel=targets[0]["id"])
        ksptest.wait(4)
        ksptest.entry("digits", {i: terrain.wait_for_digits(i) for i in terrain.INSTRUMENTS})
        record(round_, 2)
    ksptest.finish(options)


if __name__ == "__main__":
    main()
