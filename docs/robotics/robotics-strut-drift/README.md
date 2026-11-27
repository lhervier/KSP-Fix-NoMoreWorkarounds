# Robotics Strut Drift Fix

**⚠️ Not finished yet.** This is a new fix, not a finished mod. The code and the conclusions on this page can still change.

A fix for stock KSP 1.12, kept as small as possible: two Harmony patches, each in its own source file. It is a mod of
its own, built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run. Here is what it fixes:

> **A strut across robotic parts comes loose a little more at each load.** A strut ties together two arms built of
> hinges; each time the game is saved and loaded, its end hooks a bit further from the part it was attached to, until
> it hangs in empty space or inside the part, and the arms it should hold take a new shape at each load.

<img src="imgs/strut-drift.gif" width="640" alt="Two arms of hinges on the launch pad, an FL-T400 tank at the end of the upper one, an FL-T200 at the end of the lower one, a strut between them; one image per load, from the start to the eighth reload: the arms take a new shape at each load and the end of the strut moves off the FL-T200">

*KSP 1.12 with KSP Community Fixes and Terrain Precision Fix, without this mod, the protocol of
[Checking the culprit](#checking-the-culprit): one image per load, 15 seconds after the vessel is released.*

The strut saves its end as it was when it was built, while the robotic parts it spans save the shape they bend into
under load; the two no longer agree, and the joint of the strut is rebuilt on the bent shape: see
[The culprit](#the-culprit). This mod saves the end where it meets its target, and keeps the joint on the shape it was
first built on. It is
[issue #101 of KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes/issues/101).

**How this was made.** The investigation and the code were written with Claude, Anthropic's AI
assistant. Everything here was reviewed and validated by a human — me. I am saying so up front, because
contributions made with an AI deserve a closer look than others, and because some people would rather
stop reading here. That look should be quick: the stock code involved is named on this page, and the fix is two
patches, in two source files you can read in a few minutes.

## Why it matters

A strut is the usual way to stiffen a robotic build: two arms that carry a load, a crane braced against its base, a
folding structure locked in place. That is exactly the case that goes wrong: the robotic parts bend a little under
their load, KSP Community Fixes saves that bent shape so that the vessel loads as it was left, and the strut, which
does not follow, hooks further away at each load.

It shows slowly. The first loads look fine; after a few, the end of the strut is visibly off the part it was attached
to, and the arms it was holding sag or twist, each load giving them a new shape. The gap never closes by itself: each
save keeps it, and the next load adds to it.

## The culprit

A strut, like a fuel line, is a `CompoundPart`. `CompoundPart.OnSave` writes its end, `pos`, `rot` and `dir`, in the
frame of the strut itself:

```csharp
// CompoundPart.OnSave (KSP 1.12)
node.AddValue("pos", KSPUtil.WriteVector(targetPosition));
node.AddValue("rot", KSPUtil.WriteQuaternion(targetRotation));
node.AddValue("dir", KSPUtil.WriteVector(direction));
```

`targetPosition` is set when the strut is built, in the editor, and never updated in flight. When the vessel loads,
while it is still packed, `CompoundPart.UpdateWorldValues` turns that end into an anchor on the target part, from the
poses the parts are given at load, the ones the save holds:

```csharp
// CompoundPart.UpdateWorldValues (KSP 1.12)
wTgtPos = target.transform.InverseTransformPoint(transform.TransformPoint(targetPosition));
```

On stock KSP, those poses are the editor's, and the end always meets its target. KSP Community Fixes `RoboticsDrift`
makes the saved poses follow the robotic parts, the bending they take under load included, so that the vessel loads
in the shape it was left in. The end saved in the editor frame then no longer falls on the target: the anchor is put
where it falls, a little off, and the next save keeps the new shape with the same old end. The gap grows with each
load.

The joint that holds the strut, created by `CModuleStrut.OnTargetSet` through `PartJoint.Create`, has a second effect.
A joint holds its two parts at the pose they had when it was created. Rebuilt at each load on the saved, bent shape,
it takes that bent shape as its rest shape: the tension it held is lost, and the robotic parts of a loop closed by the
strut settle somewhere else, which the next save keeps.

## Checking the culprit

KSP 1.12.5 with the Breaking Ground expansion, [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes)
1.41.1 and [Terrain Precision Fix](https://github.com/lhervier/KSP-Fix-TerrainPrecision). The last one is what keeps
the launch pad still at load: without it, the vessel gets a jolt each time it loads, which bends the arms by itself.
Copy [strut-drift.sfs](../../../ksp-auto-tests/robotics/robotics-strut-drift/strut-drift.sfs) into the folder of a sandbox game and load it. One vessel stands on the
launch pad:

- **Test101-Charnieres**: two arms of four G-11 hinges each, motors at full torque, target angle 0, unlocked. The first
  arm carries an FL-T400 tank, the second an FL-T200 tank; an EAS-4 strut goes from one tank to the other, closing the
  loop.

Then, by hand, eight times:

1. Wait 15 seconds after the vessel is released.
2. Quicksave (F5), then quickload (F9).

Look at the end of the strut on the FL-T200 after each load.

| Without this mod | With this mod |
|---|---|
| <img src="imgs/strut-drift.gif" width="400" alt="Without this mod, one image per load: the arms take a new shape at each load and the end of the strut moves off the FL-T200"> | <img src="imgs/strut-drift-modded.gif" width="400" alt="With this mod, one image per load: the arms keep their shape and the end of the strut stays on the FL-T200"> |

*Same save, same steps; one image per load, 15 seconds after the vessel is released, the camera on the FL-T200.*

- **Without this mod:** the end of the strut moves off the FL-T200, and the arms take a different shape each time;
  the upper arm ends up sagging.
- **With this mod:** the end of the strut stays on the FL-T200, and the arms keep their shape. They can still settle a
  little differently from one load to the next on another try (see [Limits](#limits)), but the strut keeps them
  together and the shape does not drift.

At `Debug` (see [Settings](#settings)), `KSP.log` gets one line each time the game is saved, for each strut whose end
the mod moves, with the distance:

```
[KSPFixRoboticsStrutDrift] [DEBUG] End of strutConnector (…) on fuelTankSmall (…) of Test101-Charnieres saved 74.6 mm from where it would have been
```

and one line each time the joint of a strut is rebuilt on its rest shape:

```
[KSPFixRoboticsStrutDrift] [DEBUG] Joint of strutConnector (…) from fuelTank to fuelTankSmall built on its rest shape; the target was 64.6 mm and 0.991° away from it
```

## The fix

Two patches, each with its switch in [Settings](#settings), both on by default.

- **`strutEndFollowsShape`.** A postfix on `CompoundPart.OnSave`, in flight, for a strut attached to a part of the same
  vessel: the end it writes, `pos`, `rot` and `dir`, is computed again so that it falls on the anchor on the target in
  the shape being saved. The strut in the game is not touched, only what is written. The next load then puts the end
  back where it was.
- **`strutKeepsRestShape`.** Patches on `CModuleStrut.OnTargetSet`, `CompoundPart.OnSave` and `CompoundPart.OnLoad`.
  When the joint of a strut is created, the mod notes the pose of its target relative to its root, the shape the joint
  rests on, and saves it with the strut. At the next load, just before KSP creates the joint, the target is put on that
  rest shape for an instant, then back where it was: the joint is built on its rest shape, and keeps the tension it
  held. On a vessel saved without the mod, the first creation uses the shape of the moment, as on stock.

Without robotic parts, the saved shape is the editor's, and both patches write back what stock KSP writes. Removing
the mod gives the stock behaviour back at the next load; the values it adds to the save are then ignored.

## Limits

- **A loop of robotic parts can still settle a little differently at each load.** A light robotic part held between
  heavy ones is much softer in PhysX than its settings say, and the solver stops wherever the slightest difference at
  load leads it. With this mod, the shape comes back near the saved one instead of drifting away; it does not stand
  perfectly still. Raising the solver iterations reduces this, at a cost on every
  physics step, which this mod does not take.

## Work in progress

What a player would see if this mod broke something, or what it should fix but was not checked yet, and how to try
it by hand, with the mod and without:

- **A fuel line across robotic parts**: its end should stay on its target from one load to the next, as a strut's
  does.
- **A strut across a rotation servo or a rotor**, and **a strut whose target is the moving side of a robotic part**:
  same.
- **A locked robotic part in a loop closed by a strut**: the loop should keep its shape from one load to the next.
- **Undocking, or losing a part**, on a vessel with a strut across robotic parts: the strut should stay attached as
  on stock.
- **A strut placed in EVA construction** on a vessel bent by its load, even without robotic parts: its end should stay
  on its target from one load to the next.

## Installing

Part of [No More Workarounds](../../../README.md): installed with it, see [Installing](../../../README.md#installing).
On by default; its node of the settings turns it off ([Settings](#settings)).

## Settings

Its `RoboticsStrutDrift` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Two patches on struts and fuel lines across robotic parts. strutEndFollowsShape saves the end of a strut or fuel
// line where it meets its target in the shape the vessel is saved with. Without it, a strut or fuel line across
// robotic parts bent by their load keeps the end it had when it was built, KSP Community Fixes RoboticsDrift saves
// the bent shape, and the strut hooks a little further from its target on each load. strutKeepsRestShape keeps the
// joint of a strut on the rest shape it was first built on, from one load to the next. Without it, the joint is
// rebuilt at each load on the shape the vessel was saved with, losing the tension it held: a strut closing a loop of
// robotic parts then lets the loop take a new shape at each load.
// At Debug, one line per strut or fuel line whose saved end the mod moves by a tenth of a millimetre or more, each
// time the game is saved.
RoboticsStrutDrift
{
    enabled = true
    logLevel = Info
    strutEndFollowsShape = true
    strutKeepsRestShape = true
}
```

- With `strutEndFollowsShape = false`, the end of a strut is saved as on stock.
- With `strutKeepsRestShape = false`, the joint of a strut is built on the shape of the moment, as on stock.
- At `Debug`, the fix writes one line per strut or fuel line whose saved end it moves by a tenth of a millimetre or
  more, each time the game is saved, and one line each time it builds the joint of a strut on its rest shape.
