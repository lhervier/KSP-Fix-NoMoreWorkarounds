"""Validates the results of "Checking the drift: a part edited at the end of a sagging arm", from the Markdown of
extract.py alone.

    python extract.py ../../checking/edit/edit-fix.txt ../../checking/edit/edit-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: loaded again, the TD-12 comes back off its node by the sag of the arm, and by twice as
            much after a second edit
    fix     with this mod as installed: the TD-12 stays on its node, released and loaded again, edit after edit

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
# On stock, a released TD-12 is joined a frame after it is made physical, and falls in between when a physics step
# runs in that frame: 3.9 mm below its node on Kerbin. Above 50 frames per second, many frames run none, and the
# part then does not fall (0.08 mm at the first release of a run, 3.98 mm at the second): no claim on stock.
# On stock, loaded again, the TD-12 comes back off its node by the sag of the arm when it was edited: 150 mm at the
# end of this arm. A second edit adds as much again.
DRIFT_MIN_MM = 100
# With this mod, the TD-12 stays on its node, released and loaded again, edit after edit.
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

    log = cd.check_common(checks, tables, options.install)
    found = cd.readings(tables)
    names = [name for _, name in cd.READINGS[cd.EDIT]]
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

    released = [found[n] for n in names[1::2]]
    reloaded = [found[n] for n in names[2::2]]
    if not fixed:
        checks.check("loaded again, the TD-12 comes back off its node: gap over %g mm" % DRIFT_MIN_MM,
                     reloaded[0][0] > DRIFT_MIN_MM, detail="%.2f mm" % reloaded[0][0])
        checks.check("after a second edit, loaded again, it is off by %g mm more" % DRIFT_MIN_MM,
                     reloaded[1][0] > reloaded[0][0] + DRIFT_MIN_MM,
                     detail="%.2f mm, then %.2f mm" % (reloaded[0][0], reloaded[1][0]))
    else:
        worst_gap = max(r[0] for r in released + reloaded)
        worst_angle = max(r[1] for r in released + reloaded)
        checks.check("released and loaded again, edit after edit, the TD-12 stays on its node: gap within %g mm, "
                     "angle within %g°" % (STILL_MAX_MM, STILL_MAX_DEG),
                     worst_gap <= STILL_MAX_MM and worst_angle <= STILL_MAX_DEG, fix=True, detail=detail)
        poses = ksptest.number(log.get("saved pose taken from the parent"))
        checks.check("KSP.log: this mod took the saved pose from the parent at each end of a drag (%d)" % (2 * cd.EDITS),
                     poses == 2 * cd.EDITS, fix=True, detail=log.get("saved pose taken from the parent", "not read"))
        held = ksptest.number(log.get("part held until its joint"))
        checks.check("KSP.log: this mod held the part still at each release (%d)" % cd.EDITS,
                     held == cd.EDITS, fix=True, detail=log.get("part held until its joint", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
