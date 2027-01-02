"""Validates the results of "Checking the culprit: a heavy rover on Eve", from the Markdown of extract.py alone.

    python extract.py heavy-rover-fix.txt heavy-rover-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock, parallax-stock   without this mod: the rover, let go at rest on its wheels, hops off them
    fix, parallax-fix       with this mod as installed: the rover stays on its wheels, and comes to rest

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402
from damperbounce import ksptest  # noqa: E402

# Without this mod, the heavy rover reached 2.6 to 4.5 m/s, the bulldozer 2.9 to 6.8 m/s (2026-11-23, with the Ground
# fixes and Physics Easing), the heavy rover 4.9 m/s on stock alone (2026-12-18); the game damaged their wheels in
# every trial then, not the bulldozer's on stock alone (2026-12-18), off the ground 14 % of the time, the heavy
# rover's 11 %, and 2 % in a run where it still hopped 0.53 m high at 3.0 m/s (2027-01-01): how long it stays up varies
# from run to run, and with this mod it never leaves the ground.
HOPS_MIN = 1.0
OFF_MIN = 1
# With this mod, 0.01 and 0.07 m/s at the top, up to 1.7 and 0.5 mm/s over the last 10 s (2026-11-23, a speed over
# 1 s); read at every other physics step, 38 and 92 mm/s at the top, 0.31 and 0.17 mm/s over the last 10 s
# (2026-12-19).
STILL_TOP_MAX = 0.25
REST_MAX = 0.01
# Each of the six wheels has its damper bounded as the save loads.
BOUNDED_MIN = 6


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(damperbounce.INSTALLS))
    options = parser.parse_args()
    tables = damperbounce.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in damperbounce.WITH_THIS_MOD
    page = damperbounce.HEAVY
    log = damperbounce.check_common(checks, tables, options.install, page, 1, BOUNDED_MIN)
    found = damperbounce.runs(tables, page)
    scene = damperbounce.BULLDOZER if options.install.startswith("parallax") else damperbounce.HEAVY_ROVER
    title = damperbounce.TITLES[scene]
    row = found.get(title)
    checks.check("%s sampled" % title.lower(), row is not None and row["top"] is not None, detail=str(list(found)))
    if row is None:
        checks.exit()
    damperbounce.check_parts(checks, row, title)
    cells = row["cells"]
    damaged = ksptest.number(log.get("wheel damaged"))
    if not fixed:
        checks.check("%s hops off its wheels: over %g m/s" % (title, HOPS_MIN), row["top"] > HOPS_MIN,
                     detail=cells["top speed"])
        checks.check("%s leaves the ground: %g %% of the time at least" % (title, OFF_MIN),
                     row["off"] is not None and row["off"] >= OFF_MIN, detail=cells["off the ground"])
    else:
        checks.check("%s stays on its wheels: under %g m/s" % (title, STILL_TOP_MAX), row["top"] < STILL_TOP_MAX,
                     fix=True, detail=cells["top speed"])
        checks.check("%s never leaves the ground" % title, row["off"] == 0, fix=True, detail=cells["off the ground"])
        checks.check("%s at rest at the end: under %g mm/s" % (title, REST_MAX * 1000),
                     row["tail"] is not None and row["tail"] < REST_MAX, fix=True,
                     detail=cells["top speed, last %d s" % damperbounce.LAST_SECONDS[page]])
        checks.check("KSP.log: no wheel damaged", damaged == 0, fix=True, detail=log.get("wheel damaged", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
