"""Sets up the install of KSPDIR for every page of "Checking the ground" and its non-regression tests: the three sandbox
games, the saves the pages load made by hand, the crafts the flight and the seam launch, in Ships/VAB of every game, and
the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the games, and the saves made by hand (no script makes them):
          terrain             the four stock worlds; its persistent.sfs from terrain-loading-kerbin
          terrain-kopernicus  the same worlds under Kopernicus, and Kerbin and Minmus under Parallax Continued, and the
                              four worlds under BurstPQS; its persistent.sfs from
                              terrain-a-landed-craft-reloaded-in-flight-kerbin
          terrain-rss         the Moon and Earth of Real Solar System, with and without BurstPQS; its persistent.sfs
                              from terrain-loading-moon
        A game already there is kept, its saves and crafts written again. It changes nothing but saves/.
    2   with Kerbal Planetary Base Systems and this mod (../mods-kpbs-fix.txt):
        terrain-a-base-on-the-ground-save-again-kerbin, the base made on stock (terrain-a-base-on-the-ground-kerbin)
        saved again with this mod, in the game terrain (run-base-save-again.py)
    3   with Real Solar System and this mod (../mods-rss-fix.txt): the nine saves of the game terrain-rss, made by hand
        under Real Solar System 20.1.3, saved again with this mod under the release CKAN offers, what this mod wrote
        into them taken out but for the switching page's (terrain-loading-save-again-moon...; run-rss-save-again.py)

With --pages (run-all.py gives the pages it plays, each on its install), a step whose saves none of them loads is
skipped. Steps 2 and 3 write the settings.cfg of the tests and put the mods of their install into GameData: CKAN's by
its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, a step only checks that GameData holds ours as its list
says. Each page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does
not).

Steps 2 and 3 write into --out their raw log (.txt), the KSP.log of their session (.log.gz), the Markdown of their
extraction (.md) and the saves they made (.sfs.zip), and stop when the validation of those saves fails: a craft not at
rest, or thrown. The saves they make differ from those published by a fraction of a millimetre: where a craft comes
to rest varies a little from one load to the next. Python 3 alone, and CKAN.
"""
import os
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# The steps that play: their install, the script's name after run-/extract-/validate-, the saves they start from (the
# run's own list when None) and those they make.
PLAYED = {
    2: ("kpbs-fix", "base-save-again", [terrain.BASE_STOCK], [terrain.BASE_SAVED_AGAIN]),
    3: ("rss-fix", "rss-save-again", None, [terrain.saved_again(s) for s in terrain.RSS_STARTS]),
}


def script(kind, name):
    return os.path.join(HERE, "%s-%s.py" % (kind, name))


def needed(step, pages):
    """Whether a page played (page/install) loads a save the step makes; every step is when pages is None."""
    if pages is None:
        return True
    made = set(PLAYED[step][3])
    for played in pages:
        page, _, install = played.partition("/")
        by_install = terrain.SAVES.get(page, {})
        if made & set(sum((by_install.get(i, []) for i in ([install] if install else by_install)), [])):
            return True
    return False


def play(ksp, options, step):
    """Plays one step that makes saves: the install, the run, its extraction and its validation."""
    install, name, starts, made = PLAYED[step]
    folder = terrain.GAMES[install]
    missing = [s for s in (starts or terrain.RSS_STARTS) if not os.path.isfile(os.path.join(ksp, "saves", folder,
                                                                                            s + ".sfs"))]
    if missing:
        raise SystemExit("step %d: the game %s holds no %s: run step 1 first" % (step, folder, ", ".join(missing)))
    ksptest.say("--- step %d: %s, on %s" % (step, ", ".join(made), install))
    terrain.GROUP.prepare(ksp, install, options)
    raw, log, markdown = [os.path.join(options.out, name + ext) for ext in (".txt", ".log.gz", ".md")]
    command = [sys.executable, script("run", name), "--folder", folder, "--log", log, "--port", str(options.port)]
    if starts:
        command += ["--save", starts[0], "--saved", made[0]]
    with open(raw, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run(command, stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: run-%s.py failed (exit %d), its raw log: %s" % (step, name, code, raw))
    with open(markdown, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run([sys.executable, script("extract", name), raw, log], stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: extract-%s.py failed (exit %d)" % (step, name, code))
    code = subprocess.run([sys.executable, script("validate", name), markdown], stdout=sys.stderr).returncode
    if code != 0:
        raise SystemExit("step %d: %s fail their validation (above, and %s): the pages that load them would measure "
                         "nothing; play it again" % (step, ", ".join(made), markdown))
    for save in made:
        archive = os.path.join(options.out, save + ".sfs.zip")
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(ksp, "saves", folder, save + ".sfs"), save + ".sfs")
    ksptest.say("step %d: %s made and validated, kept in %s" % (step, ", ".join(made), options.out))


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--step", type=int, choices=[1, 2, 3], help="this step only")
    parser.add_argument("--out", default="setup-results",
                        help="where the steps that play write what they made (default: setup-results)")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    ksptest.connect(options.port)
    ksp = ksptest.ksp_folder()
    steps = [options.step] if options.step else [1] + [s for s in sorted(PLAYED) if needed(s, options.pages)]

    lines = []
    if 1 in steps:
        lines.append("the games %s, and their saves" % ", ".join(terrain.PROVIDED))
    lines += terrain.GROUP.describe([PLAYED[s][0] for s in steps if s in PLAYED], options)
    ksptest.confirm(ksp, lines, options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    os.makedirs(options.out, exist_ok=True)
    if 1 in steps:
        ksptest.say("--- step 1: the games and the saves no script makes")
        terrain.GROUP.put_games(ksp)
    for step in steps:
        if step in PLAYED:
            play(ksp, options, step)
    ksptest.say("done: steps %s" % ", ".join(str(s) for s in steps))


if __name__ == "__main__":
    main()
