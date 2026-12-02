"""What the test scripts of ksp-auto-tests share, for the three steps of a test: play, extract, validate.

A test is played by a script that drives KSP through KSP-Util-MCPServer and writes its raw log on stdout; an
extraction script reads that log (and local files, KSP.log among them) and writes Markdown: the tables as the page
shows them, then a section for the non-regression tests only; a validation script reads that Markdown alone and
gives one PASS or FAIL per claim, with an exit code. Python 3 alone, no package to install.

The raw log is made of lines of three kinds:

    ===== load 3 =====                                   a section: what follows belongs to it, until the next
    {"t": 12.4, "source": "list_vessels", "data": ...}   an entry: what one MCP call answered or a file held, JSON
    anything else                                        text for the human reading it, ignored by parse_log

A script under ksp-auto-tests imports this module from the root of ksp-auto-tests, for instance, three folders up:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    import ksptest

Only the tools KSP-Util-MCPServer and the KSP Diags offer for it are called: never get_member, set_member,
call_method or sample_members, which are for exploring (a name inside KSP changes from one version to the next).
"""
import argparse
import gzip
import json
import os
import re
import sys
import time
import urllib.request

PORT = 8770
SECTION = "====="

_url = None
_start = time.time()

# The names of parts follow the language of the game, accents included, whatever the console is set to; lines end
# with LF on every system, the raw log and the Markdown alike.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")


# --- Playing: KSP-Util-MCPServer ---------------------------------------------------------------------------------

def connect(port=PORT):
    """Sets the port of KSP-Util-MCPServer the calls go to."""
    global _url
    _url = "http://127.0.0.1:%d/mcp/" % port


def call(name, timeout=900, **args):
    """Calls one tool of KSP-Util-MCPServer and returns its answer, decoded from JSON when it is JSON; raises when
    the tool answers an error. Nothing goes to the raw log: see read() for what the test reads."""
    if _url is None:
        connect()
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": name, "arguments": args}}).encode()
    request = urllib.request.Request(_url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        result = json.loads(response.read())["result"]
    text = result["content"][0].get("text", "") if result["content"] else ""
    if result.get("isError"):
        raise RuntimeError(name + ": " + text)
    try:
        answer = json.loads(text)
    except ValueError:
        return text
    # The tools another mod adds (the KSP Diags) answer inside "returned".
    if isinstance(answer, dict) and list(answer) == ["returned"]:
        return answer["returned"]
    return answer


def read(name, **args):
    """Calls one tool, as call() does, and writes its answer to the raw log: what the test reads in the game."""
    answer = call(name, **args)
    entry(name, answer, args)
    return answer


def wait(seconds):
    """Lets the game run that many seconds of real time."""
    if seconds > 0:
        call("wait", seconds=seconds)


def open_game(folder):
    """Opens the sandbox game at the space centre when KSP is at the main menu: KSP-Util-MCPServer loads a save
    from the space centre or in flight only, as a player does."""
    if call("get_state")["scene"] == "MAINMENU":
        call("open_game", folder=folder)


def wait_for_rest(speed=0.005, hold=5, least=15, most=120, ids=None):
    """Waits until every loaded vessel (or those of ids) moves slower than speed (m/s, its srfSpeed in
    list_vessels: what a player sees as lying still) at every reading for hold seconds in a row, read once a second,
    and least seconds have passed. Writes the last reading to the raw log and returns the seconds it took; raises
    when they still move after most seconds."""
    start, still = time.time(), 0
    while True:
        wait(1)
        vessels = [v for v in call("list_vessels") if v["loaded"] and (ids is None or v["id"] in ids)]
        fastest = max([v["srfSpeed"] for v in vessels] or [0.0])
        still = still + 1 if fastest < speed else 0
        seconds = time.time() - start
        if still >= hold and seconds >= least:
            entry("rest", {"seconds": round(seconds, 1), "vessels": vessels})
            return seconds
        if seconds > most:
            entry("rest", {"seconds": round(seconds, 1), "vessels": vessels, "timeout": True})
            raise RuntimeError("still moving after %d s (%.4f m/s)" % (most, fastest))


def arguments(description):
    """The arguments every test script takes: --folder (the sandbox game its saves were copied into), --port and
    --keep-running. The script adds its own to the parser it gets back."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--folder", required=True, help="the sandbox game under saves/ the saves were copied into")
    parser.add_argument("--port", type=int, default=PORT, help="the port of KSP-Util-MCPServer")
    parser.add_argument("--keep-running", action="store_true", help="leave KSP running at the end")
    return parser


def finish(options):
    """Ends a played test: quits KSP unless --keep-running was given."""
    section("end")
    if not options.keep_running:
        call("quit_game")


def save_game(folder, save):
    """Saves the game as save, then reads the save back from the disk, as the game wrote it: both go to the raw log
    (the reading as the entry "file": its path and its vessels, see saved_vessels)."""
    read("save_game", folder=folder, save=save)
    path = os.path.join(call("get_state")["kspFolder"], "saves", folder, save + ".sfs")
    entry("file", {"path": path, "vessels": saved_vessels(path)})


def saved_vessels(path):
    """The vessels of a save on the disk: name, situation (sit) and the names of their parts."""
    vessels, vessel, depth, label, node = [], None, 0, None, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text == "{":
                depth += 1
                if depth == 4:
                    # A node of the vessel opens: PART, ORBIT, ACTIONGROUPS...
                    node = label
            elif text == "}":
                depth -= 1
                if vessel is not None and depth == 2:
                    vessels.append(vessel)
                    vessel = None
            elif " = " not in text:
                label = text
                if text == "VESSEL" and depth == 2:
                    vessel = {"parts": []}
            elif vessel is not None:
                key, value = text.split(" = ", 1)
                if depth == 3 and key in ("name", "sit"):
                    vessel[key] = value
                elif depth == 4 and node == "PART" and key == "name":
                    vessel["parts"].append(value)
    return vessels


# --- Playing: the raw log ----------------------------------------------------------------------------------------

def section(title):
    """Starts a section of the raw log."""
    print("%s %s %s" % (SECTION, title, SECTION), flush=True)


def entry(source, data, args=None):
    """Writes one entry to the raw log: where it comes from (a tool, a file, a step of the script), the seconds since
    the script started, and the data, JSON on one line."""
    line = {"t": round(time.time() - _start, 1), "source": source}
    if args:
        line["args"] = args
    line["data"] = data
    print(json.dumps(line, ensure_ascii=False, sort_keys=False), flush=True)


def note(*parts):
    """Writes a line for the human reading the raw log, timed; parse_log ignores it."""
    print(time.strftime("%H:%M:%S"), *parts, flush=True)


# --- Extracting: reading the raw log, writing Markdown ------------------------------------------------------------

def parse_log(path):
    """Reads a raw log: a list of (title, entries), entries being the decoded JSON lines, in order. The entries
    before the first section go under the title None."""
    sections = [(None, [])]
    pattern = re.compile(r"^%s (.*) %s$" % (SECTION, SECTION))
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\r\n")
            match = pattern.match(line)
            if match:
                sections.append((match.group(1), []))
            elif line.startswith("{"):
                try:
                    sections[-1][1].append(json.loads(line))
                except ValueError:
                    pass
    return sections


def log_lines(path, pattern):
    """The lines of a KSP.log (plain or .gz) that match a regular expression, without their end of line."""
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8", errors="replace") as f:
        return [line.rstrip("\r\n") for line in f if re.search(pattern, line)]


def table(headers, rows):
    """A Markdown table, as the pages write them: the header row, |---|, then one row per list of cells."""
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def signed_mm(value):
    """A length in millimetres as the pages write it: sign, thousands separated by a comma, one decimal."""
    return "none" if value is None else format(value, "+,.1f")


# --- Validating: reading the Markdown, PASS or FAIL ----------------------------------------------------------------

def read_tables(text):
    """The Markdown tables of a text, under the title of their section: {title: [table, ...]}, each table a list of
    dicts keyed by the header, cells as text."""
    tables, title, rows = {}, None, None
    for line in text.splitlines() + [""]:
        if line.startswith("#"):
            title = line.lstrip("#").strip()
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if rows is None:
                rows = [cells]
            elif not all(re.match(r"^-+$", c) for c in cells):
                rows.append(cells)
            continue
        if rows:
            tables.setdefault(title, []).append([dict(zip(rows[0], r)) for r in rows[1:]])
        rows = None
    return tables


def number(cell):
    """A number from a cell of a table: "+1,343.4" → 1343.4; None when the cell holds none."""
    try:
        return float(cell.replace(",", ""))
    except (ValueError, AttributeError):
        return None


class Checks:
    """The claims of a page, one PASS or FAIL each. fix=True marks what the mod promises, printed "(fix)": without
    the mod, only those may fail; any other that fails means the protocol is broken."""

    def __init__(self):
        self.failed = 0

    def check(self, claim, ok, fix=False, detail=""):
        self.failed += 0 if ok else 1
        print("%s %s%s%s" % ("PASS" if ok else "FAIL", "(fix) " if fix else "", claim,
                             " — " + detail if detail else ""), flush=True)
        return ok

    def exit(self):
        """Exits with 0 when every claim passed, 1 otherwise."""
        print("%d claim(s) failed" % self.failed if self.failed else "every claim passed", flush=True)
        sys.exit(1 if self.failed else 0)
