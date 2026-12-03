"""Plays the protocol of "Checking the ground: in flight": a rocket held on the launchpad, its engine lit, then let go
and left to fly until it falls into the sea, with a Log of KSP Diag - Terrain Quads about once a second.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log flight-kerbin-stock.log.gz > flight-kerbin-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
of the install at the space centre (terrain, or terrain-rss under Real Solar System) and launches Quad-Rocket from the
Vehicle Assembly Building onto the launchpad, a kerbal aboard, held by its launch clamp. It turns on Infinite
Propellant and Infinite Electricity, SAS, the throttle to full, activates the first stage (the engine lights, the
clamp still holds), waits a second and takes the first Log; then activates the second stage (the clamp lets go) and takes a Log every --period seconds, on a clock of its own,
touching nothing else, until the craft is no longer flying: destroyed, landed or in the sea. It saves no save of its
own (KSP writes persistent.sfs as the craft is launched).

The quads the Logs write fill some 40 MB: right after the flight, it reads the two files of the Logs (quads.py) and
writes what it finds to the raw log; with --keep-quads <folder>, it also copies both files there.

Its output is the raw log of ksptest.py: a section "flight", one entry "log" per Log, what it answered with the state
of the craft; a section "files", the rows of the Logs file and the measures of quads.py.
"""
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
import quads  # noqa: E402
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def take_log():
    """A Log, as the button does, and the state of the craft at that moment, to the raw log."""
    vessel = ksptest.call("get_state").get("vessel") or {}
    answer = ksptest.call("terrainquads_log")
    answer.update({"altitude": vessel.get("altitude"), "surfaceSpeed": vessel.get("surfaceSpeed"),
                   "situation": vessel.get("situation")})
    ksptest.entry("log", answer)
    ksptest.note("Log %d: %d quads, %d origin shift(s), %s m, %s m/s" % (
        answer["log"], answer["quads"], answer["originShifts"],
        "%.0f" % vessel["altitude"] if vessel else "-", "%.0f" % vessel["surfaceSpeed"] if vessel else "-"))
    return answer


def flying(name, flown):
    """The craft still flying: the active vessel, called name, not destroyed, and not back on the ground or in the sea
    once it has flown (flown: it was seen FLYING). Until then PRELAUNCH and LANDED count as flying: the game may keep
    either a moment after the clamp lets go, the craft still touching the launchpad. Returns (flying, vessel)."""
    vessel = ksptest.call("get_state").get("vessel")
    if vessel is None or vessel["name"] != name or vessel.get("destroyed"):
        return False, vessel
    return not (flown and vessel["situation"] in ("LANDED", "SPLASHED")), vessel


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "flight")
    parser.add_argument("--period", type=float, default=1.0, help="seconds of real time between two Logs")
    parser.add_argument("--most", type=float, default=300.0, help="seconds of real time the flight may last at most")
    parser.add_argument("--keep-quads", help="a folder to copy the two files of the Logs into")
    options = parser.parse_args()

    ksptest.begin(options)
    folder = terrain.GROUP.folder(options)
    ksptest.section("launch")
    # From the space centre, whatever the scene: a craft is launched from there.
    ksptest.call("open_game", folder=folder)
    craft = os.path.basename(terrain.CRAFTS["flight"][0])
    state = ksptest.read("launch_vessel", craft="VAB/" + craft, site="LaunchPad")
    name = state["vessel"]["name"]
    ksptest.read("set_cheats", infinite_fuel=True, infinite_electricity=True)
    ksptest.read("set_flight", throttle=1.0, sas=True)

    ksptest.section("flight")
    # The first stage lights the engine; the launch clamp holds the craft until the second.
    ksptest.read("stage")
    ksptest.wait(1)
    answers = [take_log()]
    ksptest.read("stage")
    ksptest.note("lift-off")
    start, tick, end, flown = time.monotonic(), 1, None, False
    while time.monotonic() - start < options.most:
        delay = start + tick * options.period - time.monotonic()
        if delay > 0:
            time.sleep(delay)
        tick += 1
        still, vessel = flying(name, flown)
        if not still:
            end = {"vessel": None if vessel is None else vessel["name"],
                   "situation": None if vessel is None else vessel["situation"],
                   "destroyed": None if vessel is None else vessel.get("destroyed")}
            break
        answers.append(take_log())
        flown = flown or answers[-1]["situation"] == "FLYING"
    ksptest.entry("end", end or {"timeout": options.most})

    ksptest.section("files")
    logs_file, quads_file = answers[-1]["logsFile"], answers[-1]["quadsFile"]
    ksptest.entry("analysis", quads.analyse(logs_file, quads_file, [a["log"] for a in answers]))
    if options.keep_quads:
        os.makedirs(options.keep_quads, exist_ok=True)
        for path in (logs_file, quads_file):
            shutil.copy2(path, options.keep_quads)
    ksptest.finish(options)


if __name__ == "__main__":
    main()
