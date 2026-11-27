# No More Workarounds

**⚠️ Work in progress.** The fixes have been gathered here from their own repositories; this page is not finished
yet.

A pack of fixes for stock KSP 1.12, on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes):
the bugs players keep working around, fixed one by one, each with its own switch in
`GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`.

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
