"""Validates the results of "Checking a part hidden while it touches another", from the Markdown of extract.py alone.

    python extract.py ../../checking/over-the-window/over-the-window-fix.txt
        ../../checking/over-the-window/over-the-window-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the jetpack against the frame is red, listed as touching it; over the window it is
            hidden; back on bare grass it still lists the frame, is still red, and the click leaves it in hand;
            nothing-touched, the control, is placeable on the grass, and the click places it
    fix     with this mod as installed: the same in the frame and over the window; back on bare grass it lists
            nothing, is placeable, and the click places it; KSP.log tells the frame forgotten once

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionpanelhover  # noqa: E402
from constructionpanelhover import ksptest  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionpanelhover.INSTALLS))
    options = parser.parse_args()

    cp = constructionpanelhover
    tables = cp.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cp.WITH_THIS_MOD
    log = cp.check_common(checks, tables, options.install)
    steps = cp.by_gesture(tables, "The jetpack at each step", "step")
    clicks = cp.by_gesture(tables, "The click on the grass")
    frame = cp.FRAME_COLLIDER

    def cells(r):
        """The cells of a step a claim reads."""
        return "shows %s, placeable %s, touching %s" % (r.get("shows"), r.get("placeable"), r.get("touching"))

    for name, first_spot, _ in cp.GESTURES:
        first = steps.get((name, first_spot), {})
        hidden = steps.get((name, "over the window"), {})
        back = steps.get((name, "back on the grass"), {})
        click = clicks.get((name,), {})
        placed = "held after the click: %s; on the ground: %s" % (click.get("held after the click"),
                                                                  click.get("jetpack on the ground"))
        if name == "nothing-touched":
            checks.check("%s (the control): on the grass, the jetpack shows, placeable, touching nothing" % name,
                         first.get("shows") == "yes" and first.get("placeable") == "yes"
                         and first.get("touching") == "none", detail=cells(first))
        else:
            checks.check("%s: in the frame, the jetpack shows, red, listed as touching %s" % (name, frame),
                         first.get("shows") == "yes" and first.get("placeable") == "no"
                         and frame in (first.get("touching") or "").split(", "), detail=cells(first))
        checks.check("%s: over the window, the jetpack is hidden" % name, hidden.get("shows") == "no",
                     detail=cells(hidden))
        if name == "nothing-touched":
            checks.check("%s (the control): back on the grass, placeable, touching nothing; the click places the "
                         "jetpack on the ground" % name,
                         back.get("shows") == "yes" and back.get("placeable") == "yes"
                         and back.get("touching") == "none" and click.get("held after the click") == "nothing"
                         and click.get("jetpack on the ground") not in (None, "none"),
                         detail="%s; %s" % (cells(back), placed))
            continue
        if not fixed:
            checks.check("%s: back on bare grass, the jetpack shows, still red, still listed as touching %s"
                         % (name, frame),
                         back.get("shows") == "yes" and back.get("placeable") == "no"
                         and back.get("touching") == frame, detail=cells(back))
            checks.check("%s: the click on the grass is refused, the jetpack still in hand" % name,
                         click.get("held after the click") == cp.JETPACK_NAME
                         and click.get("jetpack on the ground") == "none", detail=placed)
        else:
            checks.check("%s: back on bare grass, the jetpack shows, placeable, touching nothing" % name,
                         back.get("shows") == "yes" and back.get("placeable") == "yes"
                         and back.get("touching") == "none", fix=True, detail=cells(back))
            checks.check("%s: the click on the grass places the jetpack on the ground" % name,
                         click.get("held after the click") == "nothing"
                         and click.get("jetpack on the ground") not in (None, "none"), fix=True, detail=placed)
    if fixed:
        checks.check("KSP.log: one held part hidden with its contact forgotten, the %s of the frame, and no other "
                     "contact forgotten" % frame,
                     log.get("frame forgotten") == "1" and log.get("contacts forgotten") == "1", fix=True,
                     detail="%s, %s" % (log.get("frame forgotten"), log.get("contacts forgotten")))
    checks.exit()


if __name__ == "__main__":
    main()
