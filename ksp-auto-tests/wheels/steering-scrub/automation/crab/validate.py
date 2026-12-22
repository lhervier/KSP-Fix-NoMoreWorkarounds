"""Validates the results of "A rover moving sideways", from the Markdown of extract.py alone.

    python extract.py crab-fix.txt crab-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the wheels are not parallel, and the rover turns as it goes
    fix     with this mod as installed: every wheel at the same angle, the rover goes that way without turning

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import steeringscrub as scrub  # noqa: E402

# With this mod, the wheels within PARALLEL degrees of each other, the way within WAY degrees of theirs, the rover
# turned by TURNED degrees at most, and gone FAR metres at least; on stock, turned by TURNED_STOCK degrees at least and
# gone FAR metres at most (2026-12-22: 2 degrees and 11.7 m with this mod, 48 degrees and 4.2 m on stock).
PARALLEL, WAY, TURNED, TURNED_STOCK, FAR = 0.5, 5.0, 5.0, 20.0, 7.0


def check(checks, tables, fixed, install):
    scrub.check_common(checks, tables, install, scrub.CRAB)
    r = next(iter(scrub.runs(tables, "Sideways").values()), None)
    checks.check("read", r is not None)
    if r is None:
        return
    angles = [scrub.first(w["angle"]) for w in tables.get("The angles", [[]])[0]]
    spread = max(angles) - min(angles)
    gone = scrub.metres(r["distance in %d s" % scrub.SECONDS])
    turned = scrub.first(r["turned in %d s" % scrub.SECONDS])
    if not fixed:
        checks.check("the wheels are not parallel", spread > 10, detail="%.1f degrees apart" % spread)
        checks.check("the rover turns over %g degrees" % TURNED_STOCK, abs(turned) > TURNED_STOCK,
                     detail="%.1f" % turned)
        checks.check("the rover goes under %g m" % FAR, gone < FAR, detail="%.2f m" % gone)
        return
    checks.check("every wheel at the same angle", spread <= PARALLEL, fix=True, detail="%.1f degrees apart" % spread)
    way, wheels = scrub.first(r["way it goes, from its nose"]), -sum(angles) / len(angles)
    checks.check("the rover goes the way its wheels point, within %g degrees" % WAY, abs(way - wheels) <= WAY, fix=True,
                 detail="%.1f for %.1f" % (way, wheels))
    checks.check("the rover keeps its heading, within %g degrees" % TURNED, abs(turned) <= TURNED, fix=True,
                 detail="%.1f" % turned)
    checks.check("the rover goes over %g m" % FAR, gone > FAR, fix=True, detail="%.2f m" % gone)


if __name__ == "__main__":
    scrub.validate_main(__doc__.splitlines()[0], check)
