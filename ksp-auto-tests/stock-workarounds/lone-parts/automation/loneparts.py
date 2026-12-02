"""What the scripts of "Checking parts lying alone" share, on top of ksptest.py: the parts lying alone, recorded when
they play, and their tables when they are extracted.

The parts, each a craft of a single part, as KSP Diag - Landed Vessel reads them: around the crane on the Mun, two
TR-2L rover wheels, two Z-400 batteries, SP-W 3x2 solar panels and a cubic octagonal strut; on the runway, two TR-2L
wheels, two Z-400 batteries and two OX-STAT photovoltaic panels.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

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
