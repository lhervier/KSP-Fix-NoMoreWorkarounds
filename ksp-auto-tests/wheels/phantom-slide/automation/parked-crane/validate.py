"""Validates the results of "Checking the culprit: a crane parked on the Mun", from the Markdown of extract.py alone.

    python extract.py parked-crane-fix.txt parked-crane-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    both      the crane keeps its 112 parts, its six tyres on the ground
    stock     without this mod: once the tanker has stopped swinging, the crane slides by more than 4 cm in each 2
              minutes, the same way: it does not stop
    fix       with this mod: it moves by less than 2 mm in each 2 minutes; none of its wheels moves sideways by more
              than 0.05 mm/s, and none of its tyres uses more than a quarter of its grip
    both      the velocities the physics gives lie all the same: on each side of the crane, a wheel whose velocity,
              averaged over each 2 s, is off how it really moves by more than 0.3 mm/s, always the same way

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import phantomslide as ps  # noqa: E402
from phantomslide import ksptest  # noqa: E402
from construction import first  # noqa: E402

# The MCP trial read 0.86 to 0.82 mm/s on stock (about 100 mm in 2 minutes), and 0.2 mm in 2 minutes with this mod.
SLIDES_MIN = 40
STILL_MAX = 2
SAME_WAY = 20
# With this mod, four wheels are off by 0.6 to 1.7 mm/s, the same at every step. On stock the crane shakes by 3 to
# 5 mm/s from one step to the next, but the averages over 2 s stay within 0.2 mm/s of each other (2026-12-23).
PHANTOM_MIN = 0.3
STILL_WHEEL_MAX = 0.05
GRIP_MAX = 25
ON_GROUND_MIN = 99


def check_wheels(checks, velocities, tyres, install):
    """The phantom velocities, on both installs; with this mod, still wheels and tyres far from letting go."""
    for side in ("one side", "other side"):
        rows = [r for r in velocities if r["wheel"].startswith(side)]
        off = [[ksptest.number(v) for v in r["off by"].replace(" mm/s", "").split(" to ")] for r in rows]
        checks.check("%s: a wheel whose velocity is off its motion by more than %g mm/s, the same way in every 2 s"
                     % (side, PHANTOM_MIN), any(min(o) > PHANTOM_MIN or max(o) < -PHANTOM_MIN for o in off),
                     detail=", ".join(r["off by"] for r in rows) or "not read")
    if install not in ps.WITH_THIS_MOD:
        return
    real = [first(r["really moves sideways"]) for r in velocities]
    checks.check("no wheel moves sideways by more than %g mm/s" % STILL_WHEEL_MAX,
                 bool(real) and all(v is not None and abs(v) <= STILL_WHEEL_MAX for v in real), fix=True,
                 detail=", ".join("%s" % v for v in real) or "not read")
    used = [first(r["grip used"]) for r in tyres]
    checks.check("no tyre uses more than %d %% of its grip" % GRIP_MAX,
                 bool(used) and all(u is not None and u <= GRIP_MAX for u in used), fix=True,
                 detail=", ".join("%s %%" % u for u in used) or "not read")


def validate(checks, stages, velocities, tyres, install):
    check_wheels(checks, velocities, tyres, install)
    rows = [stages.get(stage, {}) for stage in (ps.FIRST, ps.SECOND)]
    detail = lambda column: ", ".join("%s: %s" % (r.get("stage"), r.get(column)) for r in rows)  # noqa: E731
    checks.check("the crane keeps its %d parts" % ps.PARTS,
                 all(first(r.get("parts")) == ps.PARTS for r in rows), detail=detail("parts"))
    checks.check("the six tyres on the ground in %d %% of the samples at least" % ON_GROUND_MIN,
                 all((first(r.get("all six tyres on the ground")) or 0) >= ON_GROUND_MIN for r in rows),
                 detail=detail("all six tyres on the ground"))
    moved = [first(r.get("moved")) for r in rows]
    if install in ps.WITH_THIS_MOD:
        checks.check("moves by less than %g mm in each 2 minutes" % STILL_MAX,
                     all(m is not None and m < STILL_MAX for m in moved), fix=True, detail=detail("moved"))
        return
    checks.check("slides by more than %g mm in each 2 minutes" % SLIDES_MIN,
                 all(m is not None and m > SLIDES_MIN for m in moved), detail=detail("moved"))
    ways = [first(r.get("towards")) for r in rows]
    apart = ps.turned(*ways)
    checks.check("slides the same way in both, within %d°: it does not stop" % SAME_WAY,
                 apart is not None and abs(apart) <= SAME_WAY, detail=detail("towards"))


if __name__ == "__main__":
    ps.validate_main(__doc__.splitlines()[0], ps.CRANE, validate)
