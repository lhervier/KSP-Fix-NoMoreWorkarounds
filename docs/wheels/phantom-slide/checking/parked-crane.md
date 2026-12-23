# Checking the culprit: a crane parked on the Mun

Part of [No More Workarounds](../../../../README.md#wheels), [Phantom Slide](../README.md#checked):
[a tyre fights a slide that does not exist](../a-tyre-fights-a-slide-that-does-not-exist.md).

If the tyres of a heavy vessel of many parts fight a slide that does not exist, that vessel creeps when it is parked,
brakes on, and never stops. A crane of 33 t on the Mun, a tanker hanging from it, shows it on stock. With this mod, it
should stand still.

![The crane parked on the Mun, on stock, for fifteen minutes](../imgs/crane-sliding.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the crane of this page, time warped three hours for the light, then
brakes on, nothing touched, for fifteen minutes, played 120 times faster. The camera follows the crane and keeps its
heading: the ground slides under it, and the crane turns. It moves by 3.1 m, at 3.5 mm/s, and turns by 27°.*

The six wheels of the crane are read once a second through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): where they are on the Mun, whether their tyre
touches the ground, the load on it. Where the crane stands is the middle of its six wheels: its centre of mass swings
with the tanker.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1, KSP-Util-MCPServer, which plays the protocol, and [KSP Diag -
Suspension](https://github.com/lhervier/KSP-Diag-Suspension), which reads the tyres. Two installs: *on stock*, without
this mod; *with this mod*, as installed. Each run was played once on each.

## The protocol

1. Load the save.
2. Leave the brakes on and touch nothing for six minutes. The tanker swings under the crane during the first two; the
   next four tell whether the crane moves.

Both installs load
[`phantom-slide-parked-crane-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/phantom-slide/checking/parked-crane/phantom-slide-parked-crane-save-again.sfs.zip):
`SuspensionBounce Crane`, 112 parts on six TR-2L wheels, and a tanker of 19.5 t hanging from it, its landing legs
folded: nothing but the six tyres touches the ground. It is the save made without this mod
([`phantom-slide-parked-crane.sfs.zip`](../../../../ksp-auto-tests/wheels/phantom-slide/checking/parked-crane/phantom-slide-parked-crane.sfs.zip))
loaded once with this mod, its suspensions set, and saved again once the tanker has stopped swinging.

The suspensions are set in the *Suspensions* window of [Fixed Tuning](../../fixed-tuning/README.md), as a player does:
the crane told that it *carries its parent*, the tanker, then *Current* on both, for the mass they have now. Each wheel
is set for 5.6 t. The save keeps that setting, which only this mod reads: on stock, the wheels have the spring and the
damper the crane was saved with, set by hand (1.5 and 1.5). Everything else this mod wrote into the save is taken out.

## What it shows

| | on stock | with this mod |
|---|---|---|
| moved, the first 2 minutes | 149 mm | 4.8 mm |
| moved, the next 2 minutes | 153 mm | 0.07 mm |
| moved, the 2 minutes after | 152 mm | 0.01 mm |
| speed, the last 4 minutes | 1.27 mm/s | 0.0003 mm/s |
| towards, the last 4 minutes | 127° | |
| turned, the last 4 minutes | 0.38° | 0.00° |
| all six tyres on the ground | all the time | all the time |
| weight carried by the tyres | 81 % | 100 % |

**On stock**, the crane slides over the ground, brakes on, at the same speed and towards the same point from the first
minute to the last: it does not stop. Nearly eight centimetres a minute: nothing a player sees by looking at it, four
and a half metres an hour. The speed and the direction change from one load to the next: in the GIF above, after a
time warp, it slides nearly three times faster, another way.

**With this mod**, the crane settles by 5 mm while the tanker swings, then stands still: less than a tenth of a
millimetre in four minutes.

### The phantom velocities

After the six minutes, for ten seconds, how fast each wheel really moves, from where it is at each physics step, against
the velocity the physics gives for it, the one the tyres of KSP read. Sideways, towards the middle of the crane when
positive; *off by*, the second less the first, averaged over each 2 s, the least and the most.

| wheel | on stock: really moves | its velocity says | off by | with this mod: really moves | its velocity says | off by |
|---|---|---|---|---|---|---|
| one side, 1 | −0.77 mm/s | +1.23 | +1.96 to +2.05 | 0.000 mm/s | −0.76 | −0.76 |
| one side, 2 | −0.82 mm/s | −0.73 | +0.04 to +0.14 | 0.000 mm/s | +0.01 | +0.01 |
| one side, 3 | −0.86 mm/s | +0.93 | +1.76 to +1.84 | 0.000 mm/s | −0.63 | −0.63 |
| other side, 1 | +0.78 mm/s | +0.40 | −0.43 to −0.33 | 0.000 mm/s | −1.75 | −1.75 |
| other side, 2 | +0.82 mm/s | +0.65 | −0.22 to −0.12 | 0.000 mm/s | −0.01 | −0.01 |
| other side, 3 | +0.87 mm/s | +1.38 | +0.42 to +0.58 | 0.000 mm/s | −1.67 | −1.67 |

**The velocities lie on both installs**, by a steady amount. With this mod it shows bare: no wheel moves, and four of
them are said to slide. This mod leaves these velocities as they are and gives the tyres the real motion instead. On
stock, the crane also shakes, by a few mm/s from one step to the next, which only the averages see through.

### The tyres

Read once, at the end.

| wheel | on stock: load | compression | grip used | with this mod: load | compression | grip used |
|---|---|---|---|---|---|---|
| one side, 1 | 7.76 kN | 101 %, on its end-stop | 39 % | 10.61 kN | 37 % | 5 % |
| one side, 2 | 7.17 kN | 97 % | 24 % | 8.92 kN | 33 % | 5 % |
| one side, 3 | 6.96 kN | 93 % | 36 % | 7.19 kN | 28 % | 8 % |
| other side, 1 | 6.74 kN | 84 % | 23 % | 6.08 kN | 25 % | 5 % |
| other side, 2 | 7.59 kN | 93 % | 5 % | 9.17 kN | 33 % | 5 % |
| other side, 3 | 7.76 kN | 100 %, on its end-stop | 26 % | 12.21 kN | 41 % | 5 % |

No tyre is near the limit of its grip, on either install: the crane does not slide for lack of it.

This page checks this mod as a whole. On stock, the springs are so far down that two of the six suspensions rest on
their end-stops, and the tyres carry only 81 % of the crane's weight: [End-Stop Slide](../../end-stop-slide/README.md)
is at work too, and the slide measured here is not that of the phantom velocities alone.

## Played by a script

In [`ksp-auto-tests/wheels/phantom-slide/automation/`](../../../../ksp-auto-tests/wheels/phantom-slide/automation/),
after `_setup/setup.py` (steps 1 and 2 make the save this test loads): `parked-crane/setup.py --install stock` (or
`fix`), then `parked-crane/run.py --install stock --log parked-crane-stock.log.gz > parked-crane-stock.txt`;
`extract.py` writes one row per stage (the first 2 minutes, the next 2, the 2 after) and one per wheel, from the raw
log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`) checks them, one PASS or FAIL per
claim: the crane keeps its 112 parts and its six tyres on the ground; on stock, it slides by more than 40 mm in each
of the last two stages, the same way within 20°; with this mod, by less than 2 mm in each, no wheel moving sideways by
more than 0.05 mm/s and no tyre using more than a quarter of its grip; on both, on each side of the crane, a wheel
whose velocity is off its motion by more than 0.3 mm/s, the same way in each 2 s.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/phantom-slide/checking/parked-crane/`](../../../../ksp-auto-tests/wheels/phantom-slide/checking/parked-crane/):
`parked-crane-stock` and `parked-crane-fix` (`.txt`, `.log.gz`).
