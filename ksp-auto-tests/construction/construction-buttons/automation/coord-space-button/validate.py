"""Validates the results of "Checking the coordinate space button", from the Markdown of extract.py alone.

    python extract.py ../../checking/coord-space-button/coord-space-button-fix.txt
        ../../checking/coord-space-button/coord-space-button-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the label reads Absolute, untranslated, with the Move tool and with the Rotate tool,
            whose gizmo is in local space; each click writes the label of the new space, translated; back to the
            Rotate tool, the label reads the space the Move tool was left in, not the Rotate tool's
    fix     with this mod as installed: the label reads, translated, the space of the gizmo of the tool in use at
            every step; KSP.log tells the label set each time a gizmo is asked for

On both, the gizmo lies along the axes of the turned nose cone in local space, and not in absolute space. One PASS or
FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the results
of a run without it, checked with --install fix, fail on those only; any other failing means the protocol is broken.
Python 3 alone.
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
    cb.check_common(checks, tables, cb.COORD_PAGE, options.install)
    steps = cb.by_step(tables, "The coordinate space button at each step")
    strings = cb.row(tables, "The strings of the button")
    labels = {"absolute": strings.get("absolute"), "local": strings.get("local")}

    def cells(step):
        r = steps.get(step, {})
        return "%s: %s tool, %s gizmo, %s axes, label %s" % (step, r.get("tool"), r.get("gizmo space"),
                                                             r.get("gizmo axes"), r.get("label"))

    checks.check("the game's label of absolute space is not the prefab's %s, for the label to tell translated from "
                 "not" % cb.PREFAB_LABEL,
                 labels["absolute"] not in (None, "not read", cb.PREFAB_LABEL),
                 detail="%s: absolute %s, local %s" % (strings.get("language"), labels["absolute"], labels["local"]))
    run = cb.row(tables, "The run")
    checks.check("the turned nose cone selected", run.get("selected") == str(cb.CONE), detail=run.get("selected"))
    checks.check("the tools and the spaces of their gizmos: Move absolute, Rotate local, then each click switches the "
                 "space of the tool in use, and each tool keeps its own",
                 all(steps.get(s, {}).get("tool") == t and steps.get(s, {}).get("gizmo space") == cb.COORD_SPACE[s]
                     for s, t, _ in cb.COORD_STEPS),
                 detail="; ".join(cells(s) for s, _, _ in cb.COORD_STEPS))
    checks.check("the gizmo lies along the axes of the nose cone in local space only",
                 all(steps.get(s, {}).get("gizmo axes")
                     == ("the part's" if cb.COORD_SPACE[s] == "local" else "not the part's")
                     for s, _, _ in cb.COORD_STEPS),
                 detail="; ".join(cells(s) for s, _, _ in cb.COORD_STEPS))
    for step in ("click, Rotate tool", "click, Move tool"):
        space = cb.COORD_SPACE[step]
        checks.check("%s: the label reads %s, translated (%s)" % (step, space, labels[space]),
                     steps.get(step, {}).get("label") == labels[space], detail=cells(step))
    unset = ["Move tool", "Rotate tool", "back to the Move tool", "back to the Rotate tool"]
    if not fixed:
        checks.check("Move tool: the label reads %s, untranslated" % cb.PREFAB_LABEL,
                     steps.get("Move tool", {}).get("label") == cb.PREFAB_LABEL, detail=cells("Move tool"))
        checks.check("Rotate tool: the label reads %s, while the gizmo is in local space" % cb.PREFAB_LABEL,
                     steps.get("Rotate tool", {}).get("label") == cb.PREFAB_LABEL, detail=cells("Rotate tool"))
        step = "back to the Rotate tool"
        checks.check("%s: the label reads local (%s), the space the Move tool was left in, while the gizmo is in "
                     "absolute space" % (step, labels["local"]),
                     steps.get(step, {}).get("label") == labels["local"], detail=cells(step))
    else:
        for step in unset:
            space = cb.COORD_SPACE[step]
            checks.check("%s: the label reads %s, translated (%s)" % (step, space, labels[space]),
                         steps.get(step, {}).get("label") == labels[space], fix=True, detail=cells(step))
    checks.exit()


if __name__ == "__main__":
    main()
