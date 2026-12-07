# The protocol: the seam between subdivision levels

Part of [No More Workarounds](../../../../../../README.md#ground),
[Terrain](../../../README.md#limits-and-solutions), for
[The seam between subdivision levels](../the-seam-between-subdivision-levels.md): a craft on the launchpad, reverted to
launch again and again, the seam read at every load, and two screenshots where it can be seen, with
[KSP Diag - Terrain Quads](https://github.com/lhervier/KSP-Diag-TerrainQuads) drawing the seam. What the drawing and the
window of that mod mean is in
[its page](https://github.com/lhervier/KSP-Diag-TerrainQuads/blob/main/docs/what-it-shows.md). The protocol is the same
without this fix and with it, on two installs: stock KSP, and Real Solar System, whose Earth is the largest body a player
is likely to land on.

## Before you start

- **KSP Diag - Terrain Quads.**
- **Screenshots**: set `SCREENSHOT_SUPERSIZE = 4` in `settings.cfg`, KSP closed. A screenshot (F1) is
  then taken at four times the size of the window. A gap of a metre, some thirty kilometres away, is a
  couple of pixels in such a screenshot and less than one on screen.
- **Fine zoom keys**: set `FLT_CAMERA_ZOOM_SENS = 0.05` in `settings.cfg`, KSP closed (it is `0.5` by
  default on a fresh install). The zoom keys, + and − on the keypad, change the distance of the camera
  a little at every frame they are held down, by an amount this setting scales: at `0.05`, they are slow
  enough to stop the camera within a few hundred metres of a point thirty kilometres away. The mouse
  wheel does not depend on it.
- **A craft on the launchpad**: any craft will do. Launch it from the VAB and leave it on the pad.
  Every reload in the steps below is *Revert to Launch*, from the pause menu (Escape).

## Why reload until the finer quad is above

The two edges of a seam are not joined by anything: where they do not meet, the terrain has an opening
along the seam, and what lies behind the terrain shows through it as a thin dark line. Whether you can
see that opening depends on where you look from:

- when the edge **further from the camera is the higher one**, the opening faces the camera, and the
  dark line shows best;
- when the edge **nearer the camera is the higher one**, it hides most of the opening.

The size of the step matters too: the larger it is, the more easily the line shows.

The camera of a flight turns around the craft, and the seam is far from it. The easy way to see the
seam from close is to pull the camera back beyond it and look back towards the craft: the coarser quad
is then the nearer one, and the opening shows best when the finer quad is **above** the coarser one.
The window of KSP Diag - Terrain Quads says which it is for the largest gap. This is a reading of the
screenshots taken without this fix, and only a hint: a line can show with the finer quad below, clearly
when the camera stands close, and a crack can show elsewhere along the seam.

The gap changes from one load to the next, and so does its direction: reloading until the window says
"above", with a step large enough to show, can take many tries. The first load after starting the
game, the craft taken back from the Space Center, gave exactly the same gap both times it was tried:
count from the first revert.

## The steps

1. Revert to Launch. Wait until the figures in the window of KSP Diag - Terrain Quads stop changing, a
   second or two after the reload: the seams are all built by then. Write down what it shows.
2. If the window says the finer quad is **below** the coarser one, go back to step 1. If the largest gap
   is under the sea, go back to step 1 too: the surface of the sea is drawn over the terrain and hides
   the seam.
3. Press *largest gap only* in the window of KSP Diag - Terrain Quads.
4. Bring the camera close to the foot of the yellow line. The seam cannot be driven to, since it moves
   away with the craft, but the camera can be pulled back from the craft far enough to stand next to
   it. Turn the camera until the line stands between it and the craft, then pull it back to a little
   more than the distance the window gives for the largest gap, so that it stands just beyond the line,
   and keep it low. The mouse wheel changes the distance by steps of about a tenth, kilometres at that
   range; the zoom keys, slowed down as in [Before you start](#before-you-start), are the ones for the
   last few hundred metres. The closer the camera, the larger the gap on screen. Alt with the mouse
   wheel also narrows the field of view.
5. Look at the foot of the yellow line, and take a screenshot (F1). Then, without touching the camera,
   press *seams and largest gap* in the window, and take a second one: it shows whether a
   dark line of the first screenshot runs along a seam, or along a line inside a quad.
6. If no dark line shows, go back to step 1: the finer quad above, on land, makes a crack likely, not
   certain.

**Count on many loads.** On Kerbin without this fix, 3 loads of 40 were worth looking at; on Earth, 12 of 40, all
at the same step at the coast (see [Measured without this fix](../the-seam-between-subdivision-levels.md#measured-without-this-fix)).

## Played by a script

The protocol is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no
AI, nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods,
Real Solar System and what it requires at the latest version it offers on the day of the run, which `extract.py`
reads in `KSP.log`. They change the KSP install the environment variable `KSPDIR` points at (its mods, its
`settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for the tests, is best. They start
KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox games `terrain` and `terrain-rss`, the craft `Diag3-Rocket` put into them | `_setup` | `python setup.py --step 1` |
| The install: Kerbin or Earth, without this mod or with it | `the-seam-between-subdivision-levels` | `python setup.py --install stock` (or `fix`, `rss-stock`, `rss-fix`) |
| The protocol, on the same install | `the-seam-between-subdivision-levels` | `python run.py --install stock --log reverts-stock.log.gz > reverts-stock.txt` |

`run.py` sets the clock to daylight over the seam (UT 3,600 s on Kerbin, 64,800 s on Earth), launches the craft, then
reverts to launch until it has 40 loads, the launch included; every revert goes back to that time. At each load it
waits for the reading of the window to stop changing, and writes it to its raw log, one section per load. At the
first four loads worth looking at (`--candidates`), the finer quad above the coarser one at the largest gap, on land,
by at least 50 mm on Kerbin and 0.5 m on Earth (`--min-step`), it shows the yellow line only, sets the camera about
50 m beyond the foot of the line and 20 m above it, looking back towards the craft, its aim lowered onto the foot of
the line as dragging with the middle mouse button does, hides the game's interface as F2 does, and takes a screenshot
at the size of the window; then it draws the seams too and takes a second one, the camera unmoved. Both go to the
`Screenshots` folder of KSP, as JPEG; the raw log names them.

From the raw log and the `KSP.log` of the session, `extract.py` writes the tables of the page and its screenshots,
the one with the largest step first; with `--images <the Screenshots folder of KSP>`, it copies them next to the page.
`validate.py --install stock` (or `fix`, `rss-stock`, `rss-fix`) checks what the page says of them, one PASS or FAIL
per claim: that the window was read at every load and stopped changing, that the seams were found, that at least one
load was worth looking at, that the seam is open (the median of the largest gap at least 50 mm on Kerbin, 0.5 m on
Earth); with this fix, that it is wider all along it (the median of the mean gap above the one measured without it),
and that this fix placed the terrain without its safeguard firing. The screenshots are not judged. Each script tells
how to run it. Each run takes about eight minutes.

The craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/):

- the craft: [`Diag3-Rocket.craft`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/Diag3-Rocket.craft);
- without this mod: [`reverts-stock.txt`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-stock.txt),
  [`reverts-stock.log.gz`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-stock.log.gz),
  [`reverts-rss-stock.txt`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-rss-stock.txt),
  [`reverts-rss-stock.log.gz`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-rss-stock.log.gz);
- this mod as installed: [`reverts-fix.txt`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-fix.txt),
  [`reverts-fix.log.gz`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-fix.log.gz),
  [`reverts-rss-fix.txt`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-rss-fix.txt),
  [`reverts-rss-fix.log.gz`](../../../../../../ksp-auto-tests/ground/terrain/limits/stock/the-seam-between-subdivision-levels/reverts-rss-fix.log.gz).
