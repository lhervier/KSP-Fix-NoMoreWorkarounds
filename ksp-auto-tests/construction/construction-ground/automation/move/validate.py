"""Validates the results of "Checking the ground: moving a part into it", from the Markdown of extract.py alone.

    python extract.py ../../checking/move/move-fix.txt ../../checking/move/move-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: nothing stops the segment, it goes the 0.7 m asked, half into the ground, and the base
            loaded again is bent, its anchor lifted
    fix     with this mod as installed: the segment stops where it touches the ground, and the base keeps its shape,
            released and loaded again, its anchor where the save put it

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

ASKED_M = 0.7
# The gizmo moves the part by what it is dragged, to a tenth of a millimetre (0.70000 to 0.70002 m on stock,
# 2026-12-14).
GRANTED_WITHIN_M = 0.001
# With this mod, the bottom of the segment lies 0.42 m above the ground: it stopped after 0.422 m (2026-12-14). A move
# truncated short of the ground, or not at all, is out of this range.
STOPPED_M = (0.3, 0.6)
# On stock, the base loaded again was bent: its parts turned by 2.3 to 3.7 degrees, the anchor among them
# (2026-12-14). With this mod, none turned by more than 0.03 degree, released or loaded again.
BENT_MIN_DEG = 1.0
STILL_MAX_DEG = 0.5
# On stock, the anchor of the base loaded again came back 151.6 mm above where the save put it, riveted there
# (2026-12-14): the segment pushed out of the ground lifts the whole base. With this mod, 0.000 mm.
ANCHOR_LIFTED_MIN_MM = 50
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
    move = rows[0] if len(rows) == 1 and rows[0][0] == "Move" else (None, None, None)
    asked, done = move[1], move[2]
    checks.check("one drag of the Move gizmo, %g m down" % ASKED_M,
                 asked is not None and abs(asked + ASKED_M) < 1e-6, detail="%s" % rows)
    if not fixed:
        checks.check("nothing stops the segment: it goes the %g m asked" % ASKED_M,
                     done is not None and abs(done + ASKED_M) <= GRANTED_WITHIN_M, detail="%s m" % done)
    else:
        checks.check("the segment stops where it touches the ground: %g to %g m of the %g m asked"
                     % (STOPPED_M[0], STOPPED_M[1], ASKED_M),
                     done is not None and STOPPED_M[0] <= -done <= STOPPED_M[1], fix=True, detail="%s m" % done)
        checks.check("KSP.log: this mod stopped the move at the ground",
                     log.get("move stopped at the ground") not in (None, "0"), fix=True,
                     detail=log.get("move stopped at the ground", "not read"))
    constructionground.check_shape(checks, tables, options.install, BENT_MIN_DEG, STILL_MAX_DEG)
    constructionground.check_anchor(checks, tables, options.install, ANCHOR_LIFTED_MIN_MM, ANCHOR_STILL_MAX_MM)
    checks.exit()


if __name__ == "__main__":
    main()
