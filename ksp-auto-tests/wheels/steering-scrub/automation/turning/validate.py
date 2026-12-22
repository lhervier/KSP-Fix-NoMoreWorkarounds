"""Validates the results of "A rover and a crane turning", from the Markdown of extract.py alone.

    python extract.py turning-fix.txt turning-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: at full lock, the wheels do not point at one centre, and the tyres of the crane fight
    fix     with this mod as installed: every wheel points at the centre geometry gives, and the craft follows that
            turn, its tyres no longer fighting

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import steeringscrub as scrub  # noqa: E402

# With this mod, how far a wheel may point from geometry (degrees; the maximum angles move with the speed as it is
# read), and the radius of the turn from the one it gives (share of it): 5 % at most on 2026-12-22. On stock, how far
# the farthest wheel points from it at least, at full lock.
OFF_MAX, RADIUS_MAX, OFF_STOCK = 1.0, 0.08, 5.0
# The crane after 8 s at full throttle: its speed, in m/s (0.91 on stock, 1.38 with this mod), and the sideways force of
# its tyres, in kN (14.6 and 3.2; 2026-12-22).
CRANE_SPEED, CRANE_SIDE = 1.15, 8.0


def check(checks, tables, fixed, install):
    scrub.check_common(checks, tables, install, scrub.TURNING)
    found = scrub.runs(tables, "Turning")
    for label, scene, steer, _ in scrub.RUNS[scrub.TURNING]:
        r = found.get(label)
        checks.check("%s: read" % label, r is not None)
        if r is None:
            continue
        off, wanted, radius = [scrub.first(r[k]) for k in ("farthest wheel from geometry", "radius geometry gives",
                                                           "radius")]
        end, force = scrub.metres(r["speed at the end"]), scrub.first(r["sideways force of the tyres"])
        if fixed:
            checks.check("%s: every wheel within %g degree of geometry" % (label, OFF_MAX), off <= OFF_MAX, fix=True,
                         detail="%.1f" % off)
            checks.check("%s: the radius within %d %% of geometry" % (label, RADIUS_MAX * 100),
                         radius is not None and abs(radius / wanted - 1) <= RADIUS_MAX, fix=True,
                         detail="%s for %s" % (r["radius"], r["radius geometry gives"]))
            if scene == scrub.CRANE:
                checks.check("%s: over %g m/s at the end" % (label, CRANE_SPEED), end > CRANE_SPEED, fix=True,
                             detail=r["speed at the end"])
                checks.check("%s: its tyres push sideways under %g kN" % (label, CRANE_SIDE), force < CRANE_SIDE,
                             fix=True, detail=r["sideways force of the tyres"])
        elif steer == 1:
            checks.check("%s: a wheel over %g degrees from geometry" % (label, OFF_STOCK), off > OFF_STOCK,
                         detail="%.1f" % off)
            if scene == scrub.CRANE:
                checks.check("%s: under %g m/s at the end" % (label, CRANE_SPEED), end < CRANE_SPEED,
                             detail=r["speed at the end"])
                checks.check("%s: its tyres push sideways over %g kN" % (label, CRANE_SIDE), force > CRANE_SIDE,
                             detail=r["sideways force of the tyres"])


if __name__ == "__main__":
    scrub.validate_main(__doc__.splitlines()[0], check)
