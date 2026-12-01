"""Plays "A lone wheel lying on its side": whether a TR-2L wheel lying alone on the ground comes to rest.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with KSP-Util-MCPServer, KSP Diag - Suspension and KSP Diag -
Landed Vessel installed, unzip the save into a sandbox game, wait for the main menu, then run:

    python run-lone-wheel-rest.py --folder <your sandbox game> --save lone-parts-runway --out <a folder>

It does what the page asks a player to do, in the same order, --trials times for each wheel of the save: load the
save, switch to the wheel ([ and ] do it by hand), show the graph of KSP Diag - Suspension, let the game run for
--settle seconds, record KSP Diag - Suspension (its button Record CSV) for --seconds seconds, take a screenshot, and
read KSP Diag - Landed Vessel: how far the wheel ended from where the save put it (Moved) and the highest it went
above it (Highest). From the recording, one line per physics step, it prints the wheel's top speed over the ground
(speed_mm_s), its top vertical speed (vertical_m_s), the range of its suspension's compression and the share of the
steps its tyre touches the ground (is_grounded). Everything goes to --out: lines.json, the CSV files, the
screenshots. It never saves the game, and never quits KSP.
"""
import argparse
import csv
import json
import os
import shutil
import time
import urllib.request

URL = None
WHEEL_PART = "wheelMed"


def call(name, **args):
    """Calls one tool of KSP-Util-MCPServer and returns its answer, decoded from JSON when it is JSON."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": name, "arguments": args}}).encode()
    request = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=900) as response:
        result = json.loads(response.read())["result"]
    text = result["content"][0].get("text", "") if result["content"] else ""
    if result.get("isError"):
        raise RuntimeError(name + ": " + text)
    try:
        return json.loads(text)
    except ValueError:
        return text


def log(*parts):
    print(time.strftime("%H:%M:%S"), *parts, flush=True)


def number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def summary(path):
    """Sums up a recording of a single wheel: one row per physics step."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f)]
    if not rows:
        return {}
    compression = [number(r["compression"]) for r in rows if r["is_grounded"] in ("1", "True", "true")]
    return dict(
        steps=len(rows),
        max_speed_mm_s=round(max(number(r["speed_mm_s"]) or 0 for r in rows), 1),
        max_vertical_mm_s=round(max(abs(number(r["vertical_m_s"]) or 0) for r in rows) * 1000, 1),
        last_speed_mm_s=round(number(rows[-1]["speed_mm_s"]) or 0, 1),
        share_tyre_grounded=round(len(compression) / len(rows), 3),
        compression=[round(min(compression), 3), round(max(compression), 3)] if compression else None)


def wheels():
    """The wheels of the save lying alone: the loaded vessels named after a TR-2L, but the active one."""
    found = []
    for vessel in call("list_vessels"):
        if vessel["loaded"] and not vessel["active"] and "TR-2L" in vessel["name"]:
            found.append(vessel["id"])
    return sorted(found)


def trial(options, wheel, n, out):
    log("loading", options.save)
    call("load_save", folder=options.folder, save=options.save)
    call("switch_vessel", vessel=wheel)
    call("suspension_show_window", visible=False)
    call("suspension_show_graph", visible=True, seconds=10, x=20, y=300)
    call("set_camera", distance=4, pitch=10)
    call("wait", seconds=options.settle)
    call("suspension_record_start")
    try:
        call("wait", seconds=options.seconds)
    finally:
        path = call("suspension_record_stop")["returned"]["csv"]
    name = "%s-wheel%d-trial%d" % (options.save, n[0], n[1])
    shot = os.path.abspath(os.path.join(out, name + ".png"))
    call("screenshot", path=shot)
    landed = call("landedvessel_read")["returned"]
    line = landed["live"]
    result = dict(save=options.save, wheel=wheel, trial=n[1], csv=os.path.basename(path),
                  moved_mm=line.get("MovedMm"), highest_mm=line.get("HighestMm"), **summary(path))
    shutil.copy(path, os.path.join(out, name + ".csv"))
    log(json.dumps(result))
    return result


def main():
    global URL
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--folder", required=True, help="the sandbox game under saves/ the save was unzipped into")
    parser.add_argument("--save", required=True, help="the save, without .sfs")
    parser.add_argument("--trials", type=int, default=3, help="loads for each wheel")
    parser.add_argument("--settle", type=float, default=15, help="seconds the game runs before the recording")
    parser.add_argument("--seconds", type=float, default=30, help="seconds recorded")
    parser.add_argument("--out", default="out", help="where lines.json, the CSV files and the screenshots go")
    parser.add_argument("--port", type=int, default=8770, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    URL = "http://127.0.0.1:%d/mcp/" % options.port
    os.makedirs(options.out, exist_ok=True)

    log("opening", options.folder)
    call("open_game", folder=options.folder)
    call("load_save", folder=options.folder, save=options.save)
    ids = wheels()
    log("wheels:", ", ".join(ids))
    results = []
    for w, wheel in enumerate(ids, 1):
        for t in range(1, options.trials + 1):
            results.append(trial(options, wheel, (w, t), options.out))
    with open(os.path.join(options.out, "lines.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
