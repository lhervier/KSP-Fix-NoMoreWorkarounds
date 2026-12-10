"""Validates the results of "Time warp", in flight, from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/time-warp/in-flight-kk-fix.txt ../../non-regression/stock/time-warp/in-flight-kk-fix.log.gz > out.md
    python validate.py out.md --install kk-fix

--install names the install the run was played in, and so the claims checked:

    kk-stock    without this mod: the protocol played as it says, the rover passing over the capsule in time warp; how
                far the launch pad comes back under the capsule after the Switch To is read, not judged: it is a draw
                of the loading, 33 to 34 mm in three runs and 0.03 mm in one (2026-12-08)
    kk-fix      with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the same, this mod taking
                the launch pad out of its sphere as the rover comes within reach and putting it back as it leaves, and
                the launch pad coming back where it was

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install kk-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

READINGS = ["loaded", "after the pass"]
# The static Kerbal Konstructs places on the Mun for this page: its group, as KSP.log names it.
LAUNCH_PAD = "NewGroup"
# The deck of the launch pad stands 27.6 m above the height KSP computes for the ground under it: a reading whose
# Difference reads less than a metre was not taken on the deck.
DECK_MM = 1000.0
# The rate of the pass, and how close the rover must come: within the reach of this mod, where it takes the launch pad
# out of its sphere (statics.REACH_M); the protocol aims at 3 km.
RATE, REACH_M = 10.0, statics.REACH_M
# The time warp starts and stops farther from the capsule than this mod puts a static back under its sphere
# (statics.PUT_BACK_M): the whole time the launch pad may be out of it, the rover flies in time warp.
PUT_BACK_M = statics.PUT_BACK_M
# Without this mod, the Switch To loads the capsule's scene again, and where the launch pad comes back is a draw of
# that loading: 33.180 to 34.265 mm in three runs, 0.029 mm in one (2026-12-08). Not judged.
# With this mod, it comes back where it was: 0.018 mm (2026-12-08). Half a millimetre, as for the
# loading page and the pass on the ground: far below a tenth of a float step on the Mun (1.6 mm), and below the 24 to
# 34 mm this mod corrects the launch pad by as it takes it out.
FIX_MOVED_MM = 0.5


def first(cell):
    """The number a cell starts with: "0.111 mm" → 0.111, "10×" → 10; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*×"))


def validate(tables, install, checks):
    """Checks the claims of this page on tables, the Markdown of extract.py read by ksptest.read_tables, for a run
    played on install (one of --install), into checks. The page of BurstPQS checks the same claims on its runs
    (statics.page_validation)."""
    fixed = install == "kk-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}
    version = versions.get("KerbalKonstructs", "not read")
    checks.check("KSP.log: Kerbal Konstructs loaded", version not in ("not read", "not loaded"), detail=version)
    placed = log.get("Mun: statics placed in double precision, first one")
    checks.check("KSP.log: the launch pad the first static taken out of its sphere on the Mun",
                 placed == (LAUNCH_PAD if fixed else "—"), fix=fixed, detail=placed or "not read")
    # At Debug, the launch pad goes out of its sphere at each reading, and back under it as the scene changes; during
    # the pass, out as the rover comes within reach, back as it leaves; nothing else of it.
    pad = {"before": "%s out, %s back" % (LAUNCH_PAD, LAUNCH_PAD), "pass": "%s out, %s back" % (LAUNCH_PAD, LAUNCH_PAD),
           "after": "%s out" % LAUNCH_PAD}
    for phase, what in (("before", "at the first reading, out of its sphere, back under it at the space centre"),
                        ("pass", "during the pass, out of its sphere once, then back under it once"),
                        ("after", "after the Switch To, out of its sphere, not back under it before the run quits")):
        cell = log.get("statics of the Mun (Debug), %s" % ("before the rover" if phase == "before" else
                                                           "the pass" if phase == "pass" else "after the pass"))
        mine = ", ".join(p for p in (cell or "").split(", ") if p.startswith(LAUNCH_PAD + " ")) or "—"
        checks.check("KSP.log, at Debug: the launch pad %s" % what, mine == (pad[phase] if fixed else "—"), fix=fixed,
                     detail=cell or "not read")
    checks.check("KSP.log: the run quits KSP once", log.get("the run quits KSP") == "1",
                 detail=log.get("the run quits KSP", "not read"))
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    checks.check("KSP.log: no part explodes", log.get("Exploded") == "0", detail=log.get("Exploded", "not read"))
    # The first loading of the save writes errors of KSP and of Kerbal Konstructs, before the rover (the page lists
    # them); from the rover on, none until the run quits KSP.
    errors = log.get("errors, from the rover until the run quits KSP")
    checks.check("KSP.log: no error from the launch of the rover until the run quits KSP", errors == "0",
                 detail=errors or "not read")

    lines = tables.get("Readings", [[]])[0]
    checks.check("two readings: %s" % ", ".join(READINGS), [r["section"] for r in lines] == READINGS,
                 detail=", ".join(r["section"] for r in lines) or "none")
    off = ["%s (%s mm, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"]) for r in lines
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] != "LANDED"]
    checks.check("both readings on the launch pad, the capsule landed: Difference above %g mm" % DECK_MM, not off,
                 detail=", ".join(off) or "both")
    restless = [r["section"] for r in lines if r["rest (s)"] == "not at rest"]
    checks.check("the capsule at rest at both readings", not restless,
                 detail="not at rest at %s" % ", ".join(restless) if restless else "both")

    flown = {r["what"]: r["value"] for r in tables.get("The pass", [[]])[0]}
    rate = first(flown.get("the rate"))
    checks.check("time warp on rails at %g×" % RATE, rate == RATE, detail=flown.get("the rate", "not read"))
    closest = first(flown.get("the closest to the capsule"))
    checks.check("the rover within %s m of the capsule" % format(REACH_M, ",.0f"),
                 closest is not None and closest < REACH_M, detail=flown.get("the closest to the capsule", "not read"))
    ends = [first(flown.get(w)) for w in ("from the capsule as the time warp starts", "from the capsule as it stops")]
    checks.check("the time warp starting and stopping farther than %s m from the capsule" % format(PUT_BACK_M, ",.0f"),
                 all(e is not None and e > PUT_BACK_M for e in ends),
                 detail="%s, %s m" % tuple(format(e, ",.0f") if e is not None else "none" for e in ends))
    within = "the lowest rate within %s km" % format(PUT_BACK_M / 1000.0, ".2f")
    checks.check("at %g× all the time the rover is within %s m of the capsule" % (RATE, format(PUT_BACK_M, ",.0f")),
                 first(flown.get(within)) == RATE, detail=flown.get(within, "not read"))

    pad_table = {r["what"]: r["value"] for r in tables.get("The launch pad under the capsule (mm)", [[], []])[1]}
    moved = first(pad_table.get("*Difference*, after minus before"))
    if fixed:
        checks.check("the launch pad back where it was after the pass: within %g mm" % FIX_MOVED_MM,
                     moved is not None and abs(moved) <= FIX_MOVED_MM, fix=True, detail="%s mm" % moved)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["kk-stock", "kk-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    validate(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
