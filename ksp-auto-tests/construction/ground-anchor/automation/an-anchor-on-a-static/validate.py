"""Validates the results of "An anchor on a static", from the Markdown of extract.py alone.

    python extract.py an-anchor-on-a-static-fix.txt an-anchor-on-a-static-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the anchors sink into the runway by their collider when deployed, the anchor alone comes
            back up on its collider at a load, and the base, which KSP leaves where it was saved, ends far from the
            runway once the runway comes back somewhere else
    fix     with this mod as installed: both anchors stay on the runway, deployed and at every load, on both runways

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

RUNWAYS = ["The runway of the KSC", "The runway of the Desert Airfield"]
LABELS = ["alone", "with a battery"]
READINGS = ["deployed"] + ["load %d" % n for n in range(1, groundanchor.STATIC_LOADS + 1)]
# On stock, both anchors deployed on the runway of the KSC lay 20.8 and 20.7 mm under it (2026-12-18): their
# collider stops 20.8 mm above their origin.
DEPLOYED_MM = (-23, -18)
# On stock, at the second load, the runway of the KSC came back 120 mm higher, and the base, left where it was saved,
# ended 99.7 mm under it (2026-12-18; 116 mm above the runway of the Desert Airfield in the run before).
BASE_OFF_MIN_MM = 50
# With this mod, both anchors stayed within 0.41 mm of the runway of the KSC (2026-12-18), and within 1.6 mm of that
# of the Desert Airfield (the run before).
STILL_MAX_MM = 2


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(groundanchor.INSTALLS))
    options = parser.parse_args()
    tables = groundanchor.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in groundanchor.WITH_THIS_MOD
    scenes = len(groundanchor.STATIC_SCENES)
    loads = scenes * (1 + groundanchor.STATIC_LOADS)
    groundanchor.check_common(checks, tables, options.install, loads,
                              frozen_min=scenes * len(LABELS) * groundanchor.STATIC_LOADS,
                              deployed=scenes * len(LABELS))
    groundanchor.check_batteries(checks, tables, scenes)
    taken = tables.get("Taken from the cabin", [[]])[0]
    checks.check("%d anchors taken from the cabin into Bill's inventory" % (scenes * len(LABELS)),
                 len(taken) == scenes * len(LABELS) and all(r["held"] == groundanchor.ANCHOR_NAME for r in taken),
                 detail=str(taken))

    for runway in RUNWAYS:
        rows = tables.get("%s: above the runway" % runway, [[]])[0]
        heights = {label: dict(zip([r[""] for r in rows], groundanchor.column(rows, label))) for label in LABELS}
        detail = "; ".join("%s: %s" % (label, ", ".join("%s %s mm" % kv for kv in heights[label].items()))
                           for label in LABELS)
        found = [h for label in LABELS for h in heights[label].values()]
        checks.check("%s: both anchors read when deployed and at each load" % runway,
                     [r[""] for r in rows] == READINGS and all(h is not None for h in found), detail=detail)
        if not fixed:
            deployed = [heights[label].get("deployed") for label in LABELS]
            checks.check("%s, deployed: both anchors %g to %g mm under the runway" % (runway, -DEPLOYED_MM[1],
                                                                                    -DEPLOYED_MM[0]),
                         all(h is not None and DEPLOYED_MM[0] <= h <= DEPLOYED_MM[1] for h in deployed),
                         detail=detail)
            if runway == RUNWAYS[0]:
                base = [h for r, h in heights["with a battery"].items() if r != "deployed" and h is not None]
                checks.check("%s, loaded: the base more than %g mm off the runway at a load" % (runway,
                                                                                               BASE_OFF_MIN_MM),
                             bool(base) and max(abs(h) for h in base) > BASE_OFF_MIN_MM, detail=detail)
        else:
            checks.check("%s: both anchors within %g mm of the runway, deployed and at each load"
                         % (runway, STILL_MAX_MM),
                         bool(found) and all(h is not None and abs(h) <= STILL_MAX_MM for h in found), fix=True,
                         detail=detail)
    checks.exit()


if __name__ == "__main__":
    main()
