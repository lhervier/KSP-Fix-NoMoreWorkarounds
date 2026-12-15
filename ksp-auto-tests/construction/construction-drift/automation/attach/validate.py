"""Validates the results of "Checking the drift: a part attached again at the end of a sagging arm", from the Markdown
of extract.py alone.

    python extract.py ../../checking/attach/attach-fix.txt ../../checking/attach/attach-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    both    attached, the TD-12 sits on its node: it does not fall before its joint is made
    stock   without this mod: loaded again, the TD-12 attached again comes back off its node by the sag of the arm;
            attached again a second time, it starts again from the node: off by the sag again, not twice
    fix     with this mod as installed: the TD-12 stays on its node, attached and loaded again, attach after attach

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiondrift  # noqa: E402
from constructiondrift import ksptest  # noqa: E402

# The arm sags under its tank: the tank leans 1.6 degrees from the horizontal, at every reading, on stock and with
# this mod alike. Below 1 degree, the arm would not be the one of the page.
SAG_MIN_DEG = 1.0
# At the start, the TD-12 sits on the node of its tank to a tenth of a millimetre, its joint holding it there.
START_GAP_MAX_MM = 1
# Attached, the TD-12 sits on its node, on stock as with this mod: Part.Start makes its rigidbody a frame before its
# joint, as for a released part, but kinematic, the new part being still packed until its joint is made. It does not
# fall (0.35 mm), where a released part may (3.9 mm, the page edit).
ATTACHED_GAP_MAX_MM = 1
# On stock, loaded again, the TD-12 comes back off its node by the sag of the arm when it was attached: 147 mm at the
# end of this arm.
DRIFT_MIN_MM = 100
# Attached again a second time, the TD-12 is snapped on the node of the tank first: the second attach saves the sag
# of the arm once more, not on top of the first (147 mm both times).
SAME_SAG_MM = 30
# With this mod, the TD-12 stays on its node, attached and loaded again, attach after attach.
STILL_MAX_MM = 1
STILL_MAX_DEG = 0.1


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructiondrift.INSTALLS))
    options = parser.parse_args()
    cd = constructiondrift
    tables = cd.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cd.WITH_THIS_MOD

    log = cd.check_common(checks, tables, options.install, cd.ATTACH)
    found = cd.readings(tables)
    names = [name for _, name in cd.READINGS[cd.ATTACH]]
    unread = [n for n in names if n not in found or None in found[n]]
    checks.check("the TD-12 and its tank read at every reading", not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))
    if unread:
        checks.exit()
    detail = "; ".join("%s %.2f mm %.2f° (sag %.2f°)" % (n, *found[n]) for n in names)
    checks.check("the arm sags: its tank leans more than %g° at every reading" % SAG_MIN_DEG,
                 all(found[n][2] > SAG_MIN_DEG for n in names), detail=detail)
    start = found[names[0]]
    checks.check("at the start, the TD-12 sits on its node: gap within %g mm" % START_GAP_MAX_MM,
                 start[0] <= START_GAP_MAX_MM, detail="%.2f mm" % start[0])

    attached = [found[n] for n in names[1::2]]
    reloaded = [found[n] for n in names[2::2]]
    checks.check("attached, the TD-12 sits on its node, attach after attach: gap within %g mm" % ATTACHED_GAP_MAX_MM,
                 all(a[0] <= ATTACHED_GAP_MAX_MM for a in attached),
                 detail=", ".join("%.2f mm" % a[0] for a in attached))
    if not fixed:
        checks.check("loaded again, the TD-12 attached again comes back off its node: gap over %g mm" % DRIFT_MIN_MM,
                     reloaded[0][0] > DRIFT_MIN_MM, detail="%.2f mm" % reloaded[0][0])
        checks.check("attached again a second time, loaded again, it is off by the sag again, not twice: "
                     "gap over %g mm, within %g mm of the first" % (DRIFT_MIN_MM, SAME_SAG_MM),
                     reloaded[1][0] > DRIFT_MIN_MM and abs(reloaded[1][0] - reloaded[0][0]) <= SAME_SAG_MM,
                     detail="%.2f mm, then %.2f mm" % (reloaded[0][0], reloaded[1][0]))
    else:
        worst_gap = max(r[0] for r in attached + reloaded)
        worst_angle = max(r[1] for r in attached + reloaded)
        checks.check("attached and loaded again, attach after attach, the TD-12 stays on its node: gap within %g mm, "
                     "angle within %g°" % (STILL_MAX_MM, STILL_MAX_DEG),
                     worst_gap <= STILL_MAX_MM and worst_angle <= STILL_MAX_DEG, fix=True, detail=detail)
        poses = ksptest.number(log.get("saved pose taken at an attach"))
        checks.check("KSP.log: this mod took the saved pose from the parent at each attach (%d)" % cd.EDITS,
                     poses == cd.EDITS, fix=True, detail=log.get("saved pose taken at an attach", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
