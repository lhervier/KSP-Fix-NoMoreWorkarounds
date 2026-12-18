"""Validates the results of "Checking the anchor: below 50 frames per second", from the Markdown of extract.py alone.

    python extract.py below-50-frames-per-second-fix.txt below-50-frames-per-second-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the base, free for a physics step or two before the rivet catches it, goes down at
            most loads: it sinks into the ground over the ten loads
    fix     with this mod as installed: frozen as it is unpacked, the base does not move at any load

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402
from groundanchor import ksptest  # noqa: E402

# Frame Limit at 30: the rivet comes one rendered frame after the unpack, and below 50 frames per second, a physics
# step or two run in between.
FPS = (25, 35)
# On stock, the base goes down by 0.243 mm (one free physics step) or 0.973 mm (two) at most loads: 6 of 7 in a
# trial, 9 of 10 in a run, 6.4 mm in all (2026-12-18). Once it went up by 0.143 mm: the airfield under it is a
# static, which stock puts back tens of millimetres apart from one load to the next.
DOWN_STEP_MM = 0.2
DOWN_SHARE = 0.5
SUNK_MIN_MM = 0.5
# With this mod, 0.000 mm at each load (2026-12-18).
STILL_MAX_MM = 0.01
# Two anchors frozen as they are unpacked at each load: the base's and the one alone beside it.
ANCHORS = 2


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(groundanchor.INSTALLS))
    options = parser.parse_args()
    tables = groundanchor.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in groundanchor.WITH_THIS_MOD
    loads = groundanchor.BELOW_50_LOADS
    groundanchor.check_common(checks, tables, options.install, loads, frozen_min=ANCHORS * loads, deployed=0)

    fps = [ksptest.number(r["frames per second"]) for r in tables.get("Frame rate", [[]])[0]]
    checks.check("KSP runs at %g to %g frames per second" % FPS,
                 len(fps) == 1 and fps[0] is not None and FPS[0] <= fps[0] <= FPS[1], detail=str(fps))
    rows = tables.get("The base, load after load", [[]])[0]
    moved = groundanchor.column(rows, "*Moved*")
    detail = ", ".join("%s mm" % m for m in moved)
    checks.check("the base read at each of the %d loads" % loads,
                 len(moved) == loads and all(m is not None for m in moved), detail=detail)
    read = [m for m in moved if m is not None]
    if not fixed:
        down = sum(1 for m in read if m < -DOWN_STEP_MM)
        checks.check("the base goes down by a physics step or more (over %g mm) at more than half the loads"
                     % DOWN_STEP_MM, down > DOWN_SHARE * loads, detail="%d of %d: %s" % (down, loads, detail))
        checks.check("the base sinks over the loads: more than %g mm in all" % SUNK_MIN_MM,
                     bool(read) and sum(read) < -SUNK_MIN_MM, detail="%.3f mm in all" % sum(read))
    else:
        checks.check("the base does not move at any load: Moved within %g mm" % STILL_MAX_MM,
                     bool(read) and max(abs(m) for m in read) <= STILL_MAX_MM, fix=True, detail=detail)
    checks.exit()


if __name__ == "__main__":
    main()
