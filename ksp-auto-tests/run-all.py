"""The integration tests of No More Workarounds: plays every automated test of ksp-auto-tests, one after the other,
against one running KSP with the mod installed as it ships.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3. Install in KSP: No More Workarounds with its default settings.cfg, KSP-Util-MCPServer, the KSP Diags the
test scripts read (Terrain Height, Landed Vessel, Scatter, Floating Origin, Terrain Quads, Suspension, Resource
Transfer), and, for the test that needs them, B9PartSwitch and ResourceTransferB9Test (transfers: in-flight-switch).
The bulldozer of Eve is left out (it needs KSPModBulldozer, and with it Parallax): the heavy rover of Eve, the same
rover with a full ore tank of nearly the same mass where the blade is, plays its case. Start KSP, wait for the main menu, then:

    python run-all.py --ksp <KSP folder> --folder <sandbox game> --prepare --out <results folder>

--prepare copies every save and craft of ksp-auto-tests into saves/<sandbox game> of --ksp first (the game is
created from the newest persistent.sfs found under saves/ if it does not exist yet); without it, the game is used as
it is. Each test starts from the space centre of that game (open_game), runs in its own folder under --out, where
output.txt keeps everything the script printed, and leaves KSP running for the next one. results.json, rewritten
after each test, gives its exit code and duration.

The exit code tells only that the script went to its end: whether the numbers match the test's page is read by
comparing each folder with the published results (the "Checked" pages of docs/, the lines.json of ksp-auto-tests).

    --list              the tests, their group and what each needs, nothing played
    --only <name> ...   these tests only (a group name selects the whole group)
    --skip <name> ...   all the tests but these
    --broken            also plays the tests known to be broken (see BROKEN)
    --settled           plays each loading test (see SETTLED) a second time, as <test>-settled: its save loaded,
                        everything left to come to rest, saved again as <save>-settled, and the test played from that
                        save. The first run measures a game saved before the mod, the second a game saved with it.
"""
import argparse
import gzip
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
K = "--keep-running --out {out}"
CHECK = "wheels/automation/check.py"

# (group, name, script relative to ksp-auto-tests, arguments). {out} is the test's folder under --out, and --folder
# is added by run-all.py itself.
TESTS = [
    ("construction", "colliders", "construction/construction-collider/automation/run-colliders.py", "--out {out}"),
    ("construction", "tools", "construction/construction-toolbar/automation/run-tools.py", "--out {out}"),
    ("interface", "circling", "interface/map-icon-circling/automation/run-circling.py", "--out {out}"),
    ("interface", "buttons", "interface/brakes-button/automation/run-buttons.py", "--out {out}"),
    ("interface", "filters", "interface/map-filter/automation/run-filters.py", "--out {out}"),
]
# Tracking Selection, protocol by protocol: lost-object is in BROKEN.
for protocol in ["terminate", "recover", "end-track", "lost-object", "filter", "clicks"]:
    TESTS.append(("interface", "selection-" + protocol, "interface/tracking-selection/automation/run-selection.py",
                  "--protocol %s --out {out}" % protocol))
TESTS += [
    ("robotics", "loose-lock", "robotics/robotics-loose-lock/automation/run-loose-lock.py", "--out {out}"),
    ("robotics", "menu-refresh", "robotics/robotics-menu-refresh/automation/run-menu-refresh.py", "--out {out}"),
    ("robotics", "hinge-lock", "robotics/robotics-servo-lock/automation/run-hinge-lock.py", "--out {out}"),
    ("robotics", "hinge-rover", "robotics/robotics-servo-lock/automation/run-hinge-rover.py", "--out {out}"),
    ("docking", "transfers", "docking/resource-transfer/automation/run-transfers.py", "--out {out}"),
    # The one protocol "all" leaves out: it needs B9PartSwitch and ResourceTransferB9Test.
    ("docking", "transfers-switch", "docking/resource-transfer/automation/run-transfers.py",
     "--protocol in-flight-switch --out {out}"),
    ("off-rails", "rollover", "off-rails/auto-strut/automation/run-rollover.py", "--out {out}"),
    # Its save is already written with this mod, once at rest: not in SETTLED. Its raw log goes to output.txt.
    ("stock-workarounds", "lone-parts-mun", "stock-workarounds/lone-parts/automation/run-loads.py",
     "--save lone-parts-mun-3 --loads 10 --keep-running"),
    ("stock-workarounds", "lone-parts-runway", "stock-workarounds/lone-parts/automation/run-lone-parts.py",
     "--save lone-parts-runway --loads 10 --skip Diag2-Rover " + K),
    ("stock-workarounds", "wheel-drop-kerbin", "stock-workarounds/lone-parts/automation/run-wheel-drop.py",
     "--save wheel-drop-kerbin --wheel 4029216261 --drop 760 470 --camera 12 17.19 25 --drops 3 " + K),
    ("stock-workarounds", "wheel-drop-mun", "stock-workarounds/lone-parts/automation/run-wheel-drop.py",
     "--save wheel-drop-mun --wheel 3086203544 --drop 820 400 --camera 12 17.19 30 --drops 3 " + K),
    ("wheels", "legs-slope", "wheels/terrain-grip/run-legs-slope.py", "--trials 2"),
    ("wheels", "legs-ice", "wheels/terrain-grip/run-legs-slope.py", "--save TerrainGripLegsIce --trials 2"),
    ("wheels", "tank-graze", "../docs/wheels/fixed-tuning/run-tank-graze.py", "--trials 10 " + K),
]
for case, trials in [("probe", 3), ("leg-kerbin", 3), ("lander", 3), ("lander-drop", 3), ("light-rover-eve", 3),
                     ("heavy-rover-eve", 3), ("hinge-rover-eve", 3),
                     ("hinge-rover-eve-manual", 3), ("crane-mun", 3), ("crane-mun-auto", 3),
                     ("end-stops-flat", 3), ("end-stops-slope", 3), ("end-stops-warp", 3), ("straight-line", 5)]:
    TESTS.append(("wheels", "check-" + case, CHECK,
                  "%s --trials %d --label modded --ksp {ksp} %s" % (case, trials, K)))

# The ground, the statics and the scatter: what Terrain Precision Fix published, in stock KSP only (the tests on
# Real Solar System, Kerbal Konstructs, Parallax or BurstPQS need those mods).
TERRAIN = "ground/terrain/automation/"
STATICS = "ground/statics/automation/"
SCATTER = "ground/scatter/automation/"
for body in ["kerbin", "mune", "minmus", "gilly"]:
    TESTS.append(("ground", "terrain-loading-" + body, TERRAIN + "run-loading.py",
                  "--save reload-%s-2parts --loads 6 %s" % (body, K)))
TESTS += [
    ("ground", "terrain-switching", TERRAIN + "run-switching.py", "--rounds 6 " + K),
    ("ground", "terrain-driving", TERRAIN + "run-driving.py", "--moves 3 " + K),
    # Its quads are judged by analyse-flight.py on the CSV files it writes.
    ("ground", "terrain-flight", TERRAIN + "run-flight.py", "--craft VAB/Quad-Rocket.craft " + K),
    ("ground", "rocs-loading", TERRAIN + "run-loading.py", "--save roc-mune-jeb --loads 6 " + K),
    ("ground", "statics-runway", STATICS + "run-runway.py", "--loads 6 " + K),
    ("ground", "scatter-loading-kerbin", SCATTER + "run-scatter-loading.py", "--save reference-kerbin --loads 12 " + K),
    ("ground", "scatter-loading-mun", SCATTER + "run-scatter-loading.py", "--save reference-mune --loads 12 " + K),
    ("ground", "scatter-holders-scenes", SCATTER + "run-scatter-holders.py", "scenes " + K),
    ("ground", "scatter-driving", SCATTER + "run-scatter-driving.py", "--loads 6 " + K),
    ("ground", "scatter-flight", SCATTER + "run-scatter-flight.py", K),
    ("ground", "scatter-holders-flight", SCATTER + "run-scatter-holders.py", "flight " + K),
    # These four start a new game: run-all.py gives each its own folder, emptied first, with only the crafts in it.
    ("ground", "statics-scene-changes", STATICS + "run-scene-changes.py",
     "--new-game CAREER --craft VAB/Diag3-Rocket.craft " + K),
    ("ground", "statics-destroyed-buildings", STATICS + "run-destroyed-buildings.py", K),
    ("ground", "statics-facility-levels", STATICS + "run-facility-levels.py", K),
    ("ground", "statics-time-warp", STATICS + "run-time-warp.py", "--ut 3600 " + K),
    # The long ones last.
    ("ground", "statics-driving-runway", STATICS + "run-driving-runway.py", "--moves 2 " + K),
    ("ground", "terrain-approach", TERRAIN + "run-approach.py", "--trips 6 " + K),
    # The rivet only matters below 50 frames per second: its page plays it with Frame Limit at 30 (see FRAME_RATE).
    ("construction", "anchor-base", "construction/ground-anchor/automation/run-anchor-on-a-static.py",
     "--from-save anchor-base-desert-airfield --only base --base a532bd19-b0e5-4eaf-aec8-8e3918f38d89 "
     "--alone 00882982-883c-466b-9ee6-b3677b3dad9c --loads 10 " + K),
]
# The frame rate a test is played at, capped by run-all.py for that test alone.
FRAME_RATE = {"anchor-base": 30}
NEW_GAME = {"statics-scene-changes", "statics-destroyed-buildings", "statics-facility-levels", "statics-time-warp"}

# The loading tests --settled plays a second time, from their save written again once everything in it has come to
# rest: the first loading measures a game saved before this mod (or before a fix moved a part's colliders), the second
# one a game saved with it. The other tests start from conditions their save sets on purpose.
SETTLED = {"lone-parts-runway", "terrain-loading-kerbin", "terrain-loading-mune",
           "terrain-loading-minmus", "terrain-loading-gilly", "rocs-loading"}
# At rest: every loaded vessel below this surface speed (m/s) for REST_HOLD seconds in a row, read once a second,
# after REST_MIN seconds at least (the rest of the loading scripts) and REST_MAX at most.
REST_SPEED, REST_HOLD, REST_MIN, REST_MAX = 0.005, 5, 15, 120

# Tests whose script cannot play them today, left out unless --broken is given.
BROKEN = {
    # It reads KSP.log to see when the object is lost, and KSP writes its log in a buffer: the line comes far later.
    "selection-lost-object": "reads KSP.log, written in a buffer",
    # The game locks the action group of the landing gear on this craft: the legs never fold.
    "check-lander": "the action group of the gear is locked by the game",
}


# The KSP Diags whose window run-all.py hides before each test, by the prefix of their tools in KSP-Util-MCPServer.
DIAGS = ["terrainheight", "landedvessel", "scatter", "floatingorigin", "terrainquads", "suspension", "resourcetransfer"]


def call(port, name, timeout=300, **args):
    """Calls one tool of KSP-Util-MCPServer, raising when it answers an error."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": name, "arguments": args}}).encode()
    request = urllib.request.Request("http://127.0.0.1:%d/mcp/" % port, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        result = json.loads(response.read())["result"]
    text = result["content"][0].get("text", "") if result["content"] else ""
    if result.get("isError"):
        raise RuntimeError(name + ": " + text)
    return text


def member(port, type_name, name, value=None):
    """Reads a static member of a Unity or KSP type, or writes it when value is given."""
    if value is None:
        return json.loads(call(port, "get_member", type=type_name, member=name))["value"]
    call(port, "set_member", type=type_name, member=name, value=value)


def limit_frame_rate(port, fps):
    """Caps the frame rate as Frame Limit of KSP's settings does, without restarting KSP: KSP reads the setting only
    on its way to the main menu, and Unity ignores the cap while vertical sync is on. fps None lifts the cap and gives
    vertical sync back. Returns the frame rate measured over two seconds."""
    if fps:
        member(port, "UnityEngine.QualitySettings", "vSyncCount", 0)
        member(port, "UnityEngine.Application", "targetFrameRate", fps)
    else:
        member(port, "UnityEngine.Application", "targetFrameRate", member(port, "GameSettings", "FRAMERATE_LIMIT"))
        member(port, "UnityEngine.QualitySettings", "vSyncCount", member(port, "GameSettings", "SYNC_VBL"))
    frames, seconds = member(port, "UnityEngine.Time", "frameCount"), member(port, "UnityEngine.Time", "realtimeSinceStartup")
    time.sleep(2)
    return (member(port, "UnityEngine.Time", "frameCount") - frames) / \
        (member(port, "UnityEngine.Time", "realtimeSinceStartup") - seconds)


def settle(port, folder, save):
    """Loads save, waits until every loaded vessel is at rest (see REST_SPEED), and saves the game as <save>-settled,
    the save the settled run plays. Returns the name of that save and the seconds the vessels took to come to rest;
    raises when they never do within REST_MAX."""
    call(port, "load_save", timeout=600, folder=folder, save=save)
    start, still = time.time(), 0
    while True:
        time.sleep(1)
        count = json.loads(call(port, "get_member", type="FlightGlobals", member="VesselsLoaded.Count"))["value"]
        values = json.loads(call(port, "get_member", type="FlightGlobals",
                                 members=["VesselsLoaded.%d.srfSpeed" % i for i in range(count)]))["values"]
        speed = max(v for v in values.values() if isinstance(v, (int, float)))
        still = still + 1 if speed < REST_SPEED else 0
        seconds = time.time() - start
        if still >= REST_HOLD and seconds >= REST_MIN:
            break
        if seconds > REST_MAX:
            raise RuntimeError("%s: still moving after %d s (%.4f m/s)" % (save, REST_MAX, speed))
    call(port, "save_game", folder=folder, save=save + "-settled")
    return save + "-settled", round(seconds)


def prepare(ksp, folder, crafts_only=False, prefer=None):
    """Copies every save and craft of ksp-auto-tests into saves/<folder> of ksp, unpacking .zip and .gz; with
    crafts_only, the crafts alone, in a folder emptied first, for a script that starts a new game there. Two files
    of the same name land on the same file: those under the folder prefer are copied last, so that they win (the
    statics' Diag3-Rover has no ladder, the ground anchor's has one)."""
    game = os.path.join(ksp, "saves", folder)
    if crafts_only and os.path.isdir(game):
        shutil.rmtree(game)
    for kind in ("VAB", "SPH"):
        os.makedirs(os.path.join(game, "Ships", kind), exist_ok=True)
    if not crafts_only and not os.path.exists(os.path.join(game, "persistent.sfs")):
        # Any sandbox persistent.sfs will do: every test loads its own save or launches its own craft.
        candidates = [os.path.join(ksp, "saves", d, "persistent.sfs") for d in os.listdir(os.path.join(ksp, "saves"))]
        candidates = [c for c in candidates if os.path.exists(c) and "Mode = SANDBOX" in open(c, errors="replace").read()]
        if not candidates:
            sys.exit("no sandbox game under %s to copy persistent.sfs from" % os.path.join(ksp, "saves"))
        shutil.copy(max(candidates, key=os.path.getmtime), os.path.join(game, "persistent.sfs"))
    paths = []
    for root, dirs, files in os.walk(os.path.dirname(HERE)):
        if "Missions" in root or os.sep + "obj" in root or os.sep + "GameData" in root:
            continue
        paths += [os.path.join(root, name) for name in files]
    if prefer:
        prefer = os.path.normcase(os.path.abspath(prefer)) + os.sep
        paths.sort(key=lambda p: os.path.normcase(p).startswith(prefer))
    count = 0
    for path in paths:
        name = os.path.basename(path)
        if crafts_only and not name.endswith(".craft"):
            continue
        if name.endswith(".sfs") and name != "persistent.sfs":
            shutil.copy(path, os.path.join(game, name))
        elif name.endswith(".sfs.zip"):
            with zipfile.ZipFile(path) as z:
                for member in z.namelist():
                    if member.endswith(".sfs"):
                        with open(os.path.join(game, os.path.basename(member)), "wb") as out:
                            out.write(z.read(member))
        elif name.endswith(".sfs.gz"):
            with gzip.open(path) as g, open(os.path.join(game, name[:-3]), "wb") as out:
                out.write(g.read())
        elif name.endswith(".craft"):
            text = open(path, encoding="utf-8", errors="replace").read()
            m = re.search(r"^\s*type\s*=\s*(\w+)", text, re.M)
            shutil.copy(path, os.path.join(game, "Ships", "SPH" if m and m.group(1) == "SPH" else "VAB", name))
        else:
            continue
        count += 1
    print("%d saves and crafts copied into %s" % (count, game), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--folder", help="the sandbox game under saves/ the tests are played in")
    parser.add_argument("--ksp", help="the KSP folder: for --prepare, and for the scripts that count KSP.log lines")
    parser.add_argument("--prepare", action="store_true", help="copy the saves and crafts into the game first")
    parser.add_argument("--out", default="results", help="where each test gets its folder, and results.json")
    parser.add_argument("--only", nargs="+", default=[], help="these tests or groups only")
    parser.add_argument("--skip", nargs="+", default=[], help="all the tests but these tests or groups")
    parser.add_argument("--broken", action="store_true", help="also play the tests known to be broken")
    parser.add_argument("--settled", action="store_true",
                        help="play the loading tests (SETTLED) a second time, from their save written again at rest")
    parser.add_argument("--list", action="store_true", help="list the tests, play nothing")
    parser.add_argument("--port", type=int, default=8770, help="the port of KSP-Util-MCPServer")
    args = parser.parse_args()

    names = {name for _, name, _, _ in TESTS} | {group for group, _, _, _ in TESTS}
    for name in args.only + args.skip:
        if name not in names:
            sys.exit("no test or group named %s (--list gives them)" % name)
    chosen = [t for t in TESTS
              if (not args.only or t[0] in args.only or t[1] in args.only)
              and t[0] not in args.skip and t[1] not in args.skip
              and (args.broken or t[1] not in BROKEN or t[1] in args.only)]
    if args.list:
        for group, name, script, extra in TESTS:
            mark = "  (broken: %s)" % BROKEN[name] if name in BROKEN else ""
            mark += "  (and %s-settled with --settled)" % name if name in SETTLED else ""
            print("%-18s %-26s %s %s%s" % (group, name, script, extra, mark))
        return
    if not args.folder:
        parser.error("--folder is needed to play the tests")
    if args.prepare:
        if not args.ksp:
            parser.error("--prepare needs --ksp")
        prepare(args.ksp, args.folder)

    os.makedirs(args.out, exist_ok=True)
    results = []
    if args.settled:
        # Each loading test, then its settled run right after it, named <test>-settled.
        chosen = [run for t in chosen
                  for run in ([t, (t[0], t[1] + "-settled", t[2], t[3])] if t[1] in SETTLED else [t])]
    for group, name, script, extra in chosen:
        out = os.path.abspath(os.path.join(args.out, name))
        os.makedirs(out, exist_ok=True)
        if ("{ksp}" in extra or name in NEW_GAME) and not args.ksp:
            sys.exit("%s needs --ksp" % name)
        folder = args.folder + "-" + name if name in NEW_GAME else args.folder
        command = [sys.executable, os.path.join(HERE, script), "--folder", folder]
        command += [a.replace("{out}", out).replace("{ksp}", args.ksp or "") for a in shlex.split(extra)]
        if args.port != 8770:
            command += ["--port", str(args.port)]
        try:
            if name in NEW_GAME:
                # new_game starts from the main menu, in a folder that holds no game yet. The main menu first:
                # leaving a game for it saves that game, which may be the one in the folder about to be emptied.
                if json.loads(call(args.port, "get_state")).get("scene") != "MAINMENU":
                    call(args.port, "go_to_scene", scene="MAINMENU")
                prepare(args.ksp, folder, crafts_only=True, prefer=os.path.dirname(command[1]))
            else:
                # Every test starts from the space centre of the test game: the one before may have ended anywhere.
                call(args.port, "open_game", folder=args.folder)
        except Exception as e:
            print("=== %s: KSP does not answer (%s), the series stops" % (name, e), flush=True)
            results.append({"group": group, "name": name, "code": None, "seconds": 0, "error": str(e)})
            break
        if name.endswith("-settled"):
            # The same script and arguments, from the save written again once everything has come to rest.
            i = command.index("--save") + 1
            try:
                command[i], rest = settle(args.port, args.folder, command[i])
            except RuntimeError as e:  # still moving, or KSP refused to save: this run only is lost
                print("=== %s: %s" % (name, e), flush=True)
                results.append({"group": group, "name": name, "code": None, "seconds": 0, "error": str(e)})
                continue
            print("=== %s: at rest after %d s, saved as %s" % (name, rest, command[i]), flush=True)
        # The windows of the Diags hide the scene: the Diags measure and record just as well hidden, and a script that
        # takes a screenshot of a table shows that window itself.
        for diag in DIAGS:
            try:
                call(args.port, diag + "_show_window", visible=False)
            except Exception:
                pass  # that Diag is not installed
        start = time.time()
        print("=== %s: %s" % (name, subprocess.list2cmdline(command)), flush=True)
        with open(os.path.join(out, "output.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(subprocess.list2cmdline(command) + "\n")
            if name in FRAME_RATE:
                fps = limit_frame_rate(args.port, FRAME_RATE[name])
                f.write("frame rate capped at %d: %.1f measured\n" % (FRAME_RATE[name], fps))
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                       encoding="utf-8", errors="replace", cwd=os.path.dirname(command[1]))
            for line in process.stdout:
                f.write(line)
                f.flush()
            code = process.wait()
            if name in FRAME_RATE:
                f.write("frame rate cap lifted: %.1f measured\n" % limit_frame_rate(args.port, None))
        seconds = round(time.time() - start)
        results.append({"group": group, "name": name, "code": code, "seconds": seconds})
        print("=== %s: exit %d in %d s" % (name, code, seconds), flush=True)
        with open(os.path.join(args.out, "results.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(results, f, indent=1)
    failed = [r["name"] for r in results if r["code"] != 0]
    print("=== %d tests played, %d failed%s" % (len(results), len(failed), (": " + ", ".join(failed)) if failed else ""))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
