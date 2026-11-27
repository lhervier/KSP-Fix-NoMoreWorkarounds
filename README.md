# No More Workarounds

**⚠️ Work in progress.** The fixes have been gathered here from their own repositories; this page is not finished
yet.

A pack of fixes for stock KSP 1.12, on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes):
the bugs players keep working around, fixed one by one, each with its own switch in
`GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`.

## Why this mod

What follows is told again, in more detail, in the pages of the fixes. It is repeated here on purpose: this page
alone should say what you take on by installing the mod.

### It makes some mods unnecessary: a tribute to Parking Brake

[Parking Brake](https://github.com/jarosm/KSP-ParkingBrake) is a great mod. For years, it is the one I used to make
the world of KSP hold still: it sets the speed of every part of a braked vessel back to zero at every physics step,
and a parked rover, a base on its legs or a lander stays where it is. But it treats the symptoms. This mod goes after
their causes, one by one: the ground that moves at every load ([Terrain](docs/ground/terrain/README.md)), the weight
the game takes away or fakes when physics starts ([Physics Easing](docs/base/physics-easing/README.md),
[Lone Part Mass](docs/base/lone-parts/README.md)), the springs the game sets from a load it cannot compute
([Fixed Tuning](docs/wheels/fixed-tuning/README.md)), the dampers that throw a wheel back
([Damper Bounce](docs/wheels/damper-bounce/README.md)), the tyres that misread their own slide
([Wheel Creep](docs/wheels/wheel-creep/README.md))...

With the causes fixed, Parking Brake has nothing left to hold, and the two do not work together: setting the speeds
back to zero at every step, under the springs of Fixed Tuning, makes a vessel loaded off its resting height rock a
little harder at each step, until it leaves the ground. Remove Parking Brake when you install this mod. Thank you
for those years of stable bases.

### It changes how some stock objects are organised

To place the statics (the KSC buildings, the launch sites) in double precision, the
[Statics](docs/ground/statics/README.md) fix takes them out of the terrain sphere they hang from; the
[Scatter](docs/ground/scatter/README.md) and [Rocs](docs/ground/rocs/README.md) fixes move the objects that hold the
rocks, the grass and the surface features. A mod that looks for those objects where stock puts them can break. Two
did:

- [Kopernicus](https://github.com/Kopernicus/Kopernicus), which Real Solar System runs on: its fix of the flags at
  the KSC ([the flag fix](docs/ground/statics/limits/kopernicus/the-flag-fix.md));
- [Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs): its group editor
  ([the group editor](docs/ground/statics/limits/kerbal-konstructs/the-group-editor.md)).

When they are installed, both are patched (the `KopernicusCompat` and `KerbalKonstructsCompat` nodes of the
settings). Their pages give the small change in each mod's own code that would make the patch unnecessary; it will be
proposed to them as a pull request if this mod finds its players. The fixes of the ground were tried with Kopernicus,
Kerbal Konstructs, Real Solar System, Parallax and BurstPQS; other mods were not: if one misbehaves around rocks,
grass or trees, turn the Scatter fix off.

### It changes the gameplay, on purpose

Two fixes do not give you the stock game minus a bug: they change how you play.

**Docking: [Docking Snap](docs/docking/docking-snap/README.md).** When two ports capture each other, KSP closes the
gap between them at once, by turning a whole vessel around its root. A few degrees at the ports are a metre or more
at the far end of a long vessel, and a vessel standing on the ground goes into it:

![How the stock docking can put a vessel into the ground, and what Docking Snap does instead](docs/docking/docking-snap/imgs/stock-snap.svg)

With Docking Snap, the two vessels dock where they stand, and you close the gap yourself, slowly, with the **Align
ports** switch of the port: the physics has the time to move what can move (an arm, a suspension). That is also how
real docking systems work: a soft capture first, holding the vessels as they come, then a hard dock once they are
aligned.

**Suspensions: [Fixed Tuning](docs/wheels/fixed-tuning/README.md).** KSP sets the spring of every wheel and landing
leg at every physics step, from the vessel's mass shared among the wheels on the ground. That only works while the
wheels alone carry the vessel. As soon as something else carries part of it (a base the rover is docked to, standing
on its own legs; more wheels on uneven ground than needed to stand), how much each wheel carries can no longer be
computed from the masses: it depends on how far each spring was already pushed in, on the vessel's history. Engineers
call such a support *statically indeterminate*: the case cannot be computed. KSP computes it anyway, wrongly, and the
springs it sets push the vessel around: a lander docked to an anchored base rises on its legs, rovers bounce, and the
springs, set again at every step, feed oscillations.

Real suspensions mostly avoid it: a coil spring has a fixed stiffness. The ones that adjust to the load, as KSP does,
are the height-levelling air suspensions, and they have the same flaw: a lorry trailer backed against a loading dock
keeps re-levelling against a support it cannot move as it is loaded, and rises or sinks against the dock; such
trailers have a valve to let the air out before loading.

So Fixed Tuning hands the springs to you: each suspension has its spring, in kN/m, and its damping ratio, and nothing
changes them behind your back. A window, from the toolbar, computes them for you, for a body and a mass, in the
editor or in flight, and levels a vessel standing on the ground: the same idea as what KSP does at every step, done
once, when you ask. [Damper Bounce](docs/wheels/damper-bounce/README.md) and
[End-Stop Slide](docs/wheels/end-stop-slide/README.md) take care of the rest of the bouncing.

### It costs some performance

The suspension fixes read each vessel as one rigid body and hold its wheels on their end-stops, at every physics step:
more work than the stock wheels do, but it works. Their own measure, on an older desktop, adds about 0.05 ms per
physics step to a rover driving on flat ground, about 0.2 ms to a crane of 112 parts at rest, and about 0.3 ms to the
same crane resting on its end-stops ([Performance](docs/common/vessel-bodies/performance.md)). In return: no more
rovers bouncing on Eve, no more rovers sliding on the regolith of the Mun. The fix of the terrain costs nothing a frame
shows ([Performance](docs/common/performance.md)). A full campaign of the whole pack with
[KSPProfiler](https://github.com/KSPModdingLibs/KSPProfiler) is still to be played.

### It documents the bugs

This mod is not only a set of fixes. For each bug, its page says what goes wrong and why it matters, shows the stock
code at fault, and gives a protocol to **reproduce** it, played by hand or by script: the scripts under
[ksp-auto-tests/](ksp-auto-tests/) drive the game through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), without the fix and with it. It is first of all
a documentation of the bugs of KSP, and of their causes.

### It is open to KSP Community Fixes

These fixes are at the disposal of the [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes)
team, and some are already proposed there: the twist limit of rebuilt autostruts
([pull request #465](https://github.com/KSPModdingLibs/KSPCommunityFixes/pull/465)), the rotation of docking ports
([pull request #467](https://github.com/KSPModdingLibs/KSPCommunityFixes/pull/467)), the moving ground
([issue #440](https://github.com/KSPModdingLibs/KSPCommunityFixes/issues/440)). When KSP Community Fixes takes a fix,
it leaves this pack. But KSP Community Fixes keeps out, by its own rules, the patches that change how the stock game
behaves. This mod has another aim: let players play without working around these bugs, even when fixing them changes
the game.

### Next: KSP 1.13

The mod targets KSP 1.12.5. Its next step is [KSP 1.13, KSP Retooled](https://github.com/KSP1Retooled/retooled), the
community continuation of KSP 1.

## The fixes

Each fix has its page, named after its node in the settings; a service is code several fixes share, without a
switch of its own.

- **Base**, the fixes others build on: [Physics Easing](docs/base/physics-easing/README.md),
  [Auto Strut](docs/base/auto-strut/README.md), [Auto Strut Pivot](docs/base/auto-strut-pivot/README.md),
  [Lone Part Mass](docs/base/lone-parts/README.md).
- **[Ground](docs/ground/README.md)**: [Terrain](docs/ground/terrain/README.md),
  [Statics](docs/ground/statics/README.md), [Scatter](docs/ground/scatter/README.md),
  [Rocs](docs/ground/rocs/README.md); how KSP builds the ground:
  [How KSP builds the ground](docs/ground/how-ksp-builds-the-ground/README.md).
- **Construction**, EVA construction and the ground anchor:
  [Construction Buttons](docs/construction/construction-buttons/README.md),
  [Construction Collider](docs/construction/construction-collider/README.md),
  [Construction Ground](docs/construction/construction-ground/README.md),
  [Construction Laser](docs/construction/construction-laser/README.md),
  [Construction Panel Hover](docs/construction/construction-panel-hover/README.md),
  [Construction Selection Sag](docs/construction/construction-selection-sag/README.md),
  [Construction Toolbar](docs/construction/construction-toolbar/README.md),
  [Construction Warp Fall](docs/construction/construction-warp-fall/README.md),
  [Ground Anchor](docs/construction/ground-anchor/README.md).
- **[Wheels](docs/wheels/README.md)**: [Fixed Tuning](docs/wheels/fixed-tuning/README.md),
  [Damper Bounce](docs/wheels/damper-bounce/README.md), [End-Stop Slide](docs/wheels/end-stop-slide/README.md),
  [Wheel Creep](docs/wheels/wheel-creep/README.md), [Terrain Grip](docs/wheels/terrain-grip/README.md); how KSP
  sets a suspension: [How KSP sets a suspension](docs/wheels/how-ksp-sets-a-suspension/README.md).
- **Docking**: [Docking Snap](docs/docking/docking-snap/README.md),
  [Docking Wheel Jump](docs/docking/docking-wheel-jump/README.md),
  [Resource Transfer](docs/docking/resource-transfer/README.md).
- **Robotics**: [Robotics Load Shift](docs/robotics/robotics-load-shift/README.md),
  [Robotics Loose Lock](docs/robotics/robotics-loose-lock/README.md),
  [Robotics Menu Refresh](docs/robotics/robotics-menu-refresh/README.md),
  [Robotics Servo Lock](docs/robotics/robotics-servo-lock/README.md),
  [Robotics Strut Drift](docs/robotics/robotics-strut-drift/README.md),
  [Robotics Tip Gap](docs/robotics/robotics-tip-gap/README.md),
  [Robotics Travel Snap](docs/robotics/robotics-travel-snap/README.md).
- **Interface**: [Brakes Button](docs/interface/brakes-button/README.md),
  [Map Filter](docs/interface/map-filter/README.md),
  [Map Icon Circling](docs/interface/map-icon-circling/README.md),
  [Tracking Selection](docs/interface/tracking-selection/README.md).
- **Off-rails**: [Landed Shape](docs/off-rails/landed-shape/README.md).
- **[Common](docs/common/README.md)**, the services: [Planet Frame](docs/common/planet-frame/README.md),
  [Vessel Bodies](docs/common/vessel-bodies/README.md).
- **Compat**, the patches to other mods: `KopernicusCompat`, `KerbalKonstructsCompat` and `BurstPQSCompat`,
  described with the [statics](docs/ground/statics/README.md) and the [terrain](docs/ground/terrain/README.md).

## Installing

Requires KSP 1.12, [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes),
[HarmonyKSP](https://github.com/KSPModdingLibs/HarmonyKSP) (the usual `GameData/000_Harmony`, also installed by KSP
Community Fixes) and [ModuleManager](https://github.com/sarbian/ModuleManager), which gives every docking port and
every suspension the module of its fix.

Copy `GameData/KSPFixNoMoreWorkarounds` into the `GameData` folder of KSP. Every fix is on by default.

Each fix was a mod of its own before: **remove every `GameData/KSPFix...` folder of those mods** (such as
`KSPFixTerrainPrecision`, `KSPFixConstructionGround` or `KSPFixAutoStrut`), or their patches would be applied twice.

**Not compatible with [Parking Brake](https://github.com/jarosm/KSP-ParkingBrake)**: remove it from `GameData`. The
[wheels](docs/wheels/README.md#installing) say why.

## Settings

`GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg` is read once, when KSP starts: quit KSP, edit the file,
start KSP again. It has one node per fix, named after it, grouped as above:

```
RoboticsLoadShift
{
    enabled = true
    logLevel = Info
}
```

- `enabled` turns the fix on (`true`, the default) or off (`false`): off, the fix installs nothing, and that part of
  the game behaves as on stock.
- `logLevel` says how much the fix writes to `KSP.log`: `Error`, `Warning`, `Info` (the default), `Debug` or
  `Trace`. Each fix's lines start with `[NMW/<its node>]`.
- A fix with several patches, or with values of its own, has them in its node too, under `enabled`.
- A service has a node without `enabled`: it runs whenever a fix that needs it does.

Each node is described, with what its values do, in the comments of the file and in the *Settings* chapter of its
fix's page. A missing node or value keeps the default.

## Building

Set `KSPDIR` to the folder of a KSP install with Harmony in its `GameData`, then run `build.bat`: it compiles
`GameData/KSPFixNoMoreWorkarounds/KSPFixNoMoreWorkarounds.dll`. Installing is up to you.

The saves and scripts that check each fix are under [ksp-auto-tests/](ksp-auto-tests/), in the same groups as the
pages.

## License

MIT, see [LICENSE](LICENSE).
