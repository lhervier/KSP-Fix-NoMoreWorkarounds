# Docking Wheel Jump Fix

**⚠️ Not finished yet.** This is a new fix, not a finished mod. The code and the conclusions on this page can still
change.

A fix for stock KSP 1.12: one Harmony patch, in one source file. Here is what it fixes:

> **In KSP, a vessel standing on its landing legs jumps when it docks to another vessel.** It rises on its legs the
> moment the docking completes, then settles back.

The cause: at a docking, and at an undocking, the game rebuilds the wheel of every wheel and leg of both vessels. The
rebuilt wheel starts with no spring and with its rest point at half its travel, and the wheel library brings that rest
point back slowly: for some twenty physics steps, each leg pushes the vessel up. This mod gives the rebuilt wheel its
spring, its damper and its rest point back right away.

Three other things move a landed vessel at a docking, which this mod does not change:

- **The docking ports' pull.** Before the docking, the ports pull the two vessels together, and a vessel standing on
  its wheels slides towards the other on its tyres, then springs back once docked:
  [Wheel Creep Fix](https://github.com/lhervier/KSP-Fix-WheelCreep) gives the tyres the static grip that holds it.
- **The springs sized for the whole vessel.** After the docking, the game sizes each wheel's spring from the weight of
  the whole docked vessel, a base anchored to the ground included, and a rover docked to such a base stays raised:
  [Suspension Bounce Fix](https://github.com/lhervier/KSP-Fix-SuspensionBounce) lets the player set the springs, which
  nothing changes afterwards.
- **The docking's own alignment.** As the ports dock, the game moves one of the two vessels so that its port sits
  exactly on the other's, closing the few centimetres and the small angle the ports still had between them. A vessel
  standing on the ground is moved with it, and can be pushed into the ground:
  [Docking Snap Fix](https://github.com/lhervier/KSP-Fix-DockingSnap) docks the two vessels where they stand, and lets
  the player close the gap between the ports afterwards.

None of these three is needed to see the jump. They move the landed vessel too, which makes the jump harder to read,
but it is large enough to show anyway. The save below plays it with Suspension Bounce Fix and with the ports' pull set
to 0, so that, besides the jump, only the docking's own alignment moves the lander.

**How this was made.** The investigation and the code were written with Claude, Anthropic's AI assistant.
Everything here was reviewed and validated by a human — me. I am saying so up front, because contributions made with
an AI deserve a closer look than others, and because some people would rather stop reading here. That look should be
quick: the stock code involved is named and quoted on this page, and the fix is a single file of about a hundred
lines.

## Seeing it

| `enabled = false` in the `DockingWheelJump` node | This mod |
|---|---|
| ![The lander docked by the piston, the fix off](imgs/docking.gif) | ![The lander docked by the piston, the fix on](imgs/docking-modded.gif) |

*The save and the steps below, filmed with this mod installed: on the left with `enabled = false` in the `DockingWheelJump` node, on the
right as it comes.*

The save [diag/DockingWheelJumpMinmus.sfs](../../../ksp-auto-tests/docking/docking-wheel-jump/DockingWheelJumpMinmus.sfs) holds a lander, an empty Kerbodyne S3-3600
on four LT-2 legs, standing on a lake of Minmus, and a base standing 4 m away: a full FL-TX1800 with a 3PT telescoping
piston on its side, out 3.19 m, a Clamp-O-Tron at the end of the piston, facing the lander's own 80 cm away. Both
ports' acquire force is set to 0 in the save: nothing pulls the lander towards the base, the piston alone brings the
two ports together. It needs the Breaking Ground (the piston) and Making History (the FL-TX1800) expansions.

The install: KSP 1.12.5, KSP Community Fixes, and
[Suspension Bounce Fix](https://github.com/lhervier/KSP-Fix-SuspensionBounce), which keeps the legs' springs as they
were set: without it, the game sizes them anew from the weight of the base after the docking, and the lander stays
raised (see the opening of this page).
[Terrain Precision Fix](https://github.com/lhervier/KSP-Fix-TerrainPrecision) and
[AutoStrut Fix](https://github.com/lhervier/KSP-Fix-AutoStrut) were installed too.

1. Copy the save into the folder of a sandbox game, and load it.
2. Wait a few seconds, until the lander stands still on its legs.
3. Open the part action window of the piston, and drag its *Target Extension* to the end. The save limits the piston to
   3.98 m, at a *Traverse Rate* of 0.5: it stops with the two ports less than 6 cm apart, close enough for them to dock
   without the piston pushing the lander.
4. Watch the lander as the ports dock.

Played two ways, [KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension) recording the legs from the
docking on:

- **With this mod, `enabled = false` in the `DockingWheelJump` node** in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, which
  leaves the game's handlers as they are: the lander rises on its legs at the docking, then settles back. The legs
  read 34 % of their travel at the first step, then extend to between 12 and 22 % within a
  second.
- **With this mod**: the lander does not rise. The legs stay at 31 to 34 % of their travel, and `KSP.log` has, at
  the docking, one line per leg:

  ```
  [KSPFixDockingWheelJump] [DEBUG] landingLeg1-2 #3166387187: wheel collider rebuilt by a docking, spring 1.54 and rest point 0.106 given back
  ```

  (at `logLevel = Debug` in the same file). What is left is the docking itself, which brings the lander's port onto
  the base's.

## In the code

`ModuleWheelBase.onDockingComplete`, called on every wheel of both vessels, throws the wheel's collider away and builds
a new one, then sets its spring to zero (`onVesselUndocking` does the same):

```csharp
InopWheelCollider(inop: true, force: true);
InopWheelCollider(inop: false, force: true);
wheel.wheelCollider.springRate = 0f;
```

The new `WheelCollider` has Unity's default spring, its rest point (`targetPosition`) at half the travel.
`VehiclePhysics.VPWheelCollider` then moves the rest point towards the one it works out from the wheel's weight, but by
`springSlerpRate`, 0.02 of the travel, a step at most:

```csharp
suspensionSpring.targetPosition = Mathf.Clamp(sprungForce / suspensionSpring.spring / wheelCol.suspensionDistance, 0.1f, 1f);
...
if (Mathf.Abs(suspensionSpring.targetPosition - currentSpring.targetPosition) > springSlerpRate)
{
    if (currentSpring.targetPosition > suspensionSpring.targetPosition)
    {
        suspensionSpring.targetPosition = currentSpring.targetPosition - springSlerpRate;
    }
    ...
}
```

## In the code of the mod

Everything is in [DockingWheelReset.cs](../../../Src/Docking/DockingWheelJump/DockingWheelReset.cs). A postfix of both handlers, on each wheel
whose spring they set to zero, writes back the spring and the damper the suspension had (`ModuleWheelSuspension`'s
`spring` and `damper`), and gives the new `WheelCollider` the rest point `VPWheelCollider` aims at for them:

```csharp
float sprungForce = sprungMass * gravity;
JointSpring joint = collider.suspensionSpring;
joint.spring = Mathf.Max(spring, sprungForce / travel, 0.1f);
...
joint.targetPosition = Mathf.Clamp(sprungForce / joint.spring / travel, 0.1f, 1f);
collider.suspensionSpring = joint;
```

## Work in progress

- **Wheels.** The game rebuilds wheels at a docking as it rebuilds legs, but a rover on four TR-2L wheels, docked on
  Kerbin to a base the same way with `enabled = false` in the `DockingWheelJump` node, did not jump: its wheels carried less weight for a
  few steps, then as much as before. Dock a rover standing on other wheels, with the fix off then on, and watch its
  height.
- **Undocking.** The game rebuilds the wheels at an undocking too; no jump has been seen there, with or without this
  mod: undock a landed vessel, and watch its height.

## Installing

Part of [No More Workarounds](../../../README.md): installed with it, see [Installing](../../../README.md#installing).
On by default; its node of the settings turns it off ([Settings](#settings)).
## Settings

Its `DockingWheelJump` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Gives the wheels the game rebuilds when two vessels dock or undock their spring back at once. On stock, they
// recover it over some twenty physics steps, pushing a landed vessel up meanwhile.
// At Debug, one line for each wheel whose spring the fix gives back after a docking.
DockingWheelJump
{
    enabled = true
    logLevel = Info
}
```
