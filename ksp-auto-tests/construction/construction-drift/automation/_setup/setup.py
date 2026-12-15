"""Sets up the install of KSPDIR for every page of "Checking Construction Drift": the sandbox game, the saves made by
hand, and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game construction-drift, its persistent.sfs from construction-drift-translate, and the saves made by hand
        on stock (no script makes them): construction-drift-translate, and construction-drift-attach and
        construction-drift-rotate, copies of it. A game already there is kept, its saves written again. It changes
        nothing but saves/.
    2   with this mod (../mods-fix.txt): construction-drift-translate-save-again, the arm and Bill saved again once at
        rest with this mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for the page attach: construction-drift-attach-save-again
    4   the same for the page rotate: construction-drift-rotate-save-again

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 to 4 write the settings.cfg of the tests and put the mods of its install into GameData: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each
page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 to 4 write into --out their raw log (<page>-save-again.txt), the KSP.log of its session (.log.gz), the
Markdown of its extraction (.md) and the save it made (.sfs.zip), and stop when the validation of that save fails: a
craft not at rest, or the TD-12 off its node. The save it makes differs from the one published by a fraction of a
millimetre: where a craft comes to rest varies a little from one load to the next. Python 3 alone, and CKAN.
"""
import os
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import constructiondrift  # noqa: E402
from constructiondrift import ksptest  # noqa: E402

cg = constructiondrift
# The steps that play: their install, the name of their outputs, the save they start from and the one they make.
PLAYED = {
    2: ("fix", cg.TRANSLATE + "-save-again", cg.START[cg.TRANSLATE], cg.SAVE_AGAIN[cg.TRANSLATE]),
    3: ("fix", cg.ATTACH + "-save-again", cg.START[cg.ATTACH], cg.SAVE_AGAIN[cg.ATTACH]),
    4: ("fix", cg.ROTATE + "-save-again", cg.START[cg.ROTATE], cg.SAVE_AGAIN[cg.ROTATE]),
}


def script(kind):
    return os.path.join(HERE, "%s-save-again.py" % kind)


def needed(step, pages):
    """Whether a page played (page/install) loads the save the step makes; every step is when pages is None."""
    if pages is None:
        return True
    made = PLAYED[step][3]
    for played in pages:
        page, _, install = played.partition("/")
        by_install = cg.SAVES.get(page, {})
        if made in sum((by_install.get(i, []) for i in ([install] if install else by_install)), []):
            return True
    return False


def play(ksp, options, step):
    """Plays one step that makes a save: the install, the run, its extraction and its validation."""
    install, name, start, made = PLAYED[step]
    folder = cg.GROUP.games[install]
    if not os.path.isfile(os.path.join(ksp, "saves", folder, start + ".sfs")):
        raise SystemExit("step %d: the game %s holds no %s: run step 1 first" % (step, folder, start))
    ksptest.say("--- step %d: %s, on %s" % (step, made, install))
    cg.GROUP.prepare(ksp, install, options)
    raw, log, markdown = [os.path.join(options.out, name + ext) for ext in (".txt", ".log.gz", ".md")]
    command = [sys.executable, script("run"), "--folder", folder, "--save", start, "--saved", made, "--log", log,
               "--port", str(options.port)]
    with open(raw, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run(command, stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: run-save-again.py failed (exit %d), its raw log: %s" % (step, code, raw))
    with open(markdown, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run([sys.executable, script("extract"), raw, log], stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: extract-save-again.py failed (exit %d)" % (step, code))
    code = subprocess.run([sys.executable, script("validate"), markdown], stdout=sys.stderr).returncode
    if code != 0:
        raise SystemExit("step %d: %s fails its validation (above, and %s): the pages that load it would measure "
                         "nothing; play it again" % (step, made, markdown))
    archive = os.path.join(options.out, made + ".sfs.zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(ksp, "saves", folder, made + ".sfs"), made + ".sfs")
    ksptest.say("step %d: %s made and validated, kept in %s" % (step, made, options.out))


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--step", type=int, choices=[1, 2, 3, 4], help="this step only")
    parser.add_argument("--out", default="setup-results",
                        help="where the step that plays writes what it made (default: setup-results)")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    ksptest.connect(options.port)
    ksp = ksptest.ksp_folder()
    steps = [options.step] if options.step else [1] + [s for s in sorted(PLAYED) if needed(s, options.pages)]

    lines = []
    if 1 in steps:
        lines.append("the game %s and its save" % ", ".join(cg.PROVIDED))
    lines += cg.GROUP.describe([PLAYED[s][0] for s in steps if s in PLAYED], options)
    ksptest.confirm(ksp, lines, options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    os.makedirs(options.out, exist_ok=True)
    if 1 in steps:
        ksptest.say("--- step 1: the game and the save no script makes")
        cg.GROUP.put_games(ksp)
    for step in steps:
        if step in PLAYED:
            play(ksp, options, step)
    ksptest.say("done: steps %s" % ", ".join(str(s) for s in steps))


if __name__ == "__main__":
    main()
