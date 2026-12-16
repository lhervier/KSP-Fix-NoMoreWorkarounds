"""Validates the results of "Checking a selected part through a time warp", from the Markdown of extract.py alone.

    python extract.py ../../checking/time-warp/time-warp-fix.txt ../../checking/time-warp/time-warp-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the short girder selected with the Move or the Rotate tool turns into a trigger; time
            warps, and the frame drops onto it, flat; released, the girder is solid again, but the frame stays flat,
            and still after the game is saved and loaded again; nothing-selected, the control, stays raised
    fix     with this mod as installed: the frame stays raised through the warp, once released and once loaded
            again; KSP.log tells that this mod held it and let it go, once per selection

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionselectionsag  # noqa: E402
from constructionselectionsag import ksptest  # noqa: E402

# Once loaded, the XL girder rises 9.2° above flat on the short girder (its tilt 80.85° from the vertical, read
# 2026-11-04, the save made without this mod).
RAISED_MIN_DEG = 7
# Held, or nothing selected, the frame keeps its slope: 0.19° lower after the warp with this mod, 2026-11-04 (80.85°
# then 81.04° from the vertical).
HELD_MAX_DEG = 1
# On stock, the frame lies flat once dropped: its XL girder at 90.12° from the vertical after the warp, 2026-11-04.
FLAT_MAX_DEG = 2

COLUMNS = ["loaded", "triggers, selected", "selected", "after the warp", "triggers, released", "released",
           "loaded again"]
AFTER = ["after the warp", "released", "loaded again"]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionselectionsag.INSTALLS))
    options = parser.parse_args()
    cs = constructionselectionsag
    tables = cs.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cs.WITH_THIS_MOD

    log = cs.check_common(checks, tables, options.install)
    rows = cs.frame(tables)
    unread = ["%s %s" % (name, column) for name, _, _ in cs.GESTURES for column in COLUMNS
              if cs.first(rows.get(name, {}).get(column)) is None]
    checks.check("the frame read at every reading", not unread, detail="not read: %s" % (", ".join(unread) or "none"))
    if unread:
        checks.exit()

    for name, _, selects in cs.GESTURES:
        row = rows[name]
        value = {column: cs.first(row[column]) for column in COLUMNS}
        loaded = value["loaded"]

        def detail(*columns):
            """The cells a claim reads, by column."""
            return "; ".join("%s %s" % (column, row[column]) for column in columns)

        slope = detail("loaded", *AFTER)
        checks.check("%s: loaded, the frame raised on the short girder, more than %g° above flat"
                     % (name, RAISED_MIN_DEG), loaded > RAISED_MIN_DEG, detail=detail("loaded"))
        checks.check("%s: before the warp, the frame has not moved, within %g°" % (name, HELD_MAX_DEG),
                     abs(value["selected"] - loaded) <= HELD_MAX_DEG, detail=detail("loaded", "selected"))
        checks.check("%s: released, none of the short girder's colliders is a trigger" % name,
                     value["triggers, released"] == 0, detail=detail("triggers, released"))
        moved = [column for column in AFTER if abs(value[column] - loaded) > HELD_MAX_DEG]
        if not selects:
            checks.check("%s (the control): nothing selected, the frame keeps its slope through the warp, released and "
                         "loaded again, within %g°" % (name, HELD_MAX_DEG), not moved, detail=slope)
            continue
        checks.check("%s: selected, the short girder's colliders are triggers" % name,
                     value["triggers, selected"] > 0, detail=detail("triggers, selected"))
        if not fixed:
            raised = [column for column in AFTER if abs(value[column]) > FLAT_MAX_DEG]
            checks.check("%s: the frame drops onto the selected girder at the warp, and lies flat, within %g°, after "
                         "the warp, released and loaded again" % (name, FLAT_MAX_DEG), not raised, detail=slope)
        else:
            checks.check("%s: the frame keeps its slope through the warp, released and loaded again, within %g°"
                         % (name, HELD_MAX_DEG), not moved, fix=True, detail=slope)
    if fixed:
        for line in ("vessel held", "vessel let go"):
            checks.check("KSP.log: %s once per selection, %d times" % (line, len(cs.SELECTING)),
                         ksptest.number(log.get(line)) == len(cs.SELECTING), fix=True,
                         detail=log.get(line, "not read"))
        checks.check("KSP.log: no vessel goes on rails as landed (the frame keeps its ground contact)",
                     log.get("on rails as landed") == "0", detail=log.get("on rails as landed", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
