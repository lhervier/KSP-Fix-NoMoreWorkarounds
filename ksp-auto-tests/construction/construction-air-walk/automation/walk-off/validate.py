"""Validates the results of "Checking a kerbal walking off a crane after holding a part", from the Markdown of
extract.py alone.

    python extract.py ../../checking/walk-off/walk-off-fix.txt ../../checking/walk-off/walk-off-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: a part picked, then dropped, the port as the solar panel of the inventory, each
            counts Harraud's contact with the panel once more;
            once he has walked off the crane, one is left, he still counts as landed and stays in the air; nothing-held,
            the control, falls to the ground
    fix     with this mod as installed: the contact stays counted once; once he has walked off the crane, none is
            left, and he falls to the ground, as in the control; KSP.log tells the contacts this mod counted once

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionairwalk  # noqa: E402
from constructionairwalk import ksptest  # noqa: E402

READINGS = [label for label, _ in constructionairwalk.READINGS]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionairwalk.INSTALLS))
    options = parser.parse_args()
    ca = constructionairwalk
    tables = ca.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in ca.WITH_THIS_MOD

    log = ca.check_common(checks, tables, options.install)
    contacts = ca.by_gesture(tables, "The kerbal's contact with the panel")
    heights = ca.by_gesture(tables, "The kerbal's height above the ground")
    landed = ca.by_gesture(tables, "The kerbal landed")
    unread = ["%s %s" % (name, column) for name, _ in ca.GESTURES for column in READINGS
              if ksptest.number(contacts.get(name, {}).get(column)) is None
              or ca.first(heights.get(name, {}).get(column)) is None]
    checks.check("Harraud read at every reading", not unread, detail="not read: %s" % (", ".join(unread) or "none"))
    if unread:
        checks.exit()

    later = READINGS[-1]
    for name in sorted(ca.HOLDING):
        count = {column: ksptest.number(contacts[name][column]) for column in READINGS}
        high = {column: ca.first(heights[name][column]) for column in READINGS}

        def detail(*columns):
            """The cells a claim reads, by column."""
            return "; ".join("%s: contact %s, %s, landed %s" % (column, contacts[name][column], heights[name][column],
                                                                 landed[name][column]) for column in columns)

        if not fixed:
            checks.check("%s: picking the part counts the contact again, dropping it once more (1, 2, 3)" % name,
                         [count["standing"], count["part in hand"], count["part dropped"]] == [1, 2, 3],
                         detail=detail("standing", "part in hand", "part dropped"))
            checks.check("%s: walked off the crane, one contact is left, Harraud counts as landed, more than %g m "
                         "above the ground" % (name, ca.AIR_M),
                         count["walked off"] == 1 and landed[name]["walked off"] == "True"
                         and high["walked off"] > ca.AIR_M, detail=detail("walked off"))
            checks.check("%s: %s, still in the air, lower than once walked off (he sinks slowly)" % (name, later),
                         landed[name][later] == "True" and ca.AIR_M < high[later] < high["walked off"],
                         detail=detail("walked off", later))
        else:
            checks.check("%s: picking and dropping the part leave the contact counted once" % name,
                         [count["standing"], count["part in hand"], count["part dropped"]] == [1, 1, 1], fix=True,
                         detail=detail("standing", "part in hand", "part dropped"))
            checks.check("%s: walked off the crane, Harraud falls to the ground, less than %g m above it %s"
                         % (name, ca.GROUND_M, later), count[later] == 0 and high[later] < ca.GROUND_M, fix=True,
                         detail=detail("walked off", later))
    if fixed:
        least = 2 * len(ca.HOLDING)
        checks.check("KSP.log: contacts counted once, %d at least (each part picked, then dropped)" % least,
                     (ksptest.number(log.get("counted once")) or 0) >= least, fix=True,
                     detail=log.get("counted once", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
