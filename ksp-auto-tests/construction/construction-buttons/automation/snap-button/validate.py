"""Validates the results of "Checking the snap button", from the Markdown of extract.py alone.

    python extract.py ../../checking/snap-button/snap-button-fix.txt
        ../../checking/snap-button/snap-button-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the icon shows fine moves when the mode opens, and again after the pause, while the
            setting is steps; each click sets the icon of the setting; after the second click, steps, the pause puts
            fine moves back on the icon
    fix     with this mod as installed: the icon shows the setting at every step; KSP.log tells the icon set when the
            mode opens and after each pause

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionbuttons  # noqa: E402
from constructionbuttons import ksptest  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionbuttons.INSTALLS))
    options = parser.parse_args()

    cb = constructionbuttons
    tables = cb.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cb.WITH_THIS_MOD
    cb.check_common(checks, tables, cb.SNAP_PAGE, options.install)
    steps = cb.by_step(tables, "The snap button at each step")

    def cells(step):
        r = steps.get(step, {})
        return "%s: setting %s, icon %s" % (step, r.get("setting"), r.get("icon"))

    run = cb.row(tables, "The run")
    checks.check("the game paused and resumed three times", run.get("paused and resumed") == "3 of 3",
                 detail=run.get("paused and resumed"))
    checks.check("the setting: steps, then fine after the first click, steps again after the second",
                 all(steps.get(s, {}).get("setting") == v for s, v in cb.SNAP_SETTING.items()),
                 detail="; ".join(cells(s) for s, _ in cb.SNAP_STEPS))
    for step in ("first click", "second click"):
        checks.check("%s: the icon shows the setting, %s" % (step, cb.SNAP_SETTING[step]),
                     steps.get(step, {}).get("icon") == cb.SNAP_SETTING[step], detail=cells(step))
    unset = ["opened", "paused", "paused after the first click", "paused after the second click"]
    if not fixed:
        for step in ("opened", "paused"):
            checks.check("%s: the icon shows fine moves while the setting is steps" % step,
                         steps.get(step, {}).get("icon") == "fine" and steps.get(step, {}).get("setting") == "steps",
                         detail=cells(step))
        step = "paused after the first click"
        checks.check("%s: the icon shows fine moves, the setting fine too" % step,
                     steps.get(step, {}).get("icon") == "fine", detail=cells(step))
        step = "paused after the second click"
        checks.check("%s: the pause puts fine moves back on the icon while the setting is steps" % step,
                     steps.get(step, {}).get("icon") == "fine" and steps.get(step, {}).get("setting") == "steps",
                     detail=cells(step))
    else:
        for step in unset:
            checks.check("%s: the icon shows the setting, %s" % (step, cb.SNAP_SETTING[step]),
                         steps.get(step, {}).get("icon") == cb.SNAP_SETTING[step], fix=True, detail=cells(step))
    checks.exit()


if __name__ == "__main__":
    main()
