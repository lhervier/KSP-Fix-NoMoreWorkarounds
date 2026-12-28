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

It also sets up the install the tests are played in, the one of the environment variable KSPDIR: the mods of a
mods.txt, the settings.cfg of the tests, a sandbox game and its saves; and it starts and quits KSP there.
"""
import argparse
import atexit
import gzip
import json
import math
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile

PORT = 8770
SECTION = "====="
HERE = os.path.dirname(os.path.abspath(__file__))
# The settings.cfg every test is played with: terrain detail High above all (the terrain's detail shapes the ground's
# collider, and a save made at one detail and loaded at another puts its vessel on a ground a little off), windowed
# at 1280 x 720 (the clicks of the scripts), in English.
SETTINGS = os.path.join(HERE, "settings.cfg")
EXECUTABLES = ["KSP_x64.exe", "KSP.x86_64", os.path.join("KSP.app", "Contents", "MacOS", "KSP")]

_url = None
# The played test begun and not finished yet: (its options, the folder of its KSP). See begin and finish.
_unfinished = None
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
    """Waits until every loaded vessel (or those of ids) moves slower than speed (m/s) at every reading for hold
    seconds in a row, read once a second, and least seconds have passed. Writes the last reading to the raw log and
    returns the seconds it took; raises when they still move after most seconds.

    The speed of a vessel is how far it went since the reading before, in the frame of its body (surfacePosition in
    list_vessels), over the time between them: a vessel whose position does not change lies still. Not its srfSpeed:
    a craft lying still on the Earth of Real Solar System reads up to 8 mm/s there, its position fixed to the
    millimetre (2026-12-05). srfSpeed serves only with a KSP-Util-MCPServer that does not give surfacePosition."""
    start, still, last = time.time(), 0, None
    while True:
        wait(1)
        now = time.time()
        vessels = [v for v in call("list_vessels") if v["loaded"] and (ids is None or v["id"] in ids)]
        here = {v["id"]: v.get("surfacePosition") for v in vessels}
        if all(here.values()):
            # A vessel not read the time before has no speed yet (None): not still.
            speeds = {i: (math.dist([p[k] for k in "xyz"], [last[1][i][k] for k in "xyz"]) / (now - last[0])
                          if last and last[1].get(i) else None) for i, p in here.items()}
            last = (now, here)
        else:
            speeds = {v["id"]: v["srfSpeed"] for v in vessels}
        fastest = max([math.inf if s is None else s for s in speeds.values()] or [0.0])
        still = still + 1 if fastest < speed else 0
        seconds = now - start
        if still >= hold and seconds >= least:
            entry("rest", {"seconds": round(seconds, 1), "vessels": vessels, "speeds": speeds})
            return seconds
        if seconds > most:
            entry("rest", {"seconds": round(seconds, 1), "vessels": vessels, "speeds": speeds, "timeout": True})
            raise RuntimeError("still moving after %d s (%.4f m/s)" % (most, fastest))


def arguments(description, folder=None):
    """The arguments every test script takes: --folder (the sandbox game its saves were copied into; folder, when
    given, is its default), --port, --keep-running and --log. The script adds its own to the parser it gets back."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--folder", required=folder is None, default=folder,
                        help="the sandbox game under saves/ the saves were copied into" +
                             (" (default: %s)" % folder if folder else ""))
    parser.add_argument("--port", type=int, default=PORT, help="the port of KSP-Util-MCPServer")
    parser.add_argument("--keep-running", action="store_true", help="leave KSP running at the end")
    parser.add_argument("--log", help="copy KSP.log there at the end, once KSP has quit (gzipped if it ends in .gz)")
    return parser


def begin(options):
    """Starts a played test: connects to KSP-Util-MCPServer, and first starts KSP from KSPDIR when none answers.
    Returns the folder of the KSP that answers; stops when it is not KSPDIR (when KSPDIR is set): the player's own
    game may answer too."""
    connect(options.port)
    if not answering():
        start_ksp(ksp_folder())
    running = call("get_state")["kspFolder"]
    wanted = os.environ.get("KSPDIR")
    if wanted and os.path.normcase(os.path.abspath(running)) != os.path.normcase(os.path.abspath(wanted)):
        raise SystemExit("the KSP that answers runs from %s, not from KSPDIR (%s)" % (running, wanted))
    # From here on the KSP is the test's own: whatever stops the script before finish, an error included, still
    # quits it and copies its log, as finish would. Otherwise the next run of a campaign plays in it, and putting the
    # install back refuses a running KSP.
    global _unfinished
    if _unfinished is None:
        atexit.register(_finish_on_exit)
    _unfinished = (options, running)
    hide_diag_windows()
    return running


def _finish_on_exit():
    """At the exit of a script that began a played test and did not finish it: quits KSP unless --keep-running was
    given, then copies KSP.log when --log was given. Each step goes on when the one before fails: KSP may have died."""
    global _unfinished
    if _unfinished is None:
        return
    options, ksp = _unfinished
    _unfinished = None
    say("the run stopped before its end: KSP is quit and its log copied all the same")
    if not getattr(options, "keep_running", False):
        try:
            if ksp_running():
                quit_ksp()
        except BaseException as e:
            say("could not quit KSP: %s" % e)
    if getattr(options, "log", None):
        try:
            copy_log(ksp, options.log)
        except BaseException as e:
            say("could not copy KSP.log: %s" % e)


def tools():
    """The names of the tools KSP-Util-MCPServer offers, those of the KSP Diags installed among them."""
    if _url is None:
        connect()
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).encode()
    request = urllib.request.Request(_url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return [tool["name"] for tool in json.loads(response.read())["result"]["tools"]]


def hide_diag_windows():
    """Hides the window of every KSP Diag installed: they lie over the scene, and take the clicks of a script that
    sets parts down. A Diag measures and records just as well hidden."""
    for name in tools():
        if name.endswith("_show_window"):
            call(name, visible=False)


def finish(options):
    """Ends a played test: quits KSP unless --keep-running was given, then copies KSP.log when --log was given."""
    global _unfinished
    _unfinished = None
    section("end")
    ksp = call("get_state")["kspFolder"]
    if not options.keep_running:
        quit_ksp()
    if options.log:
        copy_log(ksp, options.log)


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


# --- Setting up: KSPDIR, KSP started and quit -------------------------------------------------------------------

def say(*parts):
    """Writes a line for the human running a script, on stderr: stdout is the raw log of a played test."""
    print(*parts, file=sys.stderr, flush=True)


def ksp_folder(path=None):
    """The KSP install the tests are set up and played in: path, or the environment variable KSPDIR."""
    path = path or os.environ.get("KSPDIR")
    if not path:
        raise SystemExit("KSPDIR is not set: point it at the KSP install the tests may change")
    if not any(os.path.isfile(os.path.join(path, name)) for name in EXECUTABLES):
        raise SystemExit("no KSP executable in %s (KSPDIR)" % path)
    return os.path.abspath(path)


def ksp_running():
    """Tells whether a KSP process runs on this computer, from whatever folder."""
    if os.name == "nt":
        # Bytes, not text: a localized tasklist writes in the OEM code page.
        out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq KSP_x64.exe"], capture_output=True,
                             creationflags=subprocess.CREATE_NO_WINDOW).stdout
        return b"KSP_x64.exe" in out
    return subprocess.run(["pgrep", "-f", "KSP.x86_64|KSP.app/Contents/MacOS/KSP"],
                          capture_output=True).returncode == 0


def answering():
    """Tells whether KSP-Util-MCPServer answers."""
    try:
        call("get_state", timeout=5)
        return True
    except Exception:
        return False


_process = None


def window_arguments(ksp):
    """The command line that gives KSP the window size of its settings.cfg: Unity takes the size of the last session
    from the registry otherwise, whatever settings.cfg says. Empty when settings.cfg names no size."""
    values = read_settings(ksp, ["SCREEN_RESOLUTION_WIDTH", "SCREEN_RESOLUTION_HEIGHT", "FULLSCREEN"])
    if values["SCREEN_RESOLUTION_WIDTH"] is None or values["SCREEN_RESOLUTION_HEIGHT"] is None:
        return []
    fullscreen = "1" if (values["FULLSCREEN"] or "").lower() == "true" else "0"
    return ["-screen-width", values["SCREEN_RESOLUTION_WIDTH"], "-screen-height", values["SCREEN_RESOLUTION_HEIGHT"],
            "-screen-fullscreen", fullscreen]


def start_ksp(ksp, timeout=540):
    """Starts KSP from ksp, in the window its settings.cfg asks for, and waits until it stands at its main menu,
    KSP-Util-MCPServer answering. Stops when a KSP already runs, from whatever folder: the player's own game is not
    for the tests."""
    global _process
    if ksp_running():
        raise SystemExit("a KSP is already running: quit it first")
    executable = [os.path.join(ksp, n) for n in EXECUTABLES if os.path.isfile(os.path.join(ksp, n))][0]
    window = window_arguments(ksp)
    say("starting KSP from %s%s" % (ksp, " (%s)" % " ".join(window) if window else ""))
    options = {"cwd": ksp, "stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if os.name == "nt":
        options["creationflags"] = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        options["start_new_session"] = True
    _process = subprocess.Popen([executable] + window, **options)
    began = time.time()
    while time.time() - began < timeout:
        time.sleep(5)
        if _process.poll() is not None:
            raise SystemExit("KSP ended %.0f s after starting" % (time.time() - began))
        try:
            # The scene is named as soon as KSP asks for it: a main menu left before it has loaded breaks the game
            # for the session.
            state = call("get_state", timeout=5)
            if state.get("scene") == "MAINMENU" and not state.get("loading"):
                say("KSP at its main menu after %.0f s" % (time.time() - began))
                return
        except Exception:
            pass
    raise SystemExit("no main menu after %.0f s; KSP is still running" % timeout)


def quit_ksp(timeout=120):
    """Quits KSP as a player does (quit_game: it writes settings.cfg and the end of its log), and waits until it has
    ended. A KSP this script started is killed if it is still there after timeout seconds."""
    call("quit_game", timeout=30)
    began = time.time()
    while ksp_running():
        if time.time() - began > timeout:
            if _process is not None and _process.poll() is None:
                _process.kill()
                say("KSP killed, still running %.0f s after quit_game" % timeout)
                return
            raise SystemExit("KSP still running %.0f s after quit_game" % timeout)
        time.sleep(1)
    say("KSP ended after %.0f s" % (time.time() - began))


def copy_log(ksp, path):
    """Copies the KSP.log of ksp to path, gzipped when path ends with .gz."""
    source = os.path.join(ksp, "KSP.log")
    if path.endswith(".gz"):
        with open(source, "rb") as f, gzip.open(path, "wb") as out:
            shutil.copyfileobj(f, out)
    else:
        shutil.copyfile(source, path)


# --- Setting up: confirmation, settings, game, saves ---------------------------------------------------------------

def setup_arguments(description):
    """The arguments every setup script takes: --yes, --no-install, --from-github, --ckan, --pages. The script adds its
    own to the parser it gets back."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--yes", action="store_true", help="change the install of KSPDIR without asking first")
    parser.add_argument("--no-install", action="store_true",
                        help="install no mod, only check that GameData holds ours as the mods.txt lists them")
    parser.add_argument("--from-github", action="store_true",
                        help="take our mods from their GitHub release even when their clone lies next to this one")
    parser.add_argument("--ckan", help="the CKAN command line (default: ckan, found in PATH)")
    parser.add_argument("--pages", nargs="+", metavar="PAGE/INSTALL",
                        help="a _setup: the pages to be played, each on its install (run-all.py gives them); a step "
                             "that makes saves none of them loads is skipped (default: every step)")
    return parser


def confirm(ksp, lines, yes):
    """Tells what a setup is about to change in ksp, and asks before going on, unless yes."""
    say("KSPDIR = %s" % ksp)
    say("This install is about to be changed: its mods, its settings.cfg, a game under saves/.")
    say("At your own risk: a clean stock install, kept for the tests, is best.")
    for line in lines:
        say("  " + line)
    if yes:
        return
    if not sys.stdin.isatty():
        raise SystemExit("no console to ask on: --yes changes the install without asking")
    try:
        answer = input("Go on? [y/N] ")
    except EOFError:  # NUL passes for a console on Windows
        raise SystemExit("no console to ask on: --yes changes the install without asking")
    if answer.strip().lower() not in ("y", "yes"):
        raise SystemExit("nothing changed")


def put_settings(ksp):
    """Writes the settings.cfg of the tests over the one of ksp, KSP closed (it writes its own back as it quits). The
    first time, the install's own is kept aside as settings.cfg.before-tests."""
    if ksp_running():
        raise SystemExit("quit KSP first: it writes settings.cfg back as it quits")
    target = os.path.join(ksp, "settings.cfg")
    kept = target + ".before-tests"
    if os.path.isfile(target) and not os.path.exists(kept):
        shutil.copyfile(target, kept)
        say("settings.cfg of the install kept as %s" % kept)
    shutil.copyfile(SETTINGS, target)
    say("settings.cfg of the tests written")


_SETTING = re.compile(r"^(\w+)(\s*=\s*)(.*?)(\s*)$")


def read_settings(ksp, keys):
    """{key: value} of the top-level lines of the settings.cfg of ksp, as text; None for a key it lacks."""
    found = dict.fromkeys(keys)
    path = os.path.join(ksp, "settings.cfg")
    if os.path.isfile(path):
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                match = _SETTING.match(line.rstrip("\r\n"))
                if match and match.group(1) in found and found[match.group(1)] is None:
                    found[match.group(1)] = match.group(3)
    return found


def set_settings(ksp, values):
    """Sets top-level lines of the settings.cfg of ksp, KSP closed: {key: value}, each key already there. Every other
    line is left as it is. Stops when a key is not found."""
    if not values:
        return
    if ksp_running():
        raise SystemExit("quit KSP first: it writes settings.cfg back as it quits")
    path = os.path.join(ksp, "settings.cfg")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    left = dict(values)
    for i, line in enumerate(lines):
        match = _SETTING.match(line.rstrip("\r\n"))
        if match and match.group(1) in left:
            end = line[len(line.rstrip("\r\n")):]
            lines[i] = match.group(1) + match.group(2) + str(left.pop(match.group(1))) + match.group(4) + end
    if left:
        raise SystemExit("settings.cfg holds no %s" % ", ".join(sorted(left)))
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.writelines(lines)
    say("settings.cfg: %s" % ", ".join("%s = %s" % kv for kv in values.items()))


def read_save(path):
    """The bytes of a save: a .sfs, or the one .sfs a .sfs.zip holds."""
    if not path.endswith(".zip"):
        with open(path, "rb") as f:
            return f.read()
    with zipfile.ZipFile(path) as z:
        return z.read([n for n in z.namelist() if n.endswith(".sfs")][0])


def make_game(ksp, folder, persistent, again=False):
    """Creates the game folder under saves/ of ksp when it holds no game yet, its persistent.sfs taken from a sandbox
    save (a .sfs, or a .sfs.zip holding one) and titled after the folder. With again, writes persistent.sfs anew even
    when the game is there."""
    path = os.path.join(ksp, "saves", folder, "persistent.sfs")
    if os.path.exists(path) and not again:
        say("game %s already there" % folder)
        return
    text = read_save(persistent).decode("utf-8")
    if not re.search(r"^\s*Mode = SANDBOX\s*$", text, re.M):
        raise SystemExit("%s is not a sandbox save" % persistent)
    text = re.sub(r"^(\s*Title = ).*$", lambda m: m.group(1) + folder + " (SANDBOX)", text, count=1, flags=re.M)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    say("game %s %s" % (folder, "written anew" if again else "created"))


def put_craft(ksp, folder, path):
    """Copies a .craft into Ships/VAB of the game folder, under its own name."""
    target = os.path.join(ksp, "saves", folder, "Ships", "VAB")
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(path, os.path.join(target, os.path.basename(path)))
    say("craft %s put into %s" % (os.path.basename(path), folder))


def put_save(ksp, folder, path, name=None):
    """Copies a save (a .sfs, or a .sfs.zip holding one) into the game folder, as name.sfs (by default its own)."""
    name = name or os.path.basename(path).split(".sfs")[0]
    with open(os.path.join(ksp, "saves", folder, name + ".sfs"), "wb") as f:
        f.write(read_save(path))
    say("save %s put into %s" % (name, folder))


# --- Setting up: the mods of a mods.txt ----------------------------------------------------------------------------
#
# A mods.txt lists the mods of one install, one per line; # starts a comment:
#
#     ckan    <CKAN identifier>     <version as CKAN writes it, its epoch included: 1:1.41.1>, or latest
#     github  <owner>/<repository>  <tag of its release>
#     include <another mods.txt, relative to this one>
#
# A ckan mod at latest is the latest version CKAN offers the day the install is set up: a mod the tests check this
# mod against, rather than one they need at a given version; the page tells the version it ran with, from KSP.log
# (log_versions).
#
# A github mod is one of ours: built from its clone when the clone lies next to the clone of No More Workarounds
# (by its build.bat, KSPDIR pointing at the install), taken from its GitHub release otherwise. Its folder in
# GameData is the name of its repository without dashes (KSP-Diag-LandedVessel: KSPDiagLandedVessel).

def read_mods(path):
    """The mods of a mods.txt, includes followed: dicts with source, id and version; a mod listed twice keeps its
    last line."""
    mods = []
    with open(path, encoding="utf-8") as f:
        for count, line in enumerate(f, 1):
            words = line.split("#", 1)[0].split()
            if not words:
                continue
            if words[0] == "include" and len(words) == 2:
                mods += read_mods(os.path.join(os.path.dirname(path), words[1]))
            elif words[0] in ("ckan", "github") and len(words) == 3:
                mods.append({"source": words[0], "id": words[1], "version": words[2]})
            else:
                raise SystemExit("%s:%d: not a mod line: %s" % (path, count, line.strip()))
    kept = {}
    for mod in mods:
        kept.pop((mod["source"], mod["id"]), None)
        kept[(mod["source"], mod["id"])] = mod
    return list(kept.values())


def gamedata_name(mod):
    """The folder of one of our mods in GameData: its repository's name without dashes."""
    return mod["id"].split("/")[-1].replace("-", "")


def clone_of(mod, from_github=False):
    """The clone of one of our mods next to the clone of No More Workarounds; None when there is none, or with
    from_github."""
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), mod["id"].split("/")[-1])
    return None if from_github or not os.path.exists(os.path.join(path, ".git")) else path


def provenance(mod, from_github=False):
    """Where a mod comes from, for the human: CKAN, a GitHub release, or a clone with its commit, and whether it
    holds changes not committed."""
    if mod["source"] == "ckan":
        return "%s %s: CKAN" % (mod["id"], "at its latest version" if mod["version"] == LATEST else mod["version"])
    clone = clone_of(mod, from_github)
    if clone is None:
        return "%s: release %s, GitHub" % (gamedata_name(mod), mod["version"])
    commit = subprocess.run(["git", "-C", clone, "rev-parse", "--short", "HEAD"], capture_output=True,
                            text=True).stdout.strip()
    changes = subprocess.run(["git", "-C", clone, "status", "--porcelain"], capture_output=True, text=True).stdout
    return "%s: built from %s, commit %s%s (the list asks for release %s)" % (
        gamedata_name(mod), clone, commit, ", WITH CHANGES NOT COMMITTED" if changes.strip() else "",
        mod["version"])


def remove_entry(path):
    """Removes a file or a folder of GameData; of a link or a junction (gamedata.py makes them), the link alone,
    never what it points to."""
    try:
        reparse = bool(os.lstat(path).st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    except (OSError, AttributeError):  # missing, or not Windows
        reparse = False
    if reparse or os.path.islink(path):
        if os.path.isdir(path):
            os.rmdir(path)
        else:
            os.unlink(path)
    elif os.path.isdir(path):
        shutil.rmtree(path)
    elif os.path.exists(path):
        os.remove(path)


# The questions a mod asks at the first start of KSP, answered before it: a dialog would stop the start of a test.
# KSP Community Fixes asks whether to keep a cache of the PNG textures (faster loads, disk space): no, so that no run
# loads what an earlier one left.
ANSWERS = {os.path.join("KSPCommunityFixes", "PluginData", "PNGTextureCache.cfg"):
           "userOptInChoiceDone = True\ntextureCacheEnabled = False\n"}

# The folders of GameData a clean install holds: the game's own (Retooled: what KSP Retooled's patch adds).
GAME_FOLDERS = {"Squad", "SquadExpansion", "Retooled"}


def keep_aside(path):
    """Moves path aside as <path>.before-tests, unless an earlier run already kept the install's own there (then
    path, written by the tests, is simply removed). Returns whether anything was there."""
    kept = path + ".before-tests"
    if not os.path.exists(path):
        return False
    if os.path.exists(kept):
        os.remove(path)
    else:
        os.replace(path, kept)
    return True


def put_back(path):
    """Gives path back the file keep_aside or put_settings kept as <path>.before-tests."""
    kept = path + ".before-tests"
    if os.path.exists(kept):
        os.replace(kept, path)
        say("%s given back" % path)


def clean_install(ksp):
    """Makes ksp a clean install, KSP closed: GameData holds the game's own folders alone, and CKAN knows of no mod
    (its registry kept aside as registry.json.before-tests: a registry that names a mod GameData no longer holds
    makes CKAN skip it as installed). Links and junctions are removed, never what they point to."""
    if ksp_running():
        raise SystemExit("quit KSP first: GameData is not changed under a running KSP")
    gamedata = os.path.join(ksp, "GameData")
    removed = []
    for name in sorted(os.listdir(gamedata)):
        if name not in GAME_FOLDERS:
            remove_entry(os.path.join(gamedata, name))
            removed.append(name)
    say("GameData cleaned: %s" % (", ".join(removed) if removed else "nothing to remove"))
    if keep_aside(os.path.join(ksp, "CKAN", "registry.json")):
        say("CKAN's registry put aside")


def restore_install(ksp):
    """Undoes what the tests changed outside saves/, KSP closed: GameData cleaned (clean_install), CKAN's registry
    and settings.cfg given back as they were before the first test. Puts no mod back: what the install held before
    is the owner's to put back."""
    clean_install(ksp)
    put_back(os.path.join(ksp, "CKAN", "registry.json"))
    put_back(os.path.join(ksp, "settings.cfg"))


def install_mods(ksp, mods, ours, from_github=False, ckan=None, listed_by_ckan=()):
    """Puts the mods of a mods.txt into GameData of ksp, KSP closed: those of CKAN by its command line, ours from
    their clone or their release; takes out each of ours (ours: every github mod of the group's lists) the list
    leaves out, and by CKAN each mod CKAN installed that the group's lists name (listed_by_ckan: their CKAN
    identifiers) and this list leaves out or wants at another version: installs follow one another in the same
    GameData, and Kopernicus 252 of one would otherwise stay under another that wants 248. A mod at latest is installed
    at the latest version CKAN offers, or upgraded to it when CKAN installed it already."""
    if ksp_running():
        raise SystemExit("quit KSP first: mods are not changed under a running KSP")
    gamedata = os.path.join(ksp, "GameData")
    listed = {gamedata_name(m) for m in mods if m["source"] == "github"}
    for name in sorted({gamedata_name(m) for m in ours} - listed):
        if os.path.lexists(os.path.join(gamedata, name)):
            remove_entry(os.path.join(gamedata, name))
            say("%s taken out of GameData" % name)
    wanted = [m for m in mods if m["source"] == "ckan"]
    command = [ckan or shutil.which("ckan") or "ckan"]
    versions = {m["id"]: without_epoch(m["version"]) for m in wanted}
    installed = ckan_installed(command, ksp) if wanted or listed_by_ckan else {}
    stale = sorted(i for i in set(listed_by_ckan) if i in installed and versions.get(i) not in (LATEST, installed[i]))
    if stale:
        run_ckan(command + ["remove", "--headless", "--gamedir", ksp] + stale)
        say("taken out by CKAN: %s" % ", ".join("%s %s" % (i, installed[i]) for i in stale))
    if wanted:
        run_ckan(command + ["update", "--headless", "--gamedir", ksp])
        run_ckan(command + ["install", "--headless", "--no-recommends", "--gamedir", ksp] +
                 [m["id"] if m["version"] == LATEST else "%s=%s" % (m["id"], m["version"]) for m in wanted])
        upgraded = [m["id"] for m in wanted if m["version"] == LATEST and m["id"] in installed]
        if upgraded:
            run_ckan(command + ["upgrade", "--headless", "--no-recommends", "--gamedir", ksp] + upgraded)
    for mod in mods:
        if mod["source"] == "github":
            install_ours(ksp, mod, from_github)
    answer_questions(ksp)


def answer_questions(ksp):
    """Writes the answers of ANSWERS for the mods GameData holds that have not been answered yet."""
    for path, answer in ANSWERS.items():
        target = os.path.join(ksp, "GameData", path)
        mod = os.path.join(ksp, "GameData", path.split(os.sep)[0])
        if os.path.isdir(mod) and not os.path.exists(target):
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as f:
                f.write(answer)
            say("answered for %s: %s" % (path.split(os.sep)[0], answer.strip().replace("\n", ", ")))


# The version of a ckan line that asks for the latest version CKAN offers.
LATEST = "latest"


def without_epoch(version):
    """A CKAN version without its epoch: 2:release-1.12.1-252 → release-1.12.1-252."""
    return version.split(":", 1)[1] if re.match(r"^\d+:", version) else version


def ckan_installed(command, ksp):
    """The mods CKAN installed in ksp: {identifier: version without its epoch}. Those it only found there
    (autodetected, "A" in its list) are left out: it cannot take them out."""
    try:
        out = subprocess.run(command + ["list", "--porcelain", "--headless", "--gamedir", ksp],
                             capture_output=True, text=True, errors="replace")
    except OSError as e:
        raise SystemExit("could not run CKAN (%s): install it, or give its command line with --ckan" % e)
    if out.returncode != 0:
        raise SystemExit("CKAN failed to list the mods of %s (exit %d)" % (ksp, out.returncode))
    installed = {}
    for line in out.stdout.splitlines():
        words = line.split()
        if len(words) >= 3 and len(words[0]) == 1 and words[0] != "A":
            installed[words[1]] = without_epoch(words[2])
    return installed


def run_ckan(command):
    """Runs the CKAN command line; stops when it fails."""
    say("running " + subprocess.list2cmdline(command))
    try:
        code = subprocess.run(command).returncode
    except OSError as e:
        raise SystemExit("could not run CKAN (%s): install it, or give its command line with --ckan" % e)
    if code != 0:
        raise SystemExit("CKAN failed (exit %d)" % code)


def install_ours(ksp, mod, from_github=False):
    """Puts one of our mods into GameData: built from its clone, or taken from its GitHub release."""
    name = gamedata_name(mod)
    target = os.path.join(ksp, "GameData", name)
    clone = clone_of(mod, from_github)
    if clone is not None:
        if os.name != "nt":
            raise SystemExit("%s: its build.bat runs on Windows only; --from-github takes its release" % clone)
        say("building %s" % clone)
        code = subprocess.run(["cmd", "/c", os.path.join(clone, "build.bat")], cwd=clone, env=dict(os.environ, KSPDIR=ksp)).returncode
        if code != 0:
            raise SystemExit("%s: build.bat failed (exit %d)" % (clone, code))
        # The shared build of KSP-Shared leaves the folder it zips in Release/; a mod that builds into GameData/
        # is taken from there.
        source = os.path.join(clone, "Release", name)
        if not os.path.isdir(source):
            source = os.path.join(clone, "GameData", name)
        if not os.path.isdir(source):
            raise SystemExit("%s: no Release/%s nor GameData/%s after the build" % (clone, name, name))
        remove_entry(target)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("*.pdb"))
        say("%s copied from %s" % (name, clone))
        return
    url = "https://api.github.com/repos/%s/releases/tags/%s" % (mod["id"], mod["version"])
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "ksp-auto-tests"})
        with urllib.request.urlopen(request, timeout=60) as response:
            release = json.loads(response.read())
    except Exception as e:
        raise SystemExit("%s: no release %s on GitHub (%s)" % (mod["id"], mod["version"], e))
    assets = [a for a in release.get("assets", []) if a["name"].endswith(".zip")]
    if not assets:
        raise SystemExit("%s: release %s holds no zip" % (mod["id"], mod["version"]))
    with tempfile.TemporaryDirectory() as folder:
        archive = os.path.join(folder, assets[0]["name"])
        urllib.request.urlretrieve(assets[0]["browser_download_url"], archive)
        with zipfile.ZipFile(archive) as z:
            # The folder of the mod, wherever the zip puts it: GameData/<name>/ most often; the shared build of
            # KSP-Shared zips the inside of the folder, with no folder around it.
            files = [n for n in z.namelist() if not n.endswith("/")]
            members = [n for n in files if "/%s/" % name in "/" + n]
            rooted = bool(members)
            if not rooted:
                members = files
            if not members:
                raise SystemExit("%s: %s is empty" % (mod["id"], assets[0]["name"]))
            remove_entry(target)
            for member in members:
                relative = ("/" + member).split("/%s/" % name, 1)[1] if rooted else member
                path = os.path.join(target, *relative.split("/"))
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "wb") as out:
                    out.write(z.read(member))
    say("%s %s taken from GitHub" % (name, mod["version"]))


def check_mods(ksp, mods, ours):
    """Checks GameData of ksp against a mods.txt without changing it: each of our mods listed is there, each of ours
    left out is not. Returns the differences found; the CKAN mods are not checked."""
    gamedata = os.path.join(ksp, "GameData")
    listed = {gamedata_name(m) for m in mods if m["source"] == "github"}
    problems = ["%s missing from GameData" % n for n in sorted(listed)
                if not os.path.exists(os.path.join(gamedata, n))]
    problems += ["%s in GameData, not in the list" % n for n in sorted({gamedata_name(m) for m in ours} - listed)
                 if os.path.lexists(os.path.join(gamedata, n))]
    return problems


# --- Setting up: a group of pages ----------------------------------------------------------------------------------

def install_order(install):
    """The order installs are played in: by solar system (stock first, then rss-...), stock before fix in each."""
    family, _, kind = install.rpartition("-")
    return (family, kind != "stock", kind)


class Group:
    """What the scripts of a group of "Checked" pages share to set up and play: its installs, its games and saves,
    the setup of a page, the arguments of a script that plays one. The module of a group makes one:

        automation  the automation/ folder of the group, which holds mods-<install>.txt and a folder per page
        installs    {install: mods.txt}, stock first (stock: without this mod; fix: with it)
        games       {install: game folder under saves/}; a game for every install by default, named after the group
        provided    {game: [save]}: the saves no script makes (.sfs or .sfs.zip), put into the game by _setup; the
                    first is a sandbox save, the persistent.sfs of the game is made from it
        saves       {page: {install: [save]}}: the saves each page loads, by install; a page is played only in the
                    installs it names here (a page that launches a craft rather than loading a save names none)
        crafts      {page: [craft]}: the .craft files a page launches, put into Ships/VAB of every game by _setup;
                    the setup of such a page writes the persistent.sfs of its game anew, as _setup made it: a craft
                    takes its crew from the game, and a flight that ends in a crash leaves that crew missing. A page
                    that launches only craft of the game itself names an empty list, for the same persistent.sfs
        gamedata    {install: [folder]}: files no mod installs that an install needs in GameData (the statics a mod
                    reads from its own folder), each folder laid out as GameData and merged into it by the setup of
                    the install; the setup of another install takes them out again
        settings    {page: {key: value}}: the lines of KSP's settings.cfg a page sets over those of the tests, in every
                    install (UI_SCALE; SCREEN_RESOLUTION_WIDTH and _HEIGHT, the window KSP then starts in)
    """

    def __init__(self, automation, installs, provided, saves, games=None, name=None, crafts=None, gamedata=None,
                 settings=None):
        self.automation = automation
        self.installs = installs
        self.provided = provided
        self.saves = saves
        self.games = games or {install: name for install in installs}
        self.crafts = crafts or {}
        self.gamedata = gamedata or {}
        self.settings = settings or {}

    def mods(self, install):
        """The mods of an install, read from its mods.txt."""
        return read_mods(os.path.join(self.automation, self.installs[install]))

    def ours(self):
        """Our mods, those of every install: a setup takes out of GameData those its install leaves out."""
        return [m for install in self.installs for m in self.mods(install) if m["source"] == "github"]

    def listed_by_ckan(self):
        """The CKAN identifiers of the mods of every install: a setup takes out of GameData those its install leaves
        out, or wants at another version."""
        return sorted({m["id"] for install in self.installs for m in self.mods(install) if m["source"] == "ckan"})

    def describe(self, installs, options):
        """What a setup will put into GameData for each install, for the confirmation."""
        lines = []
        for install in installs:
            if options.no_install:
                lines.append("%s: no mod installed, GameData checked against %s" % (install, self.installs[install]))
                continue
            lines.append("%s (%s):" % (install, self.installs[install]))
            lines += ["  " + provenance(m, options.from_github) for m in self.mods(install)]
        for install in installs:
            lines += ["  %s: GameData/%s" % (install, p.replace(os.sep, "/")) for p in sorted(self.gamedata_files(install))]
        return lines

    def prepare(self, ksp, install, options, page=None):
        """Puts the install in ksp, KSP closed: the settings.cfg of the tests, with the lines of page set over them
        (settings), and the mods of install (with --no-install, GameData checked against them instead)."""
        put_settings(ksp)
        set_settings(ksp, self.settings.get(page, {}))
        wanted = self.mods(install)
        if options.no_install:
            problems = check_mods(ksp, wanted, self.ours())
            if problems:
                raise SystemExit("GameData does not match %s: %s" % (self.installs[install], "; ".join(problems)))
            say("GameData holds our mods as %s lists them (CKAN's are not checked)" % self.installs[install])
        else:
            install_mods(ksp, wanted, self.ours(), options.from_github, options.ckan, self.listed_by_ckan())
        self.put_gamedata(ksp, install)

    def gamedata_files(self, install):
        """The files gamedata gives an install: {path relative to GameData: source path}."""
        files = {}
        for folder in self.gamedata.get(install, []):
            for root, _, names in os.walk(folder):
                for name in names:
                    source = os.path.join(root, name)
                    files[os.path.relpath(source, folder)] = source
        return files

    def put_gamedata(self, ksp, install):
        """Merges the files gamedata gives the install into GameData of ksp, and takes out those it gives the other
        installs alone."""
        gamedata = os.path.join(ksp, "GameData")
        mine = self.gamedata_files(install)
        others = {path for i in self.gamedata if i != install for path in self.gamedata_files(i)} - set(mine)
        for path in sorted(others):
            target = os.path.join(gamedata, path)
            if os.path.isfile(target):
                os.remove(target)
                say("GameData/%s taken out" % path.replace(os.sep, "/"))
        for path, source in sorted(mine.items()):
            target = os.path.join(gamedata, path)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copyfile(source, target)
            say("GameData/%s put" % path.replace(os.sep, "/"))

    def put_games(self, ksp):
        """Step 1 of a _setup: each game, its persistent.sfs from its first provided save, the provided saves and the
        crafts of every page put into it."""
        for game, saves in self.provided.items():
            make_game(ksp, game, saves[0])
            for path in saves:
                put_save(ksp, game, path)
            for paths in self.crafts.values():
                for path in paths:
                    put_craft(ksp, game, path)

    def setup_page(self, description, page):
        """The setup of a page: the install --install asks for, in KSPDIR, once the game holds the saves the page
        loads (_setup/setup.py puts them there). --list-installs prints the installs the page is played in, one per
        line, and changes nothing: run-all.py asks it."""
        if "--list-installs" in sys.argv[1:]:
            for install in sorted(self.saves[page], key=install_order):
                print(install)
            return
        parser = setup_arguments(description)
        parser.add_argument("--install", required=True, choices=sorted(self.saves[page]))
        parser.add_argument("--folder", help="the sandbox game under saves/ (default: the install's)")
        options = parser.parse_args()
        ksp = ksp_folder()
        folder = options.folder or self.games[options.install]
        for save in self.saves[page][options.install]:
            if not os.path.isfile(os.path.join(ksp, "saves", folder, save + ".sfs")):
                raise SystemExit("the game %s holds no %s: run _setup/setup.py first" % (folder, save))
        for path in self.crafts.get(page, []):
            if not os.path.isfile(os.path.join(ksp, "saves", folder, "Ships", "VAB", os.path.basename(path))):
                raise SystemExit("the game %s holds no %s: run _setup/setup.py first"
                                 % (folder, os.path.basename(path)))
        lines = self.describe([options.install], options)
        if self.settings.get(page):
            lines.append("settings.cfg: " + ", ".join("%s = %s" % kv for kv in self.settings[page].items()))
        if page in self.crafts:
            lines.append("the persistent.sfs of the game %s, written anew" % folder)
        confirm(ksp, lines, options.yes)
        self.prepare(ksp, options.install, options, page)
        if page in self.crafts:
            if folder not in self.provided:
                raise SystemExit("the game %s is none of _setup's: its persistent.sfs cannot be written anew" % folder)
            make_game(ksp, folder, self.provided[folder][0], again=True)
        loaded = self.saves[page][options.install] + [os.path.basename(c) for c in self.crafts.get(page, [])]
        say("ready: %s on %s, from %s" % (page, options.install, ", ".join(loaded)))

    def run_arguments(self, description, page):
        """The arguments of the script that plays a page: those of every test script (--folder: the install's game
        by default), and --install, which names the saves loaded."""
        parser = arguments(description, folder="")
        parser.add_argument("--install", required=True, choices=sorted(self.saves[page]),
                            help="the install KSP runs: picks the game and the saves (%s)" %
                                 "; ".join("%s: %s" % (i, ", ".join(s) or "none") for i, s in
                                           sorted(self.saves[page].items())))
        return parser

    def folder(self, options):
        """The game a played script loads its saves from: --folder, or the game of its install."""
        return options.folder or self.games[options.install]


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


def log_versions(path, names):
    """The version of each assembly of names, as the block "Mod DLLs found" of a KSP.log (plain or .gz) gives it:
    {name: version}, its informational version when it has one (Kopernicus v1.0.252.0 / v1.0.252+8c373c0 gives
    1.0.252), its assembly version otherwise (Deferred v1.3.5.0 gives 1.3.5.0); None for an assembly not found."""
    found = dict.fromkeys(names)
    for line in log_lines(path, r"^(%s) v\S+( / v\S+)*\s*$" % "|".join(re.escape(n) for n in names)):
        name, _, rest = line.strip().partition(" ")
        fields = [f.strip() for f in rest.split(" / ")]
        if found.get(name) is None:
            found[name] = (fields[1] if len(fields) > 1 else fields[0]).lstrip("v").split("+")[0]
    return found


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
