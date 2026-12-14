"""Validates the results of "Checking the ground: turning a part into it", from the Markdown of extract.py alone.

    python extract.py ../../checking/rotate/rotate-fix.txt ../../checking/rotate/rotate-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: nothing stops the segment, it turns the 45 degrees asked, a corner into the ground
            (with this mod, the ground stops it on the way)
    fix     with this mod as installed: the segment stops turning where it touches the ground, and the base keeps its
            shape, released and loaded again

On both, the first drag, 0.35 m down with the Move gizmo, is granted whole: the segment is still above the ground.

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionground  # noqa: E402
from constructionground import ksptest  # noqa: E402

DOWN_M = 0.35
ANGLE_DEG = 45
# The gizmo moves the part by what it is dragged, to a tenth of a millimetre (2026-12-14).
GRANTED_WITHIN_M = 0.001
# It turns it by what it is dragged, to a few thousandths of a degree (45.00003 and 45.0013, 2026-12-14).
GRANTED_WITHIN_DEG = 0.1
# With this mod, the segment stopped turning at 15.75 degrees of the 45 (2026-12-14): a corner touches the ground
# there. A rotation stopped right away, or not at all, is out of this range.
STOPPED_DEG = (5, 40)
# On stock, the corner in the ground does not bend the base: its parts turned by 0.23 degree at most, loaded again
# (2026-12-14); the page claims no bending there. With this mod, none turned by more than 0.01 degree.
BENT_MIN_DEG = None
STILL_MAX_DEG = 0.5
# The anchor of the base loaded again: on stock, where the save put it (0.000 mm, 2026-12-14), no claim; with this mod,
# 0.000 mm.
ANCHOR_LIFTED_MIN_MM = None
ANCHOR_STILL_MAX_MM = 1


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionground.INSTALLS))
    options = parser.parse_args()
    tables = constructionground.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in constructionground.WITH_THIS_MOD
    log = constructionground.check_common(checks, tables, options.install)

    rows = constructionground.gizmos(tables)
    ok = [r[0] for r in rows] == ["Move", "Rotate"]
    move, rotate = (rows[0], rows[1]) if ok else ((None,) * 3, (None,) * 3)
    checks.check("a drag of the Move gizmo, %g m down, then one of the Rotate gizmo, %g°" % (DOWN_M, ANGLE_DEG),
                 ok and abs(move[1] + DOWN_M) < 1e-6 and abs(rotate[1] - ANGLE_DEG) < 1e-6, detail="%s" % rows)
    checks.check("the segment goes the %g m down asked, still above the ground" % DOWN_M,
                 move[2] is not None and abs(move[2] + DOWN_M) <= GRANTED_WITHIN_M, detail="%s m" % move[2])
    turned = rotate[2]
    if not fixed:
        checks.check("nothing stops the segment: it turns the %g° asked" % ANGLE_DEG,
                     turned is not None and abs(turned - ANGLE_DEG) <= GRANTED_WITHIN_DEG, detail="%s°" % turned)
    else:
        checks.check("the segment stops turning where it touches the ground: %g to %g° of the %g° asked"
                     % (STOPPED_DEG[0], STOPPED_DEG[1], ANGLE_DEG),
                     turned is not None and STOPPED_DEG[0] <= turned <= STOPPED_DEG[1], fix=True,
                     detail="%s°" % turned)
        checks.check("KSP.log: this mod stopped the rotation at the ground",
                     log.get("rotation stopped at the ground") not in (None, "0"), fix=True,
                     detail=log.get("rotation stopped at the ground", "not read"))
    constructionground.check_shape(checks, tables, options.install, BENT_MIN_DEG, STILL_MAX_DEG)
    constructionground.check_anchor(checks, tables, options.install, ANCHOR_LIFTED_MIN_MM, ANCHOR_STILL_MAX_MM)
    checks.exit()


if __name__ == "__main__":
    main()
