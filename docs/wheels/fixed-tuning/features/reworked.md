# Features: the default setting worked out again

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): when the default
setting is worked out again: a decoupler fired, another body reached; and when it does not: a save loaded, a suspension the player set.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

Two crafts that come with the game: *Rover + Skycrane*, a small rover hanging from a skycrane by a decoupler, and
*Two-Stage Lander*, four tanks with a landing leg each around an ascent stage.

1. Launch *Two-Stage Lander* onto the launch pad.
2. Put it in orbit of the Mun, then of Jool, of the Sun and of Eve (*Set Orbit*, in the debug menu).
3. Save the game and load it again. The script first alters one spring, still on the default setting: worked out again, it would
   come back to what the default setting gives.
4. Launch *Rover + Skycrane* onto the runway, light the skycrane's engines at a quarter of their thrust, which does
   not lift the whole craft, and fire the decoupler: the skycrane flies off, and the rover is braked.
5. Open *Rover + Skycrane* in the VAB, put its rover in *Manual*, which keeps the springs the default setting gave it, save it,
   launch it onto the launch pad, and let its skycrane go the same way.

## What it shows

| The lander, a leg of it | set for the gravity of | spring |
|---|---|---|
| on the launch pad | Kerbin | 93.3 kN/m |
| around the Mun | the Mun | 15.5 kN/m |
| around Jool | the Mun | 15.5 kN/m |
| around the Sun | the Mun | 15.5 kN/m |
| around Eve | Eve | 158.6 kN/m |
| one spring altered by the script | Eve | 190.3 kN/m |
| saved, loaded again | Eve | 190.3 kN/m |

| The rover | set for | spring of each of its six wheels | its wheels sink to |
|---|---|---|---|
| in *Default*, its skycrane on it | 1.73 t | 60.0 to 66.2 kN/m | 33 to 35 % |
| in *Default*, the skycrane flown off | 0.73 t | 25.3 to 28.0 kN/m | 32 to 34 % |
| set by hand, its skycrane on it | 1.73 t | 60.0 to 66.2 kN/m | 33 to 35 % |
| set by hand, the skycrane flown off | 1.73 t | 60.0 to 66.2 kN/m | 19 to 21 % |

**The lander is set for the body it is at**, ahead of the landing; around Jool and the Sun, where nobody lands, it keeps
the setting it had. **Loading a save works nothing out again**: the altered spring is found as it was saved. **The rover
is set for what stands on its wheels**: with the skycrane its decoupler holds, then alone, without anyone opening the
window; either way its wheels stand near the target, a third of their travel. The rover is a little heavier
at one end: its springs follow the centre of mass. **A suspension the player set is left
alone**: the same rover set by hand keeps its springs once the skycrane is gone, and stands higher on them.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, nothing else: the crafts come with the game | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `reworked` | `python setup.py --install fix` |
| The protocol | `reworked` | `python run.py --install fix --log reworked-fix.log.gz > reworked-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; each leg of the lander set for the
Mun at the Mun, at Jool and at the Sun, for Eve at Eve; the altered spring kept by the load; the rover set for its
mass with the skycrane, then for its own, its springs softened, its wheels near the target once the skycrane has
flown off; set by hand, its springs as set before and after. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/reworked/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/reworked/):
[`reworked-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/reworked/reworked-fix.txt),
[`reworked-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/reworked/reworked-fix.log.gz).
