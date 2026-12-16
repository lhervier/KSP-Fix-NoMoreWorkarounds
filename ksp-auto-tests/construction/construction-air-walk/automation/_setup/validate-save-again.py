"""Validates the save of "Checking Construction Air Walk" made again with this mod, from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes: a save the page can load, the crane and Harraud at
rest, the crane with all its parts, Harraud standing on its panel in the air, this mod running, nothing of it left
in the save.
Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionairwalk  # noqa: E402
from constructionairwalk import ksptest  # noqa: E402

REST_MAX_S = 120


def main():
    cc = constructionairwalk
    tables = cc.read_markdown(sys.argv[1])
    checks = ksptest.Checks()
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Construction Air Walk on once", log.get("Construction Air Walk on") == "1",
                 detail=log.get("Construction Air Walk on", "not read"))
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)
    craft = {r["craft"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for name, parts in cc.CRAFT.items():
        row = craft.get(name, {})
        checks.check("%s holds its %d part(s)" % (name, parts), row.get("parts") == str(parts),
                     detail="%s parts" % row.get("parts"))
    kerbal = (tables.get("Harraud", [[]])[0] or [{}])[0]
    checks.check("Harraud stands on the panel, one contact counted, landed, more than %g m above the ground" % cc.AIR_M,
                 kerbal.get("contact with the panel") == "1" and kerbal.get("landed") == "True"
                 and (cc.first(kerbal.get("height above the ground")) or 0) > cc.AIR_M,
                 detail="%s, %s, landed %s" % (kerbal.get("contact with the panel"),
                                               kerbal.get("height above the ground"), kerbal.get("landed")))
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    after = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "saved again")
    before = sorted((v["vessel"], v["parts"]) for v in vessels if v["save"] == "started from")
    wanted = sorted((name, str(parts)) for name, parts in cc.CRAFT.items())
    checks.check("the save holds the crane and Harraud, as the save it started from",
                 after == before == wanted, detail="saved again: %s; started from: %s" % (after, before))
    checks.exit()


if __name__ == "__main__":
    main()
