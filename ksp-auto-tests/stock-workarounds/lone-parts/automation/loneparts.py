"""What the scripts of "Checking parts lying alone" share, on top of ksptest.py: the installs and the saves, the setup
of a page, the parts lying alone recorded when they play, the loads two pages play, and their tables when they are
extracted.

The parts, each a craft of a single part, as KSP Diag - Landed Vessel reads them: around the crane on the Mun, two
TR-2L rover wheels, two Z-400 batteries, SP-W 3x2 solar panels and a cubic octagonal strut; on the runway, two TR-2L
wheels, two Z-400 batteries and two OX-STAT photovoltaic panels.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    from loneparts import ksptest
    import loneparts
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
# The sandbox game the tests are played in, under saves/ of KSPDIR.
FOLDER = "lone-parts"
# The mods of each install: stock (without this mod) and fix (this mod as installed).
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
# The saves no script makes, put into the game by _setup/setup.py; the first is a sandbox save, the persistent.sfs
# of the game is made from it. Each page has its own: lone-parts-wheel-drop is a copy of lone-parts-loading.
PROVIDED = [os.path.join(CHECKING, "runway", "lone-parts-runway.sfs.zip"),
            os.path.join(CHECKING, "loading", "lone-parts-loading.sfs.zip"),
            os.path.join(CHECKING, "wheel-drop", "lone-parts-wheel-drop.sfs.zip")]
# The save each page loads, by install.
SAVES = {
    "loading": {"stock": "lone-parts-loading-set-down", "fix": "lone-parts-loading-save-again"},
    "runway": {"stock": "lone-parts-runway", "fix": "lone-parts-runway"},
    "wheel-drop": {"stock": "lone-parts-wheel-drop", "fix": "lone-parts-wheel-drop"},
}


# --- Setting up --------------------------------------------------------------------------------------------------

def mods(install):
    """The mods of an install, read from its mods.txt."""
    return ksptest.read_mods(os.path.join(AUTOMATION, INSTALLS[install]))


def ours():
    """Our mods, those of every install: a setup takes out of GameData those its install leaves out."""
    return [m for install in INSTALLS for m in mods(install) if m["source"] == "github"]


def describe(installs, options):
    """What a setup will put into GameData for each install, for the confirmation."""
    lines = []
    for install in installs:
        if options.no_install:
            lines.append("%s: no mod installed, GameData checked against %s" % (install, INSTALLS[install]))
            continue
        lines.append("%s (%s):" % (install, INSTALLS[install]))
        lines += ["  " + ksptest.provenance(m, options.from_github) for m in mods(install)]
    return lines


def prepare(ksp, install, options):
    """Puts the install in ksp, KSP closed: the settings.cfg of the tests, and the mods of install (with
    --no-install, GameData checked against them instead)."""
    ksptest.put_settings(ksp)
    wanted = mods(install)
    if options.no_install:
        problems = ksptest.check_mods(ksp, wanted, ours())
        if problems:
            raise SystemExit("GameData does not match %s: %s" % (INSTALLS[install], "; ".join(problems)))
        ksptest.say("GameData holds our mods as %s lists them (CKAN's are not checked)" % INSTALLS[install])
    else:
        ksptest.install_mods(ksp, wanted, ours(), options.from_github, options.ckan)


def setup_page(description, page):
    """The setup of a page: the install --install asks for, in KSPDIR, once the game holds the save the page loads
    (_setup/setup.py makes them)."""
    parser = ksptest.setup_arguments(description)
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    parser.add_argument("--folder", default=FOLDER, help="the sandbox game under saves/ (default: %s)" % FOLDER)
    options = parser.parse_args()
    ksp = ksptest.ksp_folder()
    save = SAVES[page][options.install]
    if not os.path.isfile(os.path.join(ksp, "saves", options.folder, save + ".sfs")):
        raise SystemExit("the game %s holds no %s: run _setup/setup.py first" % (options.folder, save))
    ksptest.confirm(ksp, describe([options.install], options), options.yes)
    prepare(ksp, options.install, options)
    ksptest.say("ready: %s on %s, from %s" % (page, options.install, save))


def run_arguments(description, page):
    """The arguments of the script that plays a page: those of every test script, the game folder lone-parts by
    default, and --install, which names the save loaded."""
    parser = ksptest.arguments(description, folder=FOLDER)
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS),
                        help="the install KSP runs: picks the save (%s)" %
                             ", ".join("%s: %s" % kv for kv in sorted(SAVES[page].items())))
    parser.add_argument("--save", help="another save to load, without .sfs")
    return parser

# The parts, by their name in the game, as the pages name them, in the order of their columns; "wheel 1",
# "wheel 2"... in the order of their records.
LABELS = [("wheelMed", "wheel"), ("ksp.r.largeBatteryPack", "battery"), ("solarPanels1", "solar panels"),
          ("strutCube", "strut"), ("solarPanels5", "panel")]
COUNTED = {"wheel", "battery", "panel"}
# The parts around the crane, and those on the runway.
PARTS = ["wheel 1", "wheel 2", "battery 1", "battery 2", "solar panels", "strut"]
RUNWAY_PARTS = ["wheel 1", "wheel 2", "battery 1", "battery 2", "panel 1", "panel 2"]
ORDER = PARTS + ["panel 1", "panel 2"]


# --- Playing ---------------------------------------------------------------------------------------------------

def lone_parts():
    """The ids of the parts lying alone: the crafts of one part loaded around the kerbal flown, the kerbal aside."""
    ids = []
    for vessel in ksptest.call("list_vessels"):
        if not vessel["loaded"] or vessel["active"]:
            continue
        parts = ksptest.call("list_parts", vessel=vessel["id"])
        if len(parts) == 1 and not parts[0]["name"].startswith("kerbalEVA"):
            ids.append(vessel["id"])
    return ids


def record_parts():
    """Records each part lying alone (lone_parts): sets it as target and records it with the instrument, then reads
    its part (and for a wheel, whether it touches the ground). Both go to the raw log, the record first: it does not
    name its part, the list_parts after it does."""
    for vessel in lone_parts():
        ksptest.call("set_target", vessel=vessel)
        # The instrument reads its target once per frame.
        ksptest.wait(0.5)
        ksptest.read("landedvessel_record")
        ksptest.read("list_parts", vessel=vessel)
    ksptest.call("set_target")


# The camera of the scripts that set parts down: 16 m from Récas, heading -20 deg, pitch 45 deg.
CAMERA = dict(distance=16, heading=-20, pitch=45)
# The top of an inventory slot lies under the mask of the time warp's "to sunrise" button, which takes the click:
# the slot is clicked this many pixels below its middle.
SLOT_BELOW_MIDDLE = 22


def set_down(spot, what):
    """Sets the part held by the mouse down at spot, as a player does: the part follows the pointer once it moves
    (held still, it stays where it was taken, red against the crane), then the click on the ground drops it."""
    for share in (0.5, 1.0):
        ksptest.call("mouse_move", x=640 + (spot[0] - 640) * share, y=400 + (spot[1] - 400) * share)
        ksptest.wait(0.3)
    held = ksptest.call("read_inventories")["held"]["part"]
    ksptest.call("mouse_click", x=spot[0], y=spot[1])
    ksptest.wait(0.5)
    tool = ksptest.call("construction_tool")
    ksptest.entry("set_down", {"part": what, "held": held, "spot": spot, "placed": tool["selectedPart"] is None})
    if tool["selectedPart"] is not None:
        raise SystemExit("%s: not set down at %s" % (what, spot))


# --- Extracting --------------------------------------------------------------------------------------------------

def parts(entries):
    """The parts recorded in the entries of a section, labelled as the pages name them, in the order of their
    columns: dicts with label, name, highest and moved (mm), and wheel (None, or {"grounded": ...})."""
    found, record = [], None
    for entry in entries:
        if entry["source"] == "landedvessel_record":
            record = entry["data"]
        elif entry["source"] == "list_parts" and record is not None:
            part = entry["data"][0]
            found.append({"name": part["name"], "highest": record["HighestMm"], "moved": record["MovedMm"],
                          "wheel": part.get("wheel")})
            record = None
    seen = {}
    for part in found:
        label = dict(LABELS)[part["name"]]
        if label in COUNTED:
            seen[label] = seen.get(label, 0) + 1
            label = "%s %d" % (label, seen[label])
        part["label"] = label
    return sorted(found, key=lambda p: ORDER.index(p["label"]))


def parts_table(found, rows):
    """The table of the parts, one column per part; rows among "highest", "moved" and "at rest"."""
    lines = {
        "highest": ["Highest (mm)"] + [ksptest.signed_mm(p["highest"]) for p in found],
        "moved": ["Moved (mm)"] + [ksptest.signed_mm(p["moved"]) for p in found],
        "at rest": ["at rest"] + [("on its tyre" if p["wheel"]["grounded"] else "off its tyre") if p["wheel"]
                                  else "—" for p in found],
    }
    return ksptest.table([""] + [p["label"] for p in found], [lines[r] for r in rows])


def rest_table(entries):
    """How long the crafts took to come to rest, and how many there were."""
    rest = [e["data"] for e in entries if e["source"] == "rest"]
    return ksptest.table(["seconds", "vessels"], [[r["seconds"], len(r["vessels"])] for r in rest])


def save_table(entries):
    """The landed vessels of the save as the game wrote it on the disk: name, situation, number of parts, and the
    part of a craft of one part."""
    rows = []
    for saved in [e["data"] for e in entries if e["source"] == "file"]:
        for vessel in saved["vessels"]:
            if vessel.get("sit") == "LANDED":
                rows.append([vessel["name"], vessel["sit"], len(vessel["parts"]),
                             vessel["parts"][0] if len(vessel["parts"]) == 1 else ""])
    return ksptest.table(["vessel", "situation", "parts", "part"], rows)


# --- Validating --------------------------------------------------------------------------------------------------

LONE_PARTS = sorted(["wheelMed", "wheelMed", "ksp.r.largeBatteryPack", "ksp.r.largeBatteryPack", "solarPanels1",
                     "strutCube"])


def check_save(checks, tables, crane_parts=46):
    """The claims on the save as written on the disk: the six parts, each a craft alone, landed; the crane landed."""
    saved = tables.get("The save on the disk", [[]])[0]
    alone = [r for r in saved if r["parts"] == "1" and not r["part"].startswith("kerbalEVA")]
    checks.check("the save holds the six parts, each a craft alone, landed",
                 sorted(r["part"] for r in alone if r["situation"] == "LANDED") == LONE_PARTS,
                 detail=", ".join(r["part"] for r in alone))
    crane = [r for r in saved if r["parts"] not in ("1", "")]
    checks.check("the crane is landed, its five parts taken off",
                 len(crane) == 1 and crane[0]["situation"] == "LANDED" and crane[0]["parts"] == str(crane_parts),
                 detail=", ".join("%s %s parts" % (r["vessel"], r["parts"]) for r in crane))


# --- The loads of a save: played and extracted on two pages (loading, runway) ---------------------------------------

def play_loads(options, save, still):
    """Loads save again and again (--loads), and for each load waits until every part alone lies still (slower than
    still, m/s), then records each part lying alone. One section per load."""
    ksptest.begin(options)
    ksptest.open_game(options.folder)
    for load in range(1, options.loads + 1):
        ksptest.section("load %d" % load)
        ksptest.call("load_save", folder=options.folder, save=save)
        ksptest.call("set_target")
        ksptest.call("landedvessel_clear")
        ksptest.call("landedvessel_show_window", visible=False)
        # The parts alone, not the crane or the rover: on stock the crane keeps swaying at a few mm/s long after they
        # lie still.
        ksptest.wait_for_rest(speed=still, least=15, most=150, ids=lone_parts())
        record_parts()
    ksptest.finish(options)


# What this mod writes in KSP.log: each fix once when installed, at the Info level; Lone Part Mass for each part
# given back its own mass, at the Debug level only.
LOADS_LOG_LINES = [("Terrain installed", r"\[NMW/Terrain\] Terrain fix installed"),
                   ("LonePartMass installed", r"\[NMW/LonePartMass\] Lone part mass fix installed"),
                   ("given back its own mass", r"\[NMW/LonePartMass\] .*given back its own mass")]


def extract_loads(raw, log):
    """Prints the Markdown of the loads of a save, from the raw log of play_loads and the KSP.log of its session.
    First the tables the page shows: Highest and Moved, one row per load, one column per part. Then a section the
    page does not show, for the non-regression tests only: which of this mod's fixes KSP.log says were installed,
    and for each load the time the parts took to come to rest and whether each wheel touched the ground."""
    loads = [(title, parts(entries), entries) for title, entries in ksptest.parse_log(raw)
             if title and title.startswith("load ")]
    # The columns: the parts found at any load, in the order of ORDER.
    labels = [label for label in ORDER if any(p["label"] == label for _, found, _ in loads for p in found)]

    def by_load(value):
        rows = []
        for title, found, _ in loads:
            cells = {p["label"]: value(p) for p in found}
            rows.append([title.split()[1]] + [cells.get(label, "none") for label in labels])
        return ksptest.table(["load"] + labels, rows)

    print("## Highest (mm)")
    print()
    print(by_load(lambda p: ksptest.signed_mm(p["highest"])))
    print()
    print("## Moved (mm)")
    print()
    print(by_load(lambda p: ksptest.signed_mm(p["moved"])))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))]
                                           for name, pattern in LOADS_LOG_LINES]))
    print()
    print("### Rest")
    print()
    rows = []
    for title, found, entries in loads:
        rest = [e["data"] for e in entries if e["source"] == "rest"]
        wheels = {p["label"]: ("on its tyre" if p["wheel"]["grounded"] else "off its tyre") for p in found
                  if p["wheel"]}
        rows.append([title.split()[1], rest[0]["seconds"] if rest else "none",
                     wheels.get("wheel 1", "none"), wheels.get("wheel 2", "none")])
    print(ksptest.table(["load", "seconds", "wheel 1", "wheel 2"], rows))
