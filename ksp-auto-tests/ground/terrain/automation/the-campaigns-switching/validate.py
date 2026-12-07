"""Validates the results of "BurstPQS: the campaigns" (switching to a craft far away), from the Markdown of extract.py
alone.

    python extract.py switches-burstpqs-fix.txt switches-burstpqs-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-stock    BurstPQS without this mod: it builds Kerbin, and the ground under the capsule is at the same
                      place at each loading, the capsule coming to rest at the same place
    burstpqs-fix      with this mod as installed: the same, this mod leaving Kerbin to BurstPQS

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install burstpqs-fix, fail on those only; any other failing means
the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

ROUNDS = 6
# The distances of the game for a landed craft, the capsule held where the save put it, the switch moving no ground,
# the capsule coming to rest by as much as the ground moved: as on the switching page.
PACKED_M, UNLOADED_M = 350, 2500
ON_RAILS_MM = 0.01
ACROSS_SWITCH_MM = 1.0
GAP_MM = 1.0
# BurstPQS holds the ground as this mod does on the switching page: within 0.1 mm (0.003 mm with BurstPQS alone,
# 0.005 with this mod too, BurstPQS 1.0.30, 2026-11-04), the capsule within a tenth of a float step.
GROUND_MM = 0.1
SETTLED_STEPS = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["burstpqs-stock", "burstpqs-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install.endswith("fix")

    terrain.check_burstpqs(checks, tables, ["Kerbin"], fixed)
    rows = tables.get("Lines", [[]])[0]
    checks.check("%d rounds of two lines" % ROUNDS, len(rows) == ROUNDS * 2, detail="%d lines" % len(rows))
    wrong = []
    for r in rows:
        distance, moved = ksptest.number(r["distance (m)"]), first(r["*Moved*"])
        ok = r["target"] != "none" and distance is not None and PACKED_M < distance < UNLOADED_M and moved is not None
        if r["line"] == "1":
            ok = ok and r["flying"] != r["target"] and moved == 0
        elif r["line"] == "2":
            ok = ok and r["flying"] == r["target"]
        else:
            ok = False
        if not ok:
            wrong.append("round %s line %s (%s m, flying %s, Moved %s)"
                         % (r["round"], r["line"], r["distance (m)"], r["flying"], r["*Moved*"]))
    checks.check("each line recorded where the protocol puts it: the capsule packed, held, then flown",
                 not wrong, detail=", ".join(wrong) or "all")

    series = {r["what"]: r["spread"] for r in tables.get("Over the series", [[]])[0]}
    step = first(series.get("float step there"))
    rails = first(series.get("*On rails*, every line read"))
    checks.check("the capsule is held where the save put it: On rails within %g mm" % ON_RAILS_MM,
                 rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    across = first(series.get("*Difference*, across the switch, at most"))
    checks.check("the switch does not move the ground: Difference, line 1 to line 2, within %g mm" % ACROSS_SWITCH_MM,
                 across is not None and across <= ACROSS_SWITCH_MM, detail="%s mm" % across)
    gap = first(series.get("*Moved* minus *Difference*, after the switch"))
    checks.check("the capsule comes to rest by as much as the ground moved: Moved minus Difference within %g mm"
                 % GAP_MM, gap is not None and gap <= GAP_MM, detail="%s mm" % gap)
    ground = first(series.get("*Difference*, after the switch"))
    settled = first(series.get("*Settled*, after the switch"))
    checks.check("the ground is at the same place at each loading: Difference within %g mm" % GROUND_MM,
                 ground is not None and ground <= GROUND_MM, fix=fixed, detail="%s mm" % ground)
    checks.check("the capsule comes to rest at the same place: Settled within %g float step" % SETTLED_STEPS,
                 settled is not None and step and settled <= SETTLED_STEPS * step, fix=fixed,
                 detail="%s mm (step %s mm)" % (settled, step))
    checks.exit()


if __name__ == "__main__":
    main()
