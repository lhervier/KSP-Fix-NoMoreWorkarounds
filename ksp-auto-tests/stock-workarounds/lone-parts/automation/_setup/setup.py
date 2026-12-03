"""Sets up the install of KSPDIR for every page of "Checking parts lying alone": the sandbox game lone-parts, the saves
no script makes, and the two it makes itself, each validated before the next step.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game lone-parts under saves/, its persistent.sfs from lone-parts-runway; lone-parts-runway,
        lone-parts-loading and lone-parts-wheel-drop put into it (made by hand, no script makes them)
    2   on stock (../mods-stock.txt): lone-parts-loading-set-down, the six parts set down by Récas
        (run-set-down.py)
    3   with this mod (../mods-fix.txt): lone-parts-loading-save-again, lone-parts-loading-set-down saved again
        with it (run-save-again.py)

Steps 2 and 3 write the settings.cfg of the tests and put the mods of their install into GameData: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, a step only checks that GameData holds ours as its
list says: change GameData between steps 2 and 3 yourself, and run them one at a time. It asks before changing
anything (--yes: it does not).

Each step that plays writes into --out its raw log (.txt), the KSP.log of its session (.log.gz), the Markdown of its
extraction (.md) and the save it made (.sfs.zip), and stops when the validation of that save fails: a wheel that did
not come down on its tyre, a part not at rest. The saves it makes differ from those published: the ground of stock
is drawn at random at each load, and so is where each part lands. Python 3 alone, and CKAN.
"""
import os
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from loneparts import ksptest  # noqa: E402
import loneparts  # noqa: E402

# The steps that play: their install, the script's name after run-/extract-/validate-, the save they start from and
# the one they make.
PLAYED = {
    2: ("stock", "set-down", "lone-parts-loading", "lone-parts-loading-set-down"),
    3: ("fix", "save-again", "lone-parts-loading-set-down", "lone-parts-loading-save-again"),
}


def script(kind, name):
    return os.path.join(HERE, "%s-%s.py" % (kind, name))


def play(ksp, options, step):
    """Plays one step that makes a save: the install, the run, its extraction and its validation."""
    install, name, start, made = PLAYED[step]
    if not os.path.isfile(os.path.join(ksp, "saves", options.folder, start + ".sfs")):
        raise SystemExit("step %d: the game %s holds no %s: run the step before first" % (step, options.folder, start))
    ksptest.say("--- step %d: %s, on %s" % (step, made, install))
    loneparts.prepare(ksp, install, options)
    raw, log, markdown = [os.path.join(options.out, name + ext) for ext in (".txt", ".log.gz", ".md")]
    with open(raw, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run([sys.executable, script("run", name), "--folder", options.folder, "--save", start,
                               "--saved", made, "--log", log, "--port", str(options.port)], stdout=f).returncode
    if code != 0:
        # A script that fails leaves KSP running: quit it, so that the install can be changed again.
        if ksptest.ksp_running() and ksptest.answering():
            ksptest.quit_ksp()
        raise SystemExit("step %d: run-%s.py failed (exit %d), its raw log: %s" % (step, name, code, raw))
    with open(markdown, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run([sys.executable, script("extract", name), raw, log], stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: extract-%s.py failed (exit %d)" % (step, name, code))
    code = subprocess.run([sys.executable, script("validate", name), markdown], stdout=sys.stderr).returncode
    if code != 0:
        raise SystemExit("step %d: %s fails its validation (above, and %s): the steps after it would measure "
                         "nothing; play it again" % (step, made, markdown))
    archive = os.path.join(options.out, made + ".sfs.zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(ksp, "saves", options.folder, made + ".sfs"), made + ".sfs")
    ksptest.say("step %d: %s made and validated, kept as %s" % (step, made, archive))


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--step", type=int, choices=[1, 2, 3], help="this step only")
    parser.add_argument("--folder", default=loneparts.FOLDER,
                        help="the sandbox game under saves/ (default: %s)" % loneparts.FOLDER)
    parser.add_argument("--out", default="setup-results",
                        help="where the steps that play write what they made (default: setup-results)")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    ksptest.connect(options.port)
    ksp = ksptest.ksp_folder()
    steps = [options.step] if options.step else [1, 2, 3]

    ksptest.confirm(ksp, ["steps %s" % ", ".join(str(s) for s in steps)] +
                    loneparts.describe([PLAYED[s][0] for s in steps if s in PLAYED], options), options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    os.makedirs(options.out, exist_ok=True)
    if 1 in steps:
        ksptest.say("--- step 1: the game %s and the saves no script makes" % options.folder)
        ksptest.make_game(ksp, options.folder, loneparts.PROVIDED[0])
        for path in loneparts.PROVIDED:
            ksptest.put_save(ksp, options.folder, path)
    for step in steps:
        if step in PLAYED:
            play(ksp, options, step)
    ksptest.say("done: steps %s" % ", ".join(str(s) for s in steps))


if __name__ == "__main__":
    main()
