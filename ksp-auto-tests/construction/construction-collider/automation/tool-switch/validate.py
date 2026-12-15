"""Validates the results of "Checking a foot switched between tools", from the Markdown of extract.py alone.

    python extract.py ../../checking/tool-switch/tool-switch-fix.txt ../../checking/tool-switch/tool-switch-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: a foot switched between the Move and Rotate tools is released with its collider a
            trigger, and when Bill steps into the stand, it leans over that foot; the foot selected with the Rotate
            tool alone holds
    fix     with this mod as installed: the foot is released with no trigger, and the stand stands when Bill steps
            into it

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructioncollider  # noqa: E402
from constructioncollider import ksptest  # noqa: E402

# Before the gesture, the stand stands on its three feet: its pod within 0.03° of the vertical while probing,
# 2026-12-15. A foot that collides keeps it so when Bill steps into the stand: it moves back a few centimetres, its
# pod at 0° once at rest (stock, the foot untouched, while probing).
UPRIGHT_MAX_DEG = 2
# On stock, the stand leans over the foot alone switched between tools when Bill steps into it: 9.23° while probing,
# 2026-12-15, the same as when time warp sets it down under its weight (9.22° and 9.23°).
STOCK_FALLEN_MIN_DEG = 5


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructioncollider.INSTALLS))
    options = parser.parse_args()
    cc = constructioncollider
    tables = cc.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cc.WITH_THIS_MOD

    log = cc.check_common(checks, tables, options.install)
    steps = tables.get("Bill's step", [[]])[0]
    released = [cc.first(r["walked at release"]) for r in steps]
    checks.check("Bill steps %g m at the stand after each gesture" % cc.STEP_M,
                 len(steps) == len(cc.GESTURES) and all(r is not None and r >= cc.STEP_M for r in released),
                 detail=", ".join("%s %s, %s" % (r["gesture"], r["walked at release"], r["walked"]) for r in steps)
                 or "none")
    rows = cc.stand(tables)
    columns = ["the pod leaning, before", "triggers, released", "triggers, after Bill's step",
               "the pod leaning, after Bill's step"]
    unread = ["%s %s" % (name, column) for name, _ in cc.GESTURES for column in columns
              if cc.first(rows.get(name, {}).get(column)) is None]
    checks.check("the stand read at every reading", not unread, detail="not read: %s" % (", ".join(unread) or "none"))
    if unread:
        checks.exit()

    for name, _ in cc.GESTURES:
        row = rows[name]
        before = cc.first(row["the pod leaning, before"])
        released, after = cc.first(row["triggers, released"]), cc.first(row["triggers, after Bill's step"])
        leaning = cc.first(row["the pod leaning, after Bill's step"])
        detail = "before %s; released %s triggers, after Bill's step %s, leaning %s" % (
            row["the pod leaning, before"], row["triggers, released"], row["triggers, after Bill's step"],
            row["the pod leaning, after Bill's step"])
        checks.check("%s: before the gesture, the stand stands on its feet, the pod within %g° of the vertical"
                     % (name, UPRIGHT_MAX_DEG), before <= UPRIGHT_MAX_DEG, detail=detail)
        if name not in cc.SWITCHED:
            checks.check("%s (control): released, none of the foot's colliders is a trigger, and the stand stands "
                         "when Bill steps into it, within %g°" % (name, UPRIGHT_MAX_DEG),
                         released == 0 and after == 0 and leaning <= UPRIGHT_MAX_DEG, detail=detail)
        elif not fixed:
            checks.check("%s: released, the foot's colliders are still triggers, after Bill's step too" % name,
                         released > 0 and after > 0, detail=detail)
            checks.check("%s: when Bill steps into the stand, it leans over the foot: more than %g°"
                         % (name, STOCK_FALLEN_MIN_DEG), leaning > STOCK_FALLEN_MIN_DEG, detail=detail)
        else:
            checks.check("%s: released, none of the foot's colliders is a trigger, after Bill's step neither" % name,
                         released == 0 and after == 0, fix=True, detail=detail)
            checks.check("%s: when Bill steps into the stand, it stands on its feet, within %g°"
                         % (name, UPRIGHT_MAX_DEG), leaning <= UPRIGHT_MAX_DEG, fix=True, detail=detail)
    if fixed:
        put_back = ksptest.number(log.get("colliders put back"))
        checks.check("KSP.log: this mod put the colliders back once per switch between tools, %d times"
                     % len(cc.SWITCHED), put_back == len(cc.SWITCHED), fix=True,
                     detail=log.get("colliders put back", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
