"""What the scripts of "Checking the statics" share, on top of ksptest.py: the installs, the game and the saves, the
loads of a save that holds two identical craft, one on a runway and one on the ground beside it, played and read by
KSP Diag - Landed Vessel and KSP Diag - Terrain Height, and their tables when they are extracted.

One game, statics, four installs: Kerbin and the runway of the KSC on stock (without this mod) and fix (with it); the
Mun and a runway placed there by Kerbal Konstructs on kk-stock and kk-fix, the same installs plus Kerbal Konstructs,
the two files of that runway merged into GameData, and KSP Diag - Colliders, which lists the colliders of the statics
near the craft.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import statics
    from statics import ksptest
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
# The mods of each install, stock first.
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt",
            "kk-stock": "mods-kk-stock.txt", "kk-fix": "mods-kk-fix.txt"}
GAME = "statics"
GAMES = {install: GAME for install in INSTALLS}


def checking(page, name):
    return os.path.join(CHECKING, page, name)


# The series of the loading page, by the body its save ends with: the body as the page names it, and the two craft,
# the one the save opens on first.
LOADING = {"kerbin": ("Kerbin", "on the grass", "on the runway"),
           "mun": ("the Mun", "on the ground", "on the Kerbal Konstructs runway")}
# The two craft of a save, in the order the protocol reads them.
CRAFTS = ("ground", "runway")


def saved_again(save):
    """The name of a save once saved again with this mod: statics-loading-kerbin → statics-loading-save-again-kerbin."""
    head, _, body = save.rpartition("-")
    return "%s-save-again-%s" % (head, body)


# The saves of the loading page, made by hand without this mod: their craft lie inside this mod's ground and would
# be thrown at every load. Steps 2 and 3 of _setup/setup.py load each with this mod, wait until both craft lie still,
# and save the game again (saved_again); the page loads the saves made again, on every install.
LOADING_STARTS = {"kerbin": "statics-loading-kerbin", "mun": "statics-loading-mun"}
# The two files of the runway Kerbal Konstructs places on the Mun: not in the save, merged into GameData.
KK_RUNWAY = os.path.join(checking("loading", "statics-loading-mun"), "GameData")

# The saves no script makes, by game; the first is a sandbox save, the persistent.sfs of the game is made from it.
PROVIDED = {GAME: [checking("loading", s + ".sfs.zip") for s in LOADING_STARTS.values()]}
# The saves each page loads, by install: a page is played in these installs alone.
SAVES = {
    "loading": {"stock": [saved_again(LOADING_STARTS["kerbin"])], "fix": [saved_again(LOADING_STARTS["kerbin"])],
                "kk-stock": [saved_again(LOADING_STARTS["mun"])], "kk-fix": [saved_again(LOADING_STARTS["mun"])]},
}
GAMEDATA = {"kk-stock": [KK_RUNWAY], "kk-fix": [KK_RUNWAY]}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, games=GAMES, gamedata=GAMEDATA)


def series_of(save):
    """The series a save plays: statics-loading-save-again-kerbin → kerbin."""
    return save.rsplit("-", 1)[1]


# --- Playing -----------------------------------------------------------------------------------------------------

# What each instrument records, and the live value the protocol waits for until it stops moving.
INSTRUMENTS = {"landedvessel": "SettledMm", "terrainheight": "CollisionSurfaceMm"}


def wait_for_digits(instrument, within=0.0005, hold=4, most=30):
    """What the protocol asks a player: watch the live line of the instrument until its digits stop moving (within
    0.0005 mm over two seconds, read every half second). Returns the seconds it took, or None when they still moved
    after most seconds."""
    last, still, waited = None, 0, 0.0
    while waited < most:
        value = ksptest.call(instrument + "_read")["live"][INSTRUMENTS[instrument]]
        still = still + 1 if last is not None and value is not None and abs(value - last) < within else 0
        if still >= hold:
            return waited
        last = value
        ksptest.wait(0.5)
        waited += 0.5
    return None


def record(colliders):
    """Waits for the digits of both instruments to stop moving, records in both, and reads the list of KSP Diag -
    Colliders when it is installed (colliders)."""
    ksptest.entry("digits", {i: wait_for_digits(i) for i in INSTRUMENTS})
    for instrument in INSTRUMENTS:
        ksptest.read(instrument + "_record")
    if colliders:
        ksptest.read("colliders_read")


def play_loads(options, saves):
    """Loads each save again and again (--loads). For each load, as the protocol asks: waits until both craft lie
    still, records on the craft the save opens on, switches to the other craft as the switch vessel key does, waits
    until it lies still again (four seconds at least: the protocol gives it three to five), and records there. Two
    sections per load, "<series> load <n> ground" and "<series> load <n> runway". It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    colliders = "colliders_read" in ksptest.tools()
    ksptest.open_game(folder)
    for save in saves:
        for load in range(1, options.loads + 1):
            ksptest.section("%s load %d %s" % (series_of(save), load, CRAFTS[0]))
            ksptest.read("load_save", folder=folder, save=save)
            for instrument in INSTRUMENTS:
                ksptest.call(instrument + "_clear")
            ksptest.hide_diag_windows()
            ksptest.wait_for_rest(speed=0.005, least=5, most=120)
            record(colliders)

            others = [v for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
            if len(others) != 1:
                raise RuntimeError("expected one other craft within range, found %d" % len(others))
            ksptest.section("%s load %d %s" % (series_of(save), load, CRAFTS[1]))
            ksptest.read("switch_vessel", vessel=others[0]["id"])
            ksptest.wait_for_rest(speed=0.005, least=4, most=120)
            record(colliders)
    ksptest.finish(options)


# --- Saving again with this mod ----------------------------------------------------------------------------------

# What this mod writes into a save: a node per vessel for each of its vessel modules, and skipGroundPositioning set on
# a craft in PRELAUNCH (KSP then skips its pass that sets a craft back onto the ground, which the mod replaces).
THIS_MOD_NODES = ("PhysicsHold", "LandedShapeModule")


def skip_flags(text):
    """skipGroundPositioning of each vessel of a save, by its persistent id: {pid: "True" or "False"}."""
    flags, pid = {}, None
    for line in text.splitlines():
        match = re.match(r"^\t\t\t(pid|skipGroundPositioning) = (\S+)\s*$", line)
        if match and match.group(1) == "pid":
            pid = match.group(2)
        elif match and pid is not None:
            flags[pid] = match.group(2)
    return flags


def strip_this_mod(path, start):
    """Takes out of a save what this mod wrote into it: the nodes of its vessel modules, and skipGroundPositioning of
    each vessel set back to its value in the save it started from (start, a .sfs or .sfs.zip): without this mod, KSP
    loads it as it would that save. Returns how many nodes it took out."""
    flags = skip_flags(ksptest.read_save(start).decode("utf-8"))
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines(keepends=True)
    kept, removed, i, pid = [], 0, 0, None
    while i < len(lines):
        if lines[i].strip() in THIS_MOD_NODES and i + 1 < len(lines) and lines[i + 1].strip() == "{":
            # The node, its braces and all it holds.
            depth, i = 0, i + 1
            while i < len(lines):
                text = lines[i].strip()
                depth += (text == "{") - (text == "}")
                i += 1
                if depth == 0:
                    break
            removed += 1
            continue
        line = lines[i]
        match = re.match(r"^(\t\t\t)(pid|skipGroundPositioning) = (\S+)(\s*)$", line)
        if match and match.group(2) == "pid":
            pid = match.group(3)
        elif match and pid in flags:
            line = "%sskipGroundPositioning = %s%s" % (match.group(1), flags[pid], match.group(4))
        kept.append(line)
        i += 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("".join(kept))
    return removed


def this_mod_left(path):
    """How many nodes of this mod's vessel modules a save on the disk holds."""
    with open(path, encoding="utf-8") as f:
        return sum(1 for line in f if line.strip() in THIS_MOD_NODES)


# --- Extracting --------------------------------------------------------------------------------------------------

def mm3(value):
    """A length in millimetres to three decimals, sign and thousands separated: +30.145, 600,065,104.439."""
    return "none" if value is None else format(value, "+,.3f")


def mm(value):
    """A length in millimetres to three decimals, thousands separated, no sign."""
    return "none" if value is None else format(value, ",.3f")


def float_step_mm(distance_mm):
    """The step of a float at that distance from the centre of the body, in millimetres: 2^(e - 23) m, e the exponent
    of the distance in metres."""
    return 2.0 ** (math.floor(math.log2(distance_mm / 1000.0)) - 23) * 1000.0


def moves_by_load(log):
    """KSP's own pass that sets a landed craft back onto the ground at loading, load by load: [None, "up 0.128m"...],
    one item per "initializing flight mode" of KSP.log (one per load, in order), the moves it wrote, or None."""
    loads = []
    for line in ksptest.log_lines(log, r"initializing flight mode|ground contact! - error\. Moving Vessel"):
        if "initializing flight mode" in line:
            loads.append(None)
        elif loads:
            move = re.search(r"Moving Vessel\s+(.*)$", line).group(1).strip()
            loads[-1] = move if loads[-1] is None else loads[-1] + ", " + move
    return loads


def explosions_by_load(log):
    """The parts KSP.log says exploded, load by load: [[], ["fuelTankSmallFlat"]...], one item per "initializing
    flight mode"."""
    loads = []
    for line in ksptest.log_lines(log, r"initializing flight mode|\) Exploded!!"):
        if "initializing flight mode" in line:
            loads.append([])
        elif loads:
            loads[-1].append(re.search(r"\] (\S+) \(", line).group(1) if re.search(r"\] (\S+) \(", line) else "?")
    return loads


def readings(raw, log):
    """The readings of a raw log of play_loads, in order: dicts with series, load, craft, the two records (landed,
    ground: None when the instrument recorded nothing), the list of KSP Diag - Colliders (None when not read), the
    situation of the craft flown, the seconds it took to lie still, whether the craft flown is another than the one
    loaded or switched to (replaced: a part of it broke off, and what is left is a vessel of its own), and the move KSP
    wrote in KSP.log at that load (None) and the parts it says exploded. Returns them with the count of "initializing
    flight mode" in KSP.log."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^(\w+) load (\d+) (\w+)$", title or "")
        if not match:
            continue
        reading = {"series": match.group(1), "load": int(match.group(2)), "craft": match.group(3), "landed": None,
                   "ground": None, "colliders": None, "situation": None, "rest": None, "replaced": False}
        expected = None
        for e in entries:
            if e["source"] == "load_save":
                expected = (e["data"].get("vessel") or {}).get("id")
            elif e["source"] == "switch_vessel":
                expected = (e.get("args") or {}).get("vessel")
            elif e["source"] == "rest":
                reading["rest"] = None if e["data"].get("timeout") else e["data"]["seconds"]
                active = [v for v in e["data"].get("vessels", []) if v.get("active")]
                reading["situation"] = active[0].get("situation") if active else None
                reading["replaced"] = bool(active and expected and active[0].get("id") != expected)
            elif e["source"] == "landedvessel_record":
                reading["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                reading["ground"] = e["data"]
            elif e["source"] == "colliders_read":
                reading["colliders"] = e["data"]
        found.append(reading)
    moves, exploded = moves_by_load(log), explosions_by_load(log)
    for r in found:
        r["moved by KSP"] = moves[r["load"] - 1] if r["load"] - 1 < len(moves) else None
        r["exploded"] = exploded[r["load"] - 1] if r["load"] - 1 < len(exploded) else []
    return found, len(moves)


def value(record, key):
    return None if record is None else record.get(key)


def spread(values):
    values = [v for v in values if v is not None]
    return max(values) - min(values) if values else None


def by_load(found, cell):
    """{load: {craft: cell of its reading}}."""
    rows = {}
    for r in found:
        rows.setdefault(r["load"], {})[r["craft"]] = cell(r)
    return rows


def step_of(cells):
    """The runway minus the ground, from {craft: value}; None when one is missing."""
    ground, runway = cells.get(CRAFTS[0]), cells.get(CRAFTS[1])
    return None if ground is None or runway is None else runway - ground


def heights_table(found, key, record, label, first_apart):
    """The table of one height by load: the craft on the ground, the craft on the runway, the step between them; then
    the spread of each over every load, and, with first_apart, over the loads from the second on. A reading of a craft
    replaced (a part of it exploded) is shown, marked, and left out of the spreads: it reads another craft."""
    shown = by_load(found, lambda r: value(r[record], key))
    rows_by_load = by_load(found, lambda r: None if r["replaced"] else value(r[record], key))
    replaced = by_load(found, lambda r: r["replaced"])
    loads = sorted(rows_by_load)
    rows = []
    for n in loads:
        cells = [mm(shown[n].get(c)) + (" *(exploded)*" if replaced[n].get(c) else "") for c in CRAFTS]
        step = mm3(step_of(shown[n])) + (" *(left out)*" if any(replaced[n].values()) else "")
        rows.append([n] + cells + [step])

    def spreads(chosen):
        columns = [[rows_by_load[n].get(c) for n in chosen] for c in CRAFTS]
        steps = [step_of(rows_by_load[n]) for n in chosen]
        return ["**%s mm**" % ("none" if s is None else "%.3f" % s) for s in
                (spread(columns[0]), spread(columns[1]), spread(steps))]

    rows.append(["**lowest to highest**"] + spreads(loads))
    if first_apart:
        rows.append(["**the same, from load 2**"] + spreads(loads[1:]))
    series = found[0]["series"] if found else "kerbin"
    _, ground, runway = LOADING.get(series, (series, CRAFTS[0], CRAFTS[1]))
    return ksptest.table(["load", "%s, %s" % (label, ground), "%s, %s" % (label, runway), "**step**"], rows)


def collider_names(listing):
    """The colliders of the statics a reading of KSP Diag - Colliders lists, those of the ground left out: {name: on}."""
    names = {}
    for c in (listing or {}).get("colliders", []):
        if "groundLevel" not in c:
            names[c["name"]] = c.get("on")
    return names


# What this mod writes in KSP.log: the statics fix once when installed, at the Info level.
STATICS_INSTALLED = r"\[NMW/Statics\] Statics fix installed"
# The assemblies of the mods the installs of Kerbal Konstructs add, as KSP.log names them.
KK_VERSIONS = ["KerbalKonstructs", "CustomPreLaunchChecks", "KSPDiagColliders"]


def extract_loads(raw, log, versions=()):
    """Prints the Markdown of the loads of a save, from the raw log of play_loads and the KSP.log of its session.
    First the tables the page shows: Settled by load, for both craft and the step between them, with their spread;
    the spread of On rails; Moved by load; the ground under each craft by load (Ground under craft, the collision
    surface the ray of KSP Diag - Terrain Height meets), with the step and their spread, and the spread of the height
    KSP computes there; on the Mun, the spreads again from the second load on, and the colliders of the statics KSP
    Diag - Colliders lists at some loads only. Then a section the page does not show, for validate.py: what KSP.log
    says, the versions of versions, and every reading."""
    found, inits = readings(raw, log)
    first_apart = any(r["series"] == "mun" for r in found)
    series = found[0]["series"] if found else "kerbin"
    body, ground, runway = LOADING.get(series, (series, CRAFTS[0], CRAFTS[1]))

    print("## Settled (mm)")
    print()
    print(heights_table(found, "SettledMm", "landed", "*Settled*", first_apart))
    print()
    print("## On rails")
    print()
    rows = []
    for craft, name in zip(CRAFTS, (ground, runway)):
        rails = [value(r["landed"], "OnRailsMm") for r in found if r["craft"] == craft and not r["replaced"]]
        known = [v for v in rails if v is not None]
        step = float_step_mm(known[0]) if known else None
        rows.append([name, mm(known[0]) if known else "none", "%.3g mm" % step if step else "none",
                     "%.3f mm" % spread(known) if known else "none"])
    print(ksptest.table(["craft", "*On rails*, first load", "float step there", "spread of *On rails*"], rows))
    print()
    print("## Moved (mm)")
    print()
    moved = by_load(found, lambda r: mm3(value(r["landed"], "MovedMm")) + (" *(exploded)*" if r["replaced"] else ""))
    print(ksptest.table(["load", ground, runway],
                        [[n, moved[n].get(CRAFTS[0], "none"), moved[n].get(CRAFTS[1], "none")] for n in sorted(moved)]))
    print()
    print("## Ground under craft (mm)")
    print()
    print(heights_table(found, "CollisionSurfaceMm", "ground", "*Ground under craft*", first_apart))
    print()
    computed = [spread([value(r["ground"], "ComputedTerrainMm") for r in found if r["craft"] == c]) for c in CRAFTS]
    print(ksptest.table(["the height KSP computes", ground, runway],
                        [["lowest to highest"] + ["%s mm" % ("none" if s is None else "%.3f" % s) for s in computed]]))
    print()
    listed = [r for r in found if r["colliders"] is not None]
    if listed:
        print("## Colliders of the statics")
        print()
        # The colliders on at every reading of the same craft: the list covers a radius around the craft flown.
        everywhere = {c: set.intersection(*[set(n for n, on in collider_names(r["colliders"]).items() if on)
                                            for r in listed if r["craft"] == c] or [set()]) for c in CRAFTS}
        rows = []
        for r in listed:
            names = collider_names(r["colliders"])
            apart = sorted("%s%s" % (n, "" if on else " (off)") for n, on in names.items()
                           if n not in everywhere[r["craft"]])
            rows.append([r["load"], runway if r["craft"] == CRAFTS[1] else ground,
                         sum(1 for on in names.values() if on), ", ".join(apart) or "—"])
        print(ksptest.table(["load", "craft flown", "colliders on", "not on at every reading"], rows))
        print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["initializing flight mode", inits],
        ["Moving Vessel", len(ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel"))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))]]))
    if versions:
        print()
        print("### Versions")
        print()
        print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                      in ksptest.log_versions(log, versions).items()]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["series", "load", "craft", "situation", "rest (s)", "colliders read", "replaced",
                         "exploded at that load", "moved by KSP"],
                        [[r["series"], r["load"], r["craft"], r["situation"] or "none",
                          "none" if r["rest"] is None else r["rest"], "yes" if r["colliders"] is not None else "no",
                          "yes" if r["replaced"] else "no", ", ".join(r["exploded"]) or "—",
                          r["moved by KSP"] or "—"] for r in found]))
