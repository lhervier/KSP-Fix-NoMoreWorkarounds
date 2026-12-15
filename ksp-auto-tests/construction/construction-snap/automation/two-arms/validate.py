"""Validates the results of "Checking the snapping: two arms sagging each its own way", from the Markdown of extract.py
alone.

    python extract.py ../../checking/two-arms/two-arms-fix.txt ../../checking/two-arms/two-arms-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the first Move click sends each TD-12 off the axis of its tank, and the Rotate click turns
            each on its tank
    fix     with this mod as installed: the first Move click puts each TD-12 on the grid of the design, along the axis
            of its tank, whichever way its arm sags, and the second click leaves it there; the Rotate click leaves each
            as it is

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

# At the start, each TD-12 sits on the top node of its tank: its origin 1.0317 m from the tank's along its arm, on its
# axis to a tenth of a millimetre, at 0°.
ALONG_START_M = 1.0317
SEATED_WITHIN_M = 0.001
SEATED_ASIDE_MAX_MM = 1
SEATED_ANGLE_MAX_DEG = 0.1
# On stock, the first click rounds each TD-12 against the axes of Unity's world, which neither arm follows: it ends
# off the axis of its tank, by how much depending on how those axes lie against the ground at the moment of the click
# (up to 0.1 m on each axis): the threshold is low.
STOCK_ASIDE_MIN_MM = 10
STOCK_TURNED_MIN_DEG = 1
# With this mod, the first click rounds the offset of each TD-12 from its tank in the design frame, 0.2 m steps:
# 1.0317 m becomes 1.0000 m, along the axis of its tank, nothing aside, whichever way its arm sags; the second click
# moves it no more.
FIX_ALONG_M = 1.0
FIX_ASIDE_MAX_MM = 1
FIX_SECOND_CLICK_MAX_MM = 0.1
# The design rotation of each TD-12 (-90° or +90° about z, along its arm) is on the grid of 15°: the Rotate click leaves
# it as it is, whichever way its arm sags.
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

    log = cs.check_two_arms_common(checks, tables, options.install)
    found = cs.two_arms_readings(tables)
    labels = [label for label, _, _, _ in cs.ARMS]
    keys = [(name, label) for _, name in cs.TWO_ARMS_READINGS for label in labels]
    unread = ["%s %s" % k for k in keys if k not in found or None in found[k]]
    checks.check("every TD-12 read at every reading", not unread, detail="not read: %s" % (", ".join(unread) or "none"))
    done = cs.two_arms_clicks(tables)
    if unread or len(done) != 3 * len(labels):
        checks.exit()
    start = cs.TWO_ARMS_READINGS[0][1]
    for label in labels:
        along, aside, angle = found[(start, label)]
        checks.check("at the start, the %s TD-12 sits on its node: %g m along its arm, within %g mm of the axis and %g°"
                     % (label, ALONG_START_M, SEATED_ASIDE_MAX_MM, SEATED_ANGLE_MAX_DEG),
                     abs(along - ALONG_START_M) <= SEATED_WITHIN_M and aside <= SEATED_ASIDE_MAX_MM
                     and angle <= SEATED_ANGLE_MAX_DEG, detail="%.4f m, %.2f mm aside, %.2f°" % (along, aside, angle))
    along_again = [found[("loaded again", label)] for label in labels]
    checks.check("loaded again, both TD-12s sit on their nodes", all(
        abs(a - ALONG_START_M) <= SEATED_WITHIN_M and b <= SEATED_ASIDE_MAX_MM and c <= SEATED_ANGLE_MAX_DEG
        for a, b, c in along_again), detail=str(along_again))
    for label in labels:
        after = "after the Move clicks on the %s TD-12" % label
        along, aside, _ = found[(after, label)]
        second = done[("Move", label, "2")][0]
        turned = done[("Rotate", label, "1")][1]
        angle = found[("after the Rotate click on the %s TD-12" % label, label)][2]
        if not fixed:
            checks.check("the first Move click sends the %s TD-12 off the axis of its tank: more than %g mm aside"
                         % (label, STOCK_ASIDE_MIN_MM), aside > STOCK_ASIDE_MIN_MM, detail="%.2f mm" % aside)
            checks.check("the Rotate click turns the %s TD-12 on its tank: more than %g°" % (label, STOCK_TURNED_MIN_DEG),
                         turned > STOCK_TURNED_MIN_DEG and angle > STOCK_TURNED_MIN_DEG,
                         detail="turned %.2f°, %.2f° between the nodes" % (turned, angle))
        else:
            checks.check("the first Move click puts the %s TD-12 on the grid of the design: %g m along its arm, within %g mm "
                         "of the axis" % (label, FIX_ALONG_M, FIX_ASIDE_MAX_MM),
                         abs(along - FIX_ALONG_M) <= SEATED_WITHIN_M and aside <= FIX_ASIDE_MAX_MM, fix=True,
                         detail="%.4f m, %.2f mm aside" % (along, aside))
            checks.check("the second click leaves the %s TD-12 there: within %g mm" % (label, FIX_SECOND_CLICK_MAX_MM),
                         second <= FIX_SECOND_CLICK_MAX_MM, fix=True, detail="%.2f mm" % second)
            checks.check("the Rotate click leaves the %s TD-12 as it is: within %g°" % (label, FIX_TURNED_MAX_DEG),
                         turned <= FIX_TURNED_MAX_DEG and angle <= SEATED_ANGLE_MAX_DEG, fix=True,
                         detail="turned %.2f°, %.2f° between the nodes" % (turned, angle))
    if fixed:
        snapped = ksptest.number(log.get("part snapped in the design frame"))
        checks.check("KSP.log: this mod snapped a part at each of the six clicks", snapped == 6, fix=True,
                     detail=log.get("part snapped in the design frame", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
