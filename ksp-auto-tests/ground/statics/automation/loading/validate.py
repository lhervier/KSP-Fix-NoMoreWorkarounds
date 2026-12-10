"""Validates the results of "Checking the statics: loading the same save", from the Markdown of extract.py alone.

    python extract.py ../../checking/loading/loads-fix.txt ../../checking/loading/loads-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock, kk-stock     without this mod: KSP puts both craft back at the same place, and the runway comes back
                        somewhere else against the ground beside it at each load
    fix, kk-fix         with this mod as installed: the runway, the ground and both craft come back at the same place
                        (on the Mun, from the second load on)

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

LOADS = 6
READINGS = 2 * LOADS
# KSP hands both craft back at the same place at every load: On rails within three micrometres in the campaign before,
# on stock and with this mod, on Kerbin and on the Mun.
ON_RAILS_MM = 0.01
# Without this mod the runway comes back somewhere else against the ground beside it: the step between the two spread
# over 38.5 mm on Kerbin and 36.1 mm on the Mun in the campaign before, two to three steps of a float there (62.5 and
# 15.6 mm). More than a tenth of a step on both.
STOCK_STEP_STEPS = 0.1
# With this mod the runway, the ground and both craft come back at the same place: the deck within 0.177 mm, the step
# within 0.274 mm, the craft within 0.208 mm on Kerbin, everything within 0.06 mm on the Mun from the second load on,
# in the campaign before. The remainder of the runway of the KSC is not explained, and a tenth of a float step on the
# Mun is 1.6 mm: half a millimetre on both.
FIX_SPREAD_MM = 0.5
# Both craft at rest within this time, at every reading.
REST_MAX_S = 120


def cells(row):
    """The values of a row of a heights table, by position: ground, runway, step."""
    return [ksptest.number((c or "").strip("*").split(" ")[0]) for c in list(row.values())[1:4]]


def validate(tables, install, checks):
    """Checks the claims of this page on tables, the Markdown of extract.py read by ksptest.read_tables, for a run
    played on install (one of --install), into checks. The page of BurstPQS checks the same claims on its runs
    (statics.page_validation)."""
    fixed = not install.endswith("stock")
    kk = install.startswith("kk-")

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    if kk:
        version = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}.get(
            "KerbalKonstructs", "not read")
        checks.check("KSP.log: Kerbal Konstructs loaded", version not in ("not read", "not loaded"), detail=version)

    rows = tables.get("Readings", [[]])[0]
    checks.check("%d loads, two readings each, KSP.log saying the same" % LOADS,
                 len(rows) == READINGS and log.get("initializing flight mode") == str(LOADS),
                 detail="%d readings, %s loads in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    slow = ["load %s %s" % (r["load"], r["craft"]) for r in rows
            if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("both craft come to rest at every load", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))
    if kk:
        unread = ["load %s %s" % (r["load"], r["craft"]) for r in rows if r["colliders read"] != "yes"]
        checks.check("KSP Diag - Colliders read at every reading", not unread,
                     detail="not read: %s" % (", ".join(unread) or "none"))
        # Kerbal Konstructs leaves sections of the deck of its runway on at the first load of a session, and switches
        # them off from the second on, on stock as with this mod (2026-12-07: Section2_Mesh and Section3_Mesh).
        listed = tables.get("Colliders of the statics", [[]])[0]
        first = [r for r in listed if r["load"] == "1" and r["not on at every reading"] != "—"]
        later_on = [r for r in listed if r["load"] != "1" and any(not n.endswith("(off)") for n in
                                                                   r["not on at every reading"].split(", ") if n != "—")]
        checks.check("colliders of the runway on at the first load only, off from the second on",
                     len(first) == 2 and not later_on,
                     detail="first load: %s; on later: %s" % ("; ".join(r["not on at every reading"] for r in first)
                                                              or "none", len(later_on)))

    ground = {r["load"]: r for r in tables.get("Ground under craft (mm)", [[]])[0]}
    settled = {r["load"]: r for r in tables.get("Settled (mm)", [[]])[0]}
    unread = [n for n in map(str, range(1, LOADS + 1)) for t in (ground, settled)
              if n not in t or None in cells(t[n])]
    checks.check("both instruments recorded on both craft at every load", not unread,
                 detail="not read at load %s" % (", ".join(sorted(set(unread))) or "none"))

    rails = tables.get("On rails", [[]])[0]
    spreads = [ksptest.number((r.get("spread of *On rails*") or "").split(" ")[0]) for r in rails]
    checks.check("KSP hands both craft back at the same place: On rails within %g mm" % ON_RAILS_MM,
                 len(spreads) == 2 and all(s is not None and s <= ON_RAILS_MM for s in spreads),
                 detail=", ".join("%s %s" % (r["craft"], r["spread of *On rails*"]) for r in rails))
    steps = [ksptest.number((r.get("float step there") or "").split(" ")[0]) for r in rails]
    step = steps[1] if len(steps) == 2 else None

    ground_all = cells(ground.get("**lowest to highest**", {}))
    moves = [r for r in rows if r["moved by KSP"] != "—"]
    # Without this mod, the ground may come back inside a craft hard enough to break it: the reading after is of what
    # is left, marked and left out of the spreads by extract.py. At least two readings of each craft must remain.
    replaced = [r for r in rows if r["replaced"] == "yes"]
    kept = {c: sum(1 for r in rows if r["craft"] == c and r["replaced"] == "no") for c in statics.CRAFTS}
    checks.check("each craft read whole at two loads at least", all(n >= 2 for n in kept.values()),
                 detail="replaced: %s" % (", ".join("load %s %s" % (r["load"], r["craft"]) for r in replaced) or "none"))
    if not fixed:
        checks.check("the runway comes back somewhere else against the ground beside it: the step under the craft "
                     "spreads over more than %g float step" % STOCK_STEP_STEPS,
                     ground_all[2] is not None and step and ground_all[2] > STOCK_STEP_STEPS * step,
                     detail="%s mm (step %s mm)" % (ground_all[2], step))
    else:
        # On the Mun, the first load of a session reads another surface of the runway, which this mod does not touch:
        # the claims hold from the second load on.
        label = "**the same, from load 2**" if kk else "**lowest to highest**"
        where = " from the second load on" if kk else ""
        g, s = cells(ground.get(label, {})), cells(settled.get(label, {}))
        checks.check("the deck of the runway and the ground beside it come back at the same place%s: Ground under "
                     "craft within %g mm, the step too" % (where, FIX_SPREAD_MM),
                     all(v is not None and v <= FIX_SPREAD_MM for v in g), fix=True,
                     detail="ground %s, runway %s, step %s mm" % tuple(g))
        checks.check("both craft come to rest at the same place%s: Settled within %g mm, the step between them too"
                     % (where, FIX_SPREAD_MM), all(v is not None and v <= FIX_SPREAD_MM for v in s), fix=True,
                     detail="ground %s, runway %s, step %s mm" % tuple(s))
        checks.check("no part explodes", log.get("Exploded") == "0", fix=True,
                     detail="%s part(s) exploded" % log.get("Exploded", "not read"))
        checks.check("KSP moved no craft itself", not moves, fix=True,
                     detail=", ".join("load %s %s" % (r["load"], r["moved by KSP"]) for r in moves) or "none")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(statics.INSTALLS))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    validate(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
