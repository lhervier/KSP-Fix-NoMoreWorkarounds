# Checking the culprit: a trike parked across a slope

Part of [No More Workarounds](../../../../README.md#wheels), [Wheel Creep](../README.md#checked):
[a tyre has no static grip](../a-tyre-has-no-static-grip.md).

If a tyre has no static grip, a rover parked across a slope, brakes on, does not hold still: its tyres give way a
little at every physics step, and it creeps. A light rover on three wheels, parked on Eve, shows it as a slow turn on
itself. With this mod, it should stand still.

![The trike parked across a slope on Eve, for an hour, this fix turned off](../imgs/trike-turning.gif)

*KSP 1.12.5, KSP Community Fixes, this mod with `enabled = false` in its `WheelCreep` node: the save of this page,
brakes on, nothing touched, a screenshot every 15 s for an hour from three minutes after loading, played 360 times
faster. The heading on the navball, circled in red, goes from 071° to 055°.*

The heading of the trike is read on the navball through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), and its wheels at every few physics steps: where
they are, whether their tyre touches the ground, the load on it.

## Three installs, for once

The other pages of this mod compare stock with this mod. This one cannot: **on stock, the trike does not even stay on
its wheels.** Its suspensions are at the top of their travel when the save loads, and it bounces and goes over within
seconds: a defect other fixes of this mod take away, not this one. The slow turn this fix stops only shows once those
are fixed: it hides under them. So the page plays three installs, each with KSP Community Fixes 1.41.1:

- *on stock*, without this mod: what a player sees;
- *without this fix*, this mod with `enabled = false` in the `WheelCreep` node of its `settings.cfg`: the defect this
  fix stops;
- *with this mod*, as installed.

## The protocol

1. Load the save.
2. Leave the brakes on and touch nothing. The heading on the navball is read 12 s after the load, then 5 and 10
   minutes later.

On stock, the trike is over in seconds: its run stops 30 s after the load.

All three installs load
[`wheel-creep-parked-trike-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/wheel-creep/checking/parked-trike/wheel-creep-parked-trike-save-again.sfs.zip):
`WheelCreep Trike`, a rover of about 200 kg on three RoveMax S2 wheels, one in the middle of one axle and two on the
other, parked on Eve across a slope, brakes on. Nothing but its three tyres touches the ground. It is the save made
without this mod
([`wheel-creep-parked-trike.sfs.zip`](../../../../ksp-auto-tests/wheels/wheel-creep/checking/parked-trike/wheel-creep-parked-trike.sfs.zip))
loaded once with this mod, its suspensions set for the mass they carry (*Current*, in the *Suspensions* window of
[Fixed Tuning](../../fixed-tuning/README.md)), and saved again once the trike has come to rest. The save keeps that
setting, which only this mod reads; everything else this mod wrote into it is taken out.

## What it shows

| | on stock | without this fix | with this mod |
|---|---|---|---|
| goes over | after 7.1 s | never | never |
| heading 12 s after the load | | 71.547° | 71.567° |
| turned over the next 5 minutes | | −1.219° | 0.000° |
| turned over the 5 minutes after | | −1.236° | 0.000° |
| navball, 12 s after the load → 10 minutes later | | 072° → 069° | 072° → 072° |
| all three tyres on the ground | 5 % of the time | all the time | all the time |
| weight carried by the tyres | | 100 % | 100 % |

**On stock**, the trike bounces on its end-stops as it loads and goes over after 7 s: a player never
sees it creep.

**Without this fix**, the trike stands on its three tyres, which carry all its weight, and turns on itself, brakes on,
by a degree and a fifth every five minutes, at the same rate in both: it does not stop. About 15° an hour.

**With this mod**, it stands still from the moment it loads: less than a thousandth of a degree in ten minutes.

## Played by a script

In [`ksp-auto-tests/wheels/wheel-creep/automation/`](../../../../ksp-auto-tests/wheels/wheel-creep/automation/), after
`_setup/setup.py` (steps 1 and 2 make the save this test loads): `parked-trike/setup.py --install stock` (or `fix`, or
`fix-off`, which turns this fix off), then `parked-trike/run.py --install stock --log parked-trike-stock.log.gz >
parked-trike-stock.txt`; `extract.py` writes one row per stage (the first seconds, the next 5 minutes, the 5 minutes
after) from the raw log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`, `fix-off`)
checks them, one PASS or FAIL per claim: on stock, the trike going over within 30 s; without this fix, the three tyres
on the ground and carrying 95 to 105 % of the weight, the trike turning by more than 0.5° in each 5 minutes, the same
way; with this mod, the same tyres and weight, the trike turning by less than 0.02° in each 5 minutes.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/wheel-creep/checking/parked-trike/`](../../../../ksp-auto-tests/wheels/wheel-creep/checking/parked-trike/):
`parked-trike-stock`, `parked-trike-fix-off` and `parked-trike-fix` (`.txt`, `.log.gz`).
