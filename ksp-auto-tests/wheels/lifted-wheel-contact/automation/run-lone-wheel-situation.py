"""Plays "A lone wheel resting on the Mun": the situation the tracking station gives the parts left alone.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with KSP-Util-MCPServer installed, unzip the save into a sandbox
game, wait for the main menu, then run:

    python run-lone-wheel-situation.py --ksp <your KSP folder> --folder <your sandbox game> --save lone-parts-mun
        --skip "Base Mu Grue" "Camion Mu"

It does what the page asks a player to do, in the same order: open the game, load the save, let it run for --rest
seconds, and go to the tracking station, which saves the game as its button does. The tracking station lists each
vessel with the situation of that save: the script reads it there, in persistent.sfs (sit, and landed beside it),
for each vessel loaded around the one being flown, but those named by --skip. It prints each one, and writes them to
situations.json in --out. It never quits KSP.
"""
import argparse
import json
import os
import time
import urllib.request

URL = None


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


def read_save(path):
    """The sit and landed values of each vessel of a save, by its pid: what the tracking station lists."""
    found = {}
    pid = sit = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text == "VESSEL":
                pid = sit = None
            elif text.startswith("pid = ") and pid is None:
                pid = text[6:]
            elif text.startswith("sit = ") and sit is None:
                sit = text[6:]
            elif text.startswith("landed = ") and pid is not None and pid not in found:
                found[pid] = (sit, text[9:])
    return found


def main():
    global URL
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ksp", required=True, help="the KSP folder, which holds saves/")
    parser.add_argument("--folder", required=True, help="the sandbox game under saves/ the save was unzipped into")
    parser.add_argument("--save", required=True, help="the save, without .sfs")
    parser.add_argument("--skip", nargs="*", default=[], help="crafts that are not parts left alone")
    parser.add_argument("--rest", type=float, default=30, help="seconds the game runs after the loading")
    parser.add_argument("--out", default="out", help="where situations.json goes")
    parser.add_argument("--port", type=int, default=8770, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    URL = "http://127.0.0.1:%d/mcp/" % options.port
    os.makedirs(options.out, exist_ok=True)

    log("opening", options.folder)
    call("open_game", folder=options.folder)
    log("loading", options.save)
    call("load_save", folder=options.folder, save=options.save)
    parts = [v for v in call("list_vessels")
             if v["loaded"] and not v["active"] and v["name"] not in options.skip]
    log("parts left alone:", ", ".join(v["name"] for v in parts))
    log("waiting %g s" % options.rest)
    call("wait", seconds=options.rest)
    log("going to the tracking station")
    call("go_to_scene", scene="TRACKSTATION")
    saved = read_save(os.path.join(options.ksp, "saves", options.folder, "persistent.sfs"))
    rows = []
    for vessel in parts:
        sit, landed = saved.get(vessel["id"].replace("-", ""), ("gone", None))
        rows.append(dict(part=vessel["name"], id=vessel["id"], sit=sit, landed=landed))
        log("%-45s sit = %s, landed = %s" % (vessel["name"], sit, landed))
    with open(os.path.join(options.out, "situations.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
