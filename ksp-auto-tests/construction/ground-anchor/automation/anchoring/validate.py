"""Validates the results of "Checking the anchor: anchoring a base", from the Markdown of extract.py alone.

    python extract.py anchoring-fix.txt anchoring-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: deployed, the anchor sinks into the ground by the 20.8 mm its collider stops above its
            origin; loaded, the anchor alone comes back up on its collider, and the base ends far above the ground
    fix     with this mod as installed: the anchor stays on the ground, alone or under a battery, deployed and at
            every load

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

# On stock, the anchor deployed lies 20.8 and 20.9 mm under the ground, alone and under a battery (2026-12-18): its
# collider stops 20.8 mm above its origin, and the rivet freezes it where its origin went.
DEPLOYED_MM = (-23, -18)
# Loaded, the anchor alone came back 20.1 then 20.4 mm above the ground (2026-12-18): on its collider.
ALONE_MM = (15, 25)
# Loaded twice, the base came back 303.4 mm above the ground (2026-12-18; 263.4 mm in the run before): KSP puts it
# back at the height it computes for the terrain, and riveted, it stays there.
BASE_LIFTED_MIN_MM = 100
# With this mod, the base read +0.001, +0.012 and +0.003 mm (2026-12-18).
STILL_MAX_MM = 1
CASES = [("alone", "The anchor alone"), ("with a battery", "The anchor with a battery")]
READINGS = ["deployed"] + ["load %d" % n for n in range(1, groundanchor.ANCHORING_LOADS + 1)]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(groundanchor.INSTALLS))
    options = parser.parse_args()
    tables = groundanchor.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in groundanchor.WITH_THIS_MOD
    loads = len(CASES) * (1 + groundanchor.ANCHORING_LOADS)
    groundanchor.check_common(checks, tables, options.install, loads,
                              frozen_min=len(CASES) * groundanchor.ANCHORING_LOADS, deployed=len(CASES))
    groundanchor.check_batteries(checks, tables, 1)

    heights = {}
    for case, title in CASES:
        rows = tables.get(title, [[]])[0]
        heights[case] = dict(zip([r[""] for r in rows], groundanchor.column(rows, "above the ground")))
        checks.check("%s: the anchor read when deployed and at each load" % case,
                     [r[""] for r in rows] == READINGS and all(h is not None for h in heights[case].values()),
                     detail=str(heights[case]))

    def detail(case):
        return ", ".join("%s %s mm" % kv for kv in heights[case].items())

    if not fixed:
        for case, _ in CASES:
            deployed = heights[case].get("deployed")
            checks.check("%s, deployed: the anchor %g to %g mm under the ground" % (case, -DEPLOYED_MM[1],
                                                                                  -DEPLOYED_MM[0]),
                         deployed is not None and DEPLOYED_MM[0] <= deployed <= DEPLOYED_MM[1], detail=detail(case))
        loaded = [h for r, h in heights["alone"].items() if r != "deployed"]
        checks.check("alone, loaded: the anchor back up on its collider, %g to %g mm above the ground at each load"
                     % ALONE_MM, bool(loaded) and all(h is not None and ALONE_MM[0] <= h <= ALONE_MM[1]
                                                      for h in loaded), detail=detail("alone"))
        last = heights["with a battery"].get(READINGS[-1])
        checks.check("with a battery, loaded twice: the base more than %g mm above the ground" % BASE_LIFTED_MIN_MM,
                     last is not None and last > BASE_LIFTED_MIN_MM, detail=detail("with a battery"))
    else:
        for case, _ in CASES:
            found = list(heights[case].values())
            checks.check("%s: the anchor within %g mm of the ground, deployed and at each load" % (case, STILL_MAX_MM),
                         bool(found) and all(h is not None and abs(h) <= STILL_MAX_MM for h in found), fix=True,
                         detail=detail(case))
    checks.exit()


if __name__ == "__main__":
    main()
