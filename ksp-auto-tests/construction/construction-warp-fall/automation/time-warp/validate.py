"""Validates the results of "Checking a part in hand through a time warp", from the Markdown of extract.py alone.

    python extract.py ../../checking/time-warp/time-warp-fix.txt ../../checking/time-warp/time-warp-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the ladder in hand, time warps, and back to normal time physicsless parts of both
            rovers have left their place; released, they stay where they fell; the game saved and loaded again puts
            back those still on their rover; nothing-held, the control, moves none
    fix     with this mod as installed: no physicsless part leaves its place or its rover, at any reading; KSP.log
            tells the parts this mod kept in place, and no part exploded

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionwarpfall  # noqa: E402
from constructionwarpfall import ksptest  # noqa: E402

# On stock, back to normal time, the batteries of both rovers had gone 0.79 m from their place, turned over under
# the frame (2026-12-16, by hand); 0.67 to 5.9 m on another bench (2026-10-26).
FALLEN_MIN_M = 0.3

READINGS = [label for label, _ in constructionwarpfall.READINGS]
AFTER = ["after the warp", "released", "loaded again"]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionwarpfall.INSTALLS))
    options = parser.parse_args()
    cw = constructionwarpfall
    tables = cw.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cw.WITH_THIS_MOD

    log = cw.check_common(checks, tables, options.install)
    far = cw.by_gesture(tables, "How far the physicsless parts went")
    left = cw.by_gesture(tables, "The physicsless parts moved or gone")
    unread = ["%s %s %s" % (name, rover, column) for name, _ in cw.GESTURES for rover in cw.ROVERS
              for column in READINGS
              if cw.first(far.get((name, rover), {}).get(column)) is None
              or cw.counts(left.get((name, rover), {}).get(column)) is None]
    checks.check("the physicsless parts read at every reading", not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))
    if unread:
        checks.exit()

    for name, holds in cw.GESTURES:
        for rover in cw.ROVERS:
            distance = {column: cw.first(far[(name, rover)][column]) for column in READINGS}
            moved = {column: cw.counts(left[(name, rover)][column]) for column in READINGS}

            def detail(*columns):
                """The cells a claim reads, by column."""
                return "; ".join("%s %s, %s" % (column, far[(name, rover)][column], left[(name, rover)][column])
                                 for column in columns)

            def still(columns):
                """The columns where no physicsless part left its place or its rover."""
                return [c for c in columns if moved[c] != (0, 0)]

            checks.check("%s, %s: before the warp, no physicsless part has left its place (%g m)"
                         % (name, rover, cw.IN_PLACE_M), not still(["held"]), detail=detail("held"))
            if not holds:
                checks.check("%s (the control), %s: nothing in hand, no physicsless part leaves its place or its "
                             "rover, after the warp, released and loaded again" % (name, rover),
                             not still(AFTER), detail=detail(*AFTER))
                continue
            if not fixed:
                checks.check("%s, %s: back to normal time, physicsless parts have fallen, the farthest more than %g m "
                             "from its place" % (name, rover, FALLEN_MIN_M),
                             distance["after the warp"] > FALLEN_MIN_M and moved["after the warp"][0] > 0,
                             detail=detail("after the warp"))
                checks.check("%s, %s: released, they stay where they fell, the farthest more than %g m from its "
                             "place" % (name, rover, FALLEN_MIN_M), distance["released"] > FALLEN_MIN_M,
                             detail=detail("released"))
                checks.check("%s, %s: saved and loaded again, those still on the rover are back in place"
                             % (name, rover), moved["loaded again"][0] == 0, detail=detail("loaded again"))
            else:
                checks.check("%s, %s: no physicsless part leaves its place or its rover, after the warp, released "
                             "and loaded again" % (name, rover), not still(AFTER), fix=True,
                             detail=detail(*AFTER))
    if fixed:
        least = sum(len(parts) for parts in cw.PHYSICSLESS.values()) * len(cw.HOLDING)
        checks.check("KSP.log: physicsless parts kept kinematic, %d at least (those of both rovers, at each warp "
                     "with the ladder in hand)" % least, (ksptest.number(log.get("kept kinematic")) or 0) >= least,
                     fix=True, detail=log.get("kept kinematic", "not read"))
        checks.check("KSP.log: no orphan Rigidbody removed (the ladder released with the panel open)",
                     log.get("orphan removed") == "0", detail=log.get("orphan removed", "not read"))
        checks.check("KSP.log: no part exploded", log.get("part exploded") == "0", fix=True,
                     detail=log.get("part exploded", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
