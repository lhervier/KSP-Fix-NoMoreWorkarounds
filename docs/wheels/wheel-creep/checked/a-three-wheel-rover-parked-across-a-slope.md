# A three-wheel rover parked across a slope

Part of [No More Workarounds](../../../../README.md#wheels), [Checked](../README.md#checked):
[the second culprit](../a-tyre-has-no-static-grip.md), a tyre has no static grip.

## The save

[diag/WheelCreepTrikeEve.sfs](../../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepTrikeEve.sfs): `WheelCreep Trike`, a rover of about 200 kg on three
RoveMax S2 wheels, one in the middle of one axle and two on the other, parked on Eve across a slope of 3°, brakes on.
Nothing but its three tyres touches the ground. Copy the save into the folder of a sandbox game, under `saves`.

## By hand

1. Load the save from the quickload menu (Alt+F9 by default).
2. Leave the brakes on and touch nothing. Read the heading on the navball a few seconds after loading, then again ten
   minutes later.

[KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension) shows, in its window, that the three
suspensions carry all the weight pressing on the ground, the pull down the slope the tyres hold, and the rover's speed
over the ground.

## What it shows

Played once in each of three installs, all with KSP 1.12.5, KSP Community Fixes, the Ground fixes,
Auto Strut Fix, Fixed Tuning, Damper Bounce and End-Stop Slide: without this fix; with this fix and `staticGrip = false`
in its
`settings.cfg`, which turns off the fix of this culprit only; with this fix and its default settings. The heading is
the navball's, read through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) (its tool `get_state`)
12 s after loading, then 5 and 10 minutes later; the speed is KSP Diag - Suspension's, at the end.

| | Without this fix | `staticGrip = false` | This fix |
|---|---|---|---|
| Heading 12 s after loading | 71.48° | 71.48° | 71.58° |
| Turned over the next 5 minutes | −1.28° | −1.25° | −0.0005° |
| Turned over the 5 minutes after | −1.30° | −1.27° | +0.0001° |
| Navball, 12 s after loading → 10 minutes later | 071° → 069° | 071° → 069° | 072° → 072° |
| Speed over the ground at the end | 0.07 mm/s | 0.06 mm/s | 0.01 mm/s |

In all three, the suspensions carry all the weight pressing on the ground, and the tyres hold a pull down the slope of
0.18 kN, under 6 % of what each could hold. Without this fix, the rover turns on itself at a steady rate, brakes on,
and does not stop. Turning off only this culprit's fix changes nothing: the phantom velocities of the
[first culprit](../a-tyre-fights-a-slide-that-does-not-exist.md) are not what moves it. With this fix, the rover
stands still from the moment it loads.
