"""Validates the results of "Checking the ground: in flight", from the Markdown of extract.py alone.

    python extract.py ../../checking/flight/flight-kerbin-fix.txt ../../checking/flight/flight-kerbin-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock, rss-stock    without this mod: two quads of the highest level built at different moments of the flight
                        step up or down where they meet, by more than a tenth of a float step
    fix, rss-fix        with this mod as installed: they meet no worse than two quads built together

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from terrain import ksptest  # noqa: E402

# A flight long and fast enough: the craft from the launchpad, nearly still at the first Log, into the sea. The
# flights before took 55 to 73 Logs and reached 488 to 654 m/s; the world moves every frame from about 240 m/s on.
LEAST_LOGS = 30
PAD_MS = 1.0
FAST_MS = 300.0
ENDINGS = ("SPLASHED", "LANDED", "no active vessel")
# Quads built along the way, enough of them to judge: about 800 shared edges between cousins built in flight on
# Earth, 4,000 on Kerbin, in the flights before.
LEAST_PAIRS = 200
# Each quad keeps the height it was built at, and two quads built together meet: from one Log to the next, a vertex
# moved by 2.2 mm at most, and two quads built together met within 2.5 mm, on Earth (a float step of 500 mm), in the
# flights before; a tenth of a float step leaves room.
KEPT_STEPS = 0.1
# Without this mod, two quads built at different moments step by up to 22.5 mm on Kerbin (a float step of 62.5 mm)
# and 289 mm on Earth (500 mm), in the flights before: above a tenth of a float step.
STOCK_STEPS = 0.1
# With this mod, cousins built in flight met within 0.674 mm on Kerbin and 2.137 mm on Earth, siblings within 0.783
# and 2.458 mm: no worse than the quads built together, with half as much again for room.
FIX_RATIO = 1.5


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "1,234" → 1234; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix", "rss-stock", "rss-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install.endswith("fix")

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))
    for line in ("Terrain warnings", "Terrain errors", "corrections refused"):
        checks.check("KSP.log: no %s" % line, log.get(line) == "0", detail=log.get(line, "not read"))

    flight = {r["what"]: r["value"] for r in tables.get("The flight", [[]])[0]}
    logs = tables.get("Logs", [[]])[0]
    count = first(flight.get("Logs"))
    checks.check("at least %d Logs" % LEAST_LOGS, count is not None and count >= LEAST_LOGS, detail=str(count))
    speed0 = first(logs[0]["speed (m/s)"]) if logs else None
    checks.check("the first Log on the launchpad, the craft held: under %g m/s" % PAD_MS,
                 speed0 is not None and speed0 < PAD_MS, detail="%s m/s" % speed0)
    fastest = first(flight.get("highest speed"))
    checks.check("the craft goes faster than %g m/s, the world moving every frame" % FAST_MS,
                 fastest is not None and fastest > FAST_MS, detail="%s m/s" % fastest)
    checks.check("the flight ends back on the ground or in the sea",
                 (flight.get("how it ended") or "").split(",")[0] in ENDINGS,
                 detail=flight.get("how it ended", "not read"))

    step = first(flight.get("float step there"))
    quads = tables.get("The quads (mm)", [[]])[0]

    def measure(start, column="largest"):
        """A cell of the row of the quads whose measure starts with start."""
        row = next((r for r in quads if r["measure"].startswith(start)), None)
        return None if row is None else first(row[column])

    flight_pairs = measure("the step between cousins, one at least", "pairs")
    checks.check("at least %d shared edges between cousins built in flight" % LEAST_PAIRS,
                 flight_pairs is not None and flight_pairs >= LEAST_PAIRS, detail=str(flight_pairs))
    kept = measure("the same quad, from one *Log* to the next, over 100 m/s")
    checks.check("over 100 m/s, each quad keeps its height: within %g float step" % KEPT_STEPS,
                 kept is not None and step and kept <= KEPT_STEPS * step, detail="%s mm (step %s mm)" % (kept, step))
    together = [measure("the step between siblings"), measure("the step between cousins both there")]
    checks.check("two quads built together meet: siblings and cousins of the opening within %g float step"
                 % KEPT_STEPS, None not in together and step and max(together) <= KEPT_STEPS * step,
                 detail="%s mm (step %s mm)" % (together, step))
    built = measure("the step between cousins, one at least")
    if not fixed:
        checks.check("two quads built at different moments step where they meet: by more than %g float step"
                     % STOCK_STEPS, built is not None and step and built > STOCK_STEPS * step,
                     detail="%s mm (step %s mm)" % (built, step))
    else:
        checks.check("two quads built at different moments meet no worse than two built together: within %g times"
                     % FIX_RATIO, built is not None and None not in together and built <= FIX_RATIO * max(together),
                     fix=True, detail="%s mm, against %s mm" % (built, max(together) if None not in together else None))
    checks.exit()


if __name__ == "__main__":
    main()
