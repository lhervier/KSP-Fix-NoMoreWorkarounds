"""Validates the results of "A rover steered like a car", from the Markdown of extract.py alone.

    python extract.py car-fix.txt car-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the front wheels do not point at the centre geometry gives, and at 40 % the rover turns
            far wider
    fix     with this mod as installed: they point at it, on the axle of the rear wheels, and the rover follows that
            turn, forwards and in reverse

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import steeringscrub as scrub  # noqa: E402

# With this mod, how far a wheel may point from geometry (degrees), and the radius of the turn from the one it gives
# (share of it). On stock, how far the farthest wheel points from it at least, and the radius at 40 %, in times the one
# geometry gives: 1.9 by hand on 2026-12-22.
OFF_MAX, RADIUS_MAX, OFF_STOCK, WIDER = 1.0, 0.08, 5.0, 1.5


def check(checks, tables, fixed, install):
    scrub.check_common(checks, tables, install, scrub.CAR)
    found = scrub.runs(tables, "Turning")
    angles = tables.get("The angles", [[]])[0]
    rear = [scrub.first(r["angle"]) for r in angles if int(r["wheel"]) in scrub.REAR]
    checks.check("the rear wheels do not steer", bool(rear) and not any(rear), detail=str(rear))
    for label, _, steer, _ in scrub.RUNS[scrub.CAR]:
        r = found.get(label)
        checks.check("%s: read" % label, r is not None)
        if r is None:
            continue
        off, wanted, radius = [scrub.first(r[k]) for k in ("farthest wheel from geometry", "radius geometry gives",
                                                           "radius")]
        shown = "%s for %s" % (r["radius"], r["radius geometry gives"])
        if fixed:
            checks.check("%s: every wheel within %g degree of geometry" % (label, OFF_MAX), off <= OFF_MAX, fix=True,
                         detail="%.1f" % off)
            checks.check("%s: the radius within %d %% of geometry" % (label, RADIUS_MAX * 100),
                         radius is not None and abs(radius / wanted - 1) <= RADIUS_MAX, fix=True, detail=shown)
        else:
            checks.check("%s: a wheel over %g degrees from geometry" % (label, OFF_STOCK), off > OFF_STOCK,
                         detail="%.1f" % off)
            if steer < 1:
                checks.check("%s: the radius over %g times the one geometry gives" % (label, WIDER),
                             radius is not None and radius / wanted > WIDER, detail=shown)


if __name__ == "__main__":
    scrub.validate_main(__doc__.splitlines()[0], check)
