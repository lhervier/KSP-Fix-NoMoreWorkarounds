# Checking the culprit: a lander dropped onto its end-stops

Part of [No More Workarounds](../../../../README.md#wheels), [End-Stop Slide](../README.md#checked):
[a bottomed wheel hides its weight from the tyres](../a-bottomed-wheel-hides-its-weight-from-the-tyres.md), on landing
legs rather than on wheels: a lander on soft springs let go from its launch clamps onto the runway, on stock and with
this mod as installed.

The LT-1 landing leg is the one stock wheel or leg whose collider sits off its part's centre (0.119 m lower). The game
leaves that offset out when it works out how far a suspension is compressed: an LT-1 resting on its end-stop reads
0.873 of its travel, never 1. The lander and each of its legs are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), each leg's compression with that offset added
back (1 on its end-stop): its vertical speed, as the gauge above the navball shows it, its velocity over the ground
and its axes, which legs touch the ground and the load each foot reads, its mass and the gravity. The share of the
weight is the loads of the four feet summed, over the lander's mass times the gravity.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

A lander of 1.47 t, a Mk1 command pod, an OKTO2 probe core, four Z-100 batteries, an FL-T100 tank, empty, and a
telescopic ladder, on four LT-1 legs, 12 parts, hanging from three launch clamps on the runway, 4.6 m above it. Its
springs are at their softest: on stock, the game's sliders set by hand at their lowest (Spring Strength 0.05) in the
craft; with this mod, which hides those sliders, its Suspensions window sets them.

1. Load the save.
2. With this mod: in its Suspensions window (the button with a spring on the toolbar), Kerbin as the body, 0.01 t
   typed, the weight shared by the vessel's centre of mass, *Compression* 99 %, then *Auto*.
3. Stage, as the space bar does: the clamps let the lander go, and it falls onto its legs.
4. Watch it for 14 s from just before.

The save made without this mod,
[`end-stop-slide-lander.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/end-stop-slide-lander.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once the lander hangs still, and what this mod
wrote into the save taken out,
[`end-stop-slide-lander-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/end-stop-slide-lander-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The lander, let go

The fall is read over the first 3 s from the first physics step a leg touches the ground on; the rest over the steps
after.

| | on stock | with this mod |
|---|---|---|
| **The fall**: speed at the touch | 9.4 m/s | 9.3 m/s |
| fastest it went back up | 7.76 m/s | 0.27 m/s |
| time with a leg on its end-stop over the first 3 s | 68 % | 95 % |
| time with no leg on the ground over the first 3 s | 0 | 0 |
| **At rest**: share of the weight the feet read (median) | 0 % | 99.4 % |
| how far it turned | 17.6° | 0.01° |
| top speed over the last 10 s | 48 mm/s | 1.7 mm/s |
| parts at the end, its three clamps left behind | 12 | 12 |

## What the measurements say

**On stock, the game's end-stop throws the lander back up as its legs reach it**, at 7.8 m/s within two physics steps
of the touch, its legs still within reach of the ground. Once it has settled on its end-stops, its feet read none of
its weight: it turns on itself by 18° and slides at 5 cm/s.

**With this mod, the legs catch the lander on their end-stops**: it comes back up at a quarter of a metre per second at
most. At rest, its feet read its whole weight, and it stays still.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/end-stop-slide/automation/`](../../../../ksp-auto-tests/wheels/end-stop-slide/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `end-stop-slide`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The lander's save saved again with this mod | `_setup` | `python setup.py --step 4` |
| The install: on stock, or with this mod | `lander` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `lander` | `python run.py --install stock --log lander-stock.log.gz > lander-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, the save loaded once, the lander read for 14 s and falling at
over 5 m/s at the touch, a leg on its end-stop half of the first 3 s at least, its 12 parts kept, nothing exploded; on
stock, its feet under 20 % of its weight at rest, and the lander over 10 mm/s; with this mod, its feet reading 70 % of
its weight at least, the lander under 5 mm/s over the last 10 s, back up at under 1 m/s, never off the ground once it
has touched. Each script tells how to run it.

Step 4 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
the lander hangs still, saves the game and takes out of the save what this mod wrote, the `ModuleSuspensionTuning` of
each leg among it. It checks what it made, one PASS or FAIL per claim: this mod running, the lander at rest and
loaded, the save holding it, nothing of this mod left in it, and every suspension keeping its setting.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/end-stop-slide/checking/lander/`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/):

- saving it again (step 4 of `_setup`): `save-again` (`.txt`, `.log.gz`);
- on stock: [`lander-stock.txt`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/lander-stock.txt),
  [`lander-stock.log.gz`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/lander-stock.log.gz);
- with this mod: [`lander-fix.txt`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/lander-fix.txt),
  [`lander-fix.log.gz`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/lander/lander-fix.log.gz).
