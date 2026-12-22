"""Validates the results of "Checking a contract's rover with ReStock", from the Markdown of extract.py alone.

    python extract.py contract-rover-restock-fix.txt contract-rover-restock-fix.log.gz > out.md
    python validate.py out.md --install restock-fix

--install names the install the run was played in, and so the claims checked:

    restock-stock   without this mod: the rover is set down too low and thrown into the air, at every load
    restock-fix     with this mod as installed: it is set down higher, and stays on its four wheels

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install restock-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelclearance as wc  # noqa: E402

# Without this mod: moved up 0.44 m, thrown at 2.3 to 2.8 m/s, metres high. With it: 0.62 m, 0.07 m/s at most.
THROWN_SPEED, THROWN_RISE = 1, 1
STILL_SPEED, STILL_RISE, STILL_LEAN = 0.3, 0.1, 10
LOW, HIGH = 0.5, 0.6


def validate(checks, tables, fixed):
    rows = tables[wc.AS_MADE]
    checks.check("%d loads" % wc.TRIALS, len(rows) == wc.TRIALS, detail="%d" % len(rows))
    wc.every(checks, "KSP set the rover down on the ground", rows, "`KSP.log`: moved up", lambda v: v > 0)
    if not fixed:
        wc.every(checks, "set down too low: moved up less than %g m" % LOW, rows, "`KSP.log`: moved up",
                 lambda v: v < LOW)
        wc.every(checks, "thrown: over %g m/s" % THROWN_SPEED, rows, "top speed", lambda v: v > THROWN_SPEED)
        wc.every(checks, "thrown into the air: over %g m" % THROWN_RISE, rows, "rises by", lambda v: v > THROWN_RISE)
        return
    wc.every(checks, "moved up more than %g m" % HIGH, rows, "`KSP.log`: moved up", lambda v: v > HIGH, fix=True)
    wc.every(checks, "KSP.log: this mod set it down 0.15 to 0.2 m higher", rows, "raised by this mod",
             lambda v: 0.15 <= v <= 0.2, fix=True)
    wc.every(checks, "never over %g m/s" % STILL_SPEED, rows, "top speed", lambda v: v < STILL_SPEED, fix=True)
    wc.every(checks, "never rises by %g m" % STILL_RISE, rows, "rises by", lambda v: v < STILL_RISE, fix=True)
    wc.every(checks, "never leans over %g°" % STILL_LEAN, rows, "leans at most", lambda v: v < STILL_LEAN, fix=True)
    wc.every(checks, "on its four wheels at the end", rows, "wheels on the ground at the end", lambda v: v == 4,
             fix=True)
    wc.every(checks, "its %d parts still there" % wc.PARTS, rows, "parts", lambda v: v == wc.PARTS, fix=True)


if __name__ == "__main__":
    wc.validate_main(__doc__.splitlines()[0], wc.ROVER, validate)
