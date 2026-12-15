"""Validates the results of "Checking the snapping: a click on a handle in Absolute mode", from the Markdown of
extract.py alone.

    python extract.py ../../checking/click/click-fix.txt ../../checking/click/click-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: a click without a drag sends the TD-12 off the axis of its tank with the Move tool, and
            turns it on its tank with the Rotate tool
    fix     with this mod as installed: the Move click puts it on the grid of the design, along the axis of the tank,
            and a second click leaves it there; the Rotate click leaves it as it is

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionsnap  # noqa: E402
from constructionsnap import ksptest  # noqa: E402

# At the start, and loaded again, the TD-12 sits on the top node of its tank: its origin 1.0317 m from the tank's along
# the arm, on its axis to a tenth of a millimetre, at 0°.
ALONG_START_M = 1.0317
SEATED_WITHIN_M = 0.001
SEATED_ASIDE_MAX_MM = 1
SEATED_ANGLE_MAX_DEG = 0.1
# On stock, the first click rounds the part against the axes of Unity's world, which the arm does not follow: the
# TD-12 ends off the axis of its tank, and the Rotate click turns it. How far depends on how those axes lie against the
# ground at the moment of the click, which changes from one session to the next: 71 mm aside and 3.19° in the run
# published, 12.09° turned in an earlier session. Up to half a step on each axis (0.1 m, 7.5°): the thresholds are low.
STOCK_ASIDE_MIN_MM = 10
STOCK_TURNED_MIN_DEG = 1
# With this mod, the first Move click rounds the offset of the TD-12 from its tank in the design frame, 0.2 m steps:
# 1.0317 m becomes 1.0000 m, along the axis of the tank, nothing aside; the second click moves it no more. The design
# rotation of the TD-12 (-90° about z) is on the grid of 15°: the Rotate click leaves it as it is.
FIX_ALONG_M = 1.0
FIX_ASIDE_MAX_MM = 1
FIX_SECOND_CLICK_MAX_MM = 0.1
FIX_TURNED_MAX_DEG = 0.1


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionsnap.INSTALLS))
    options = parser.parse_args()
    cs = constructionsnap
    tables = cs.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cs.WITH_THIS_MOD

    log = cs.check_common(checks, tables, options.install)
    found = cs.readings(tables)
    names = [name for _, name in cs.READINGS]
    unread = [n for n in names if n not in found or None in found[n]]
    checks.check("the TD-12 read at every reading", not unread, detail="not read: %s" % (", ".join(unread) or "none"))
    done = cs.clicks(tables)
    if unread or len(done) != 3:
        checks.exit()
    detail = "; ".join("%s %.4f m, %.2f mm aside, %.2f°" % (n, *found[n]) for n in names)
    for name in ("at the start", "loaded again"):
        along, aside, angle = found[name]
        checks.check("%s, the TD-12 sits on its node: %g m along the arm, within %g mm of the axis and %g°"
                     % (name, ALONG_START_M, SEATED_ASIDE_MAX_MM, SEATED_ANGLE_MAX_DEG),
                     abs(along - ALONG_START_M) <= SEATED_WITHIN_M and aside <= SEATED_ASIDE_MAX_MM
                     and angle <= SEATED_ANGLE_MAX_DEG, detail=detail)

    moved_along, moved_aside, _ = found["after the Move click"]
    second = done[1][1]
    turned = done[2][2]
    turned_angle = found["after the Rotate click"][2]
    if not fixed:
        checks.check("the Move click sends the TD-12 off the axis of its tank: more than %g mm aside"
                     % STOCK_ASIDE_MIN_MM, moved_aside > STOCK_ASIDE_MIN_MM, detail="%.2f mm" % moved_aside)
        checks.check("the Rotate click turns the TD-12 on its tank: more than %g°" % STOCK_TURNED_MIN_DEG,
                     turned > STOCK_TURNED_MIN_DEG and turned_angle > STOCK_TURNED_MIN_DEG,
                     detail="turned %.2f°, %.2f° between the nodes" % (turned, turned_angle))
    else:
        checks.check("the Move click puts the TD-12 on the grid of the design: %g m along the arm, within %g mm of the "
                     "axis" % (FIX_ALONG_M, FIX_ASIDE_MAX_MM),
                     abs(moved_along - FIX_ALONG_M) <= SEATED_WITHIN_M and moved_aside <= FIX_ASIDE_MAX_MM, fix=True,
                     detail="%.4f m, %.2f mm aside" % (moved_along, moved_aside))
        checks.check("a second Move click leaves it there: within %g mm" % FIX_SECOND_CLICK_MAX_MM,
                     second <= FIX_SECOND_CLICK_MAX_MM, fix=True, detail="%.2f mm" % second)
        checks.check("the Rotate click leaves the TD-12 as it is: within %g°" % FIX_TURNED_MAX_DEG,
                     turned <= FIX_TURNED_MAX_DEG and turned_angle <= SEATED_ANGLE_MAX_DEG, fix=True,
                     detail="turned %.2f°, %.2f° between the nodes" % (turned, turned_angle))
        snapped = ksptest.number(log.get("part snapped in the design frame"))
        checks.check("KSP.log: this mod snapped the part at each of the three clicks", snapped == 3, fix=True,
                     detail=log.get("part snapped in the design frame", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
