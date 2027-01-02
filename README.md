# No More Workarounds

**It fixes bugs. Lots of them.** A pack of fixes for stock KSP 1.12, on top of
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): the bugs players keep working around, fixed
one by one, each with its own switch in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`.

## ⚠️ Some fixes change how you play

To fix some of these bugs, the mod has to change the gameplay. Know these before you install it.

**Suspensions: springs that hold still.** KSP sets the spring of every wheel and landing leg again at every physics step,
from a load it cannot compute: rovers bounce on Eve, and a rover docked to a base jumps up on its wheels. With this
mod, each spring is set once, for what its vessel weighs: by itself, or by you, with a window that does the maths.

**→ [The player's guide: springs](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/en/)**
([en français](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/fr/)): four short illustrated
pages, with animations to play with. The fixes behind it: [Wheels](#wheels).

**Docking: [Docking Snap](docs/docking/docking-snap/README.md).** When two ports capture each other, KSP closes the
gap between them at once, by turning a whole vessel around its root. A few degrees at the ports are a metre or more
at the far end of a long vessel, and a vessel standing on the ground goes into it:

![How the stock docking can put a vessel into the ground, and what Docking Snap does instead](docs/docking/docking-snap/imgs/stock-snap.svg)

With Docking Snap, the two vessels dock where they stand, and the gap then closes slowly, by itself, or when you ask
if you set the port to *Manual*: the physics has the time to move what can move (an arm, a suspension). That is also how
real docking systems work: a soft capture first, holding the vessels as they come, then a hard dock once they are
aligned.

## About this mod

**⚠️ Work in progress.** The fixes have been gathered here from their own repositories; this page is not finished
yet.

**A tribute to KSP Community Fixes.** This mod is not a competitor to
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): it is built on it, and every test on
these pages is played with it installed. Its patches are at the disposal of its team. But this mod allows itself what
a base every player installs cannot: it can break other mods, it costs some performance, and some of its fixes change
the gameplay, as told above. If it finds a fair number of players, the whole set of fixes will be offered to KSP
Community Fixes. As it is, sending them would only fill its issues, and with KSP 1.13 on its way, its team has other
work to do.

**How this was made.** The investigation and the code were written with Claude, Anthropic's AI assistant.
Everything here was reviewed and validated by a human — me — who very much enjoyed learning along the way how KSP
builds its ground, holds the parts of a craft together and sets its suspensions. I am saying so up front, because
contributions made with an AI deserve a closer look than others, and because some people would rather stop reading
here. That look is what the pages of the fixes are built for: each one names and quotes the stock code at fault, its
checks are read on the game's screen or in its log, most of them played by a public script on a stock install, and
most fixes are one or two short source files you can read in a few minutes.

## ⚠️ Read this before you jump in

What follows is told again, in more detail, in the pages of the fixes. It is repeated here on purpose: this page
alone should say what you take on by installing the mod.

### It does not work with Parking Brake: a tribute

[Parking Brake](https://github.com/jarosm/KSP-ParkingBrake) is a great mod. For years, it is the one I used to make
the world of KSP hold still: it sets the speed of every part of a braked vessel back to zero at every physics step,
and a parked rover, a base on its legs or a lander stays where it is. But it only treats the symptoms, and only while
the brake is on: it never could make a rover stand on Eve. Release the parking brake, and the rover was bouncing
again, breaking its wheels, out of control. This mod goes after the causes, one by one: the ground that moves at
every load ([Terrain](docs/ground/terrain/README.md)), the weight the game takes away or fakes when physics starts
([Physics Easing](docs/stock-workarounds/physics-easing/README.md), [Lone Part Mass](docs/stock-workarounds/lone-parts/README.md)), the springs
the game sets from a load it cannot compute ([Fixed Tuning](docs/wheels/fixed-tuning/README.md)), the dampers that
throw a wheel back ([Damper Bounce](docs/wheels/damper-bounce/README.md)), the tyres that misread their own slide
([Phantom Slide](docs/wheels/phantom-slide/README.md)), the tyres that cannot hold a parked rover
([Wheel Creep](docs/wheels/wheel-creep/README.md))...

KSP has workarounds of its own, put in by Squad to make the game hold still: it takes a vessel's weight away as
physics starts and brings it back slowly, and it makes a part lying alone weigh tonnes for 3 seconds. Like Parking
Brake, once the causes are fixed, they get in the way: [Physics Easing](docs/stock-workarounds/physics-easing/README.md) and
[Lone Part Mass](docs/stock-workarounds/lone-parts/README.md) take them out.

**The two do not work together: with Parking Brake installed, this mod does not work.** Setting the speeds back to
zero at every step, under the springs of Fixed Tuning, makes a vessel loaded off its resting height rock a little
harder at each step, until it leaves the ground. Remove Parking Brake when you install this mod.

### It changes how some stock objects are organised

So that the statics (the KSC buildings, the runway, the launch sites) come back at the same height at every load, the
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
proposed to them as a pull request if this mod finds its players. Real Solar System's own runway fix, a workaround
for a runway that moved under a craft, has nothing left to do with the statics fix: it is turned off (the
`RealSolarSystemCompat` node; [the runway fix](docs/ground/statics/non-regression/real-solar-system/the-runway-fix.md)).
The fixes of the ground were tried with Kopernicus,
Kerbal Konstructs, Real Solar System, Parallax and BurstPQS; other mods were not.

**If you find another mod it breaks, [open an issue](https://github.com/lhervier/KSP-Fix-NoMoreWorkarounds/issues)
right away**, and I will see whether it can be fixed. Meanwhile, if one misbehaves around rocks, grass or trees, turn
the Scatter fix off.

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

A few of these fixes are already proposed to
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): the twist limit of rebuilt autostruts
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

Each fix has its page: the bug, why it matters, the stock code at fault, the fix, and how to see it for yourself. Its
name is that of its node in the settings. *See it* opens the recording of the bug, in stock KSP, when its page has one.

### Stock workarounds: Squad's own, taken out

Squad put these in to make the game hold still, while the causes stayed. Once the ground and the suspensions
are fixed, they do more harm than good.

| Fix | The bug | |
|---|---|---|
| [Physics Easing](docs/stock-workarounds/physics-easing/README.md) | When physics starts on a landed vessel, or after a docking, KSP takes its weight away and brings it back over a few steps: a rover braked on a slope slips and turns as it loads. | |
| [Lone Part Mass](docs/stock-workarounds/lone-parts/README.md) | A wheel set down in EVA construction, or a part lying alone when you reload, flies off: KSP makes it weigh tonnes for 3 seconds. | [See it](docs/stock-workarounds/lone-parts/imgs/thesis.gif) |

### Ground

KSP builds the ground in single precision, in a frame that moves with your craft: at the scale of a planet, it
lands a few centimetres off, and differently at each load ([How KSP builds the
ground](docs/ground/how-ksp-builds-the-ground/README.md)). These fixes place the ground, the buildings, the rocks
and the surface features where their own coordinates say they are, the same way every time, and grow the
scatter the same wherever your craft has been. What they share, and the mods they were tried with: [the
ground](docs/ground/README.md).

| Fix | The bug | |
|---|---|---|
| [Terrain](docs/ground/terrain/README.md) | The ground under a craft is never built at the same height twice: what stands on it is set down a little off at every load. | |
| [Statics](docs/ground/statics/README.md) | The runway, the launchpad and the KSC buildings are never placed at the same height twice either, each apart from the ground beside it. | |
| [Scatter](docs/ground/scatter/README.md) | Rocks, grass and trees float above the ground or sink into it, and jump every 500 m as you drive. | |
| [Scatter Density](docs/ground/scatter-density/README.md) | Back from a beach, the trees and the grass around your craft are gone, until you load the game again. | |
| [Rocs](docs/ground/rocs/README.md) | Breaking Ground's surface features come back at another height at each load, and nudge whatever rests on them. | |

### Construction: EVA construction and the ground anchor

The construction mode of Breaking Ground, and the ground anchor: building a base on the ground, part by part,
without fighting the tools.

| Fix | The bug | |
|---|---|---|
| [Construction Ground](docs/construction/construction-ground/README.md) | Nothing stops a part you move into the ground; the damage shows at the next load. | |
| [Construction Drift](docs/construction/construction-drift/README.md) | A part you move, rotate or attach in EVA construction comes back off its place after a reload, and each further move or rotation takes it further. | |
| [Construction Snap](docs/construction/construction-snap/README.md) | With snapping on, a part jumps or turns the moment you click a handle of the gizmo in Absolute mode, before any drag. | |
| [Construction Collider](docs/construction/construction-collider/README.md) | A part switched between the Move and Rotate tools no longer collides with anything once released. | |
| [Construction Selection Sag](docs/construction/construction-selection-sag/README.md) | A vessel sags onto the part you select with the Move or Rotate tool. | [See it](docs/construction/construction-selection-sag/imgs/selection-sag.gif) |
| [Construction Warp Fall](docs/construction/construction-warp-fall/README.md) | Warping time with a part in hand makes the physicsless parts fall off. | [See it](docs/construction/construction-warp-fall/imgs/warp-fall.gif) |
| [Construction Laser](docs/construction/construction-laser/README.md) | In a game that is not in English, an engineer never welds. | [See it](docs/construction/construction-laser/imgs/laser.gif) |
| [Construction Panel Hover](docs/construction/construction-panel-hover/README.md) | A part in hand stays red everywhere after the mouse went over a window. | [See it](docs/construction/construction-panel-hover/imgs/panel-hover.gif) |
| [Construction Air Walk](docs/construction/construction-air-walk/README.md) | After picking or dropping a part while standing on a solar panel or a light, a kerbal walks on thin air once off the vessel. | [See it](docs/construction/construction-air-walk/imgs/air-walk.gif) |
| [Construction Toolbar](docs/construction/construction-toolbar/README.md) | A click on the Place tool warps time to the next morning. | [See it](docs/construction/construction-toolbar/imgs/toolbar.gif) |
| [Construction Buttons](docs/construction/construction-buttons/README.md) | Two buttons of the construction mode do not show the mode in use. | |
| [Ground Anchor](docs/construction/ground-anchor/README.md) | A ground anchor can never be left on the ground: each load raises the anchored base, and the anchor holds it in the air. | [See it](docs/construction/ground-anchor/imgs/ground-anchor.gif) |

### Wheels

Rovers and landers that bounce, slide or creep, on every body. How KSP sets a suspension, and why it goes
wrong: [How KSP sets a suspension](docs/wheels/how-ksp-sets-a-suspension/README.md); what the fixes of the
suspensions share: [the wheels](docs/wheels/README.md).

| Fix | The bug | |
|---|---|---|
| [Damper Bounce](docs/wheels/damper-bounce/README.md) | Dampers throw vessels off the ground: a light probe on the runway, a rover on Eve, light or heavy. | [See it](docs/wheels/damper-bounce/imgs/bulldozer-stock-eve.gif) |
| [End-Stop Slide](docs/wheels/end-stop-slide/README.md) | A rover resting on its end-stops slides, sideways on flat ground and down a slope, brakes on. | [See it](docs/wheels/end-stop-slide/imgs/rover.gif) |
| [Fixed Tuning](docs/wheels/fixed-tuning/README.md) | Suspensions throw light vessels off the ground, and push vessels up when something else carries them. | |
| [Phantom Slide](docs/wheels/phantom-slide/README.md) | A heavy vessel of many parts, parked on its wheels with its brakes on, creeps slowly sideways. | [See it](docs/wheels/phantom-slide/imgs/crane-sliding.gif) |
| [Wheel Creep](docs/wheels/wheel-creep/README.md) | A rover on its wheels never quite stands still: it creeps down a slope, and turns on itself as it comes to rest. | [See it](docs/wheels/wheel-creep/imgs/trike-turning.gif) |
| [Tyre Lag](docs/wheels/tyre-lag/README.md) | The LT-05 landing leg answers a slide a second late: a probe on it, struck from the side, slides as on ice, then its own tyres throw it back. | [See it](docs/wheels/tyre-lag/imgs/struck-probe.gif) |
| [Steering Scrub](docs/wheels/steering-scrub/README.md) | The wheels of a vessel do not steer around one point: a wide rover or a crane drags its tyres sideways as it turns. | [See it](docs/wheels/steering-scrub/imgs/axles.gif) |
| [Terrain Grip](docs/wheels/terrain-grip/README.md) | Every terrain is ice: wheels and landing legs slide on the regolith of the Mun as on a frozen lake. | [See it](docs/wheels/terrain-grip/imgs/legs-slide.gif) |
| [Suspension Colliders](docs/wheels/suspension-colliders/README.md) | A wheel lying alone on its side hops on its own suspension, and never comes to rest. | [See it](docs/wheels/suspension-colliders/imgs/wheel-bouncing.gif) |
| [Lifted Wheel Contact](docs/wheels/lifted-wheel-contact/README.md) | A wheel lying alone on the ground is saved, and listed by the tracking station, on a sub-orbital trajectory. | [See it](docs/wheels/lifted-wheel-contact/imgs/tracking-station-stock.jpg) |

### Docking

Docking two vessels, on the ground above all, without making either of them jump.

| Fix | The bug | |
|---|---|---|
| [Docking Snap](docs/docking/docking-snap/README.md) | When two vessels dock, KSP snaps one into line with the other at once, sometimes into the ground. | |
| [Docking Wheel Jump](docs/docking/docking-wheel-jump/README.md) | A vessel standing on its landing legs jumps when it docks. | [See it](docs/docking/docking-wheel-jump/imgs/docking.gif) |
| [Lost Undock Button](docs/docking/lost-undock-button/README.md) | Two vessels docked by two pairs of ports: undock the first pair, and nothing offers to undock the other. | [See it](docs/docking/lost-undock-button/imgs/undock-stock.gif) |
| [Resource Transfer](docs/docking/resource-transfer/README.md) | The In, Out and Stop buttons of a resource transfer do not always do what they say. | |

### Robotics

The robotic parts of Breaking Ground, across loads and time warp: what moves, what lets go, what locks up.

| Fix | The bug | |
|---|---|---|
| [Robotics Load Shift](docs/robotics/robotics-load-shift/README.md) | On load, a robotic part moves while its vessel is still on rails, and shifts the parts it carries. | |
| [Robotics Loose Lock](docs/robotics/robotics-loose-lock/README.md) | After a time warp, a locked robotic part can stop holding. | [See it](docs/robotics/robotics-loose-lock/imgs/robotics-loose.gif) |
| [Robotics Menu Refresh](docs/robotics/robotics-menu-refresh/README.md) | After a load, the window of a robotic part shows controls that do nothing. | [See it](docs/robotics/robotics-menu-refresh/imgs/hinge-stock.gif) |
| [Robotics Servo Lock](docs/robotics/robotics-servo-lock/README.md) | A hinge that stands still can refuse to lock. | [See it](docs/robotics/robotics-servo-lock/imgs/robotics-servo-lock.gif) |
| [Robotics Strut Drift](docs/robotics/robotics-strut-drift/README.md) | A strut across robotic parts comes loose a little more at each load. | [See it](docs/robotics/robotics-strut-drift/imgs/strut-drift.gif) |
| [Robotics Tip Gap](docs/robotics/robotics-tip-gap/README.md) | A part at the tip of a robotic part can hang away from it. | [See it](docs/robotics/robotics-tip-gap/imgs/tip-gap.gif) |
| [Robotics Travel Snap](docs/robotics/robotics-travel-snap/README.md) | A robotic part that was moving when you saved, or when time warp started, snaps when the game resumes. | [See it](docs/robotics/robotics-travel-snap/imgs/load-stock.gif) |
| [Auto Strut Pivot](docs/robotics/auto-strut-pivot/README.md) | A robotic part set to autostrut to the heaviest part can lock up. | [See it](docs/robotics/auto-strut-pivot/imgs/auto-strut-pivot.gif) |

### Interface

Clicks that do not reach what you click on, and what the screen shows wrong.

| Fix | The bug | |
|---|---|---|
| [Brakes Button](docs/interface/brakes-button/README.md) | A click on the lower left of the brakes button does nothing. | |
| [Map Filter](docs/interface/map-filter/README.md) | In the map view, a click on the tab of the vessel filters toggles a filter instead of opening them. | |
| [Map Icon Circling](docs/interface/map-icon-circling/README.md) | In time warp, the map icon of a landed vessel circles around its place. | [See it](docs/interface/map-icon-circling/imgs/circling.gif) |
| [Tracking Selection](docs/interface/tracking-selection/README.md) | In the tracking station, the top row of the list looks selected while nothing is, and a hidden vessel stays selected. | |

### Off-rails

When a vessel comes off rails (a load, the end of time warp, coming within 200 m of it), KSP rebuilds its
physics: what it rebuilds wrong shows there.

| Fix | The bug | |
|---|---|---|
| [Landed Shape](docs/off-rails/landed-shape/README.md) | A vessel standing on the ground jumps when physics starts on it: at load, when time warp stops, when you come within 200 m. | [See it](docs/off-rails/landed-shape/imgs/20-lander-minmus-warp-stock.gif) |
| [Auto Strut](docs/off-rails/auto-strut/README.md) | Autostruts rebuilt while a vessel is bent hold it bent. | [See it](docs/off-rails/auto-strut/imgs/why-bent-autostruts-matter/4-turning-on-the-spot.gif) |
| [Wheel Clearance](docs/off-rails/wheel-clearance/README.md) | A vessel on wheels can be set down with its wheels in the ground when physics starts on it. In stock, some landing gears sink a few centimetres and rise again; with ReStock, a rover from a contract is thrown into the air. | [See it](docs/off-rails/wheel-clearance/imgs/contract-rover.gif) |

### Common: the services

Code several fixes share, without a switch of their own ([what they share](docs/common/README.md)): [Vessel Bodies](docs/common/vessel-bodies/README.md) reads
each vessel as one rigid body for the fixes of the suspensions; [Planet Frame](docs/common/planet-frame/README.md)
places in double precision for the fixes of the ground.

### Compat: the patches to other mods

`KopernicusCompat` and `KerbalKonstructsCompat` patch these two mods, when they are installed, so that they cope
with the [Statics](docs/ground/statics/README.md) fix; `BurstPQSCompat` leaves BurstPQS the bodies it builds itself.
See [It changes how some stock objects are organised](#it-changes-how-some-stock-objects-are-organised).

## Integration tests

Each fix is checked on a vessel built to show its bug. The integration tests play the whole mod on vessels nobody
built for a test.

Two are loaded, warped an hour, saved and loaded again, with this mod only: in stock KSP, they blow apart.

- [A base on the Mun](docs/common/integration/mun-base.md): a player's base of 750 parts, 25 vessels docked into it
  and 19 robotic parts. Nothing breaks, nothing slides, nothing jumps.
- [A crane on the Mun](docs/common/integration/mun-crane.md): a crane on six wheels, a tanker of 19.5 t hanging from
  its piston. Nothing breaks, nothing jumps.

One guards against a regression, with this mod only too:

- [One pair of two undocked](docs/common/integration/undocking-one-pair.md): a rover, its wheels on the ground, held under an
  arch by two pairs of docking ports, one of them undocked. Nothing jumps.

The others are played in stock KSP too:

- [A rover on a truck](docs/common/integration/rover-on-a-truck.md): a small rover parked on the deck of a truck that
  drives, brakes and turns. It stays on the deck in both; with this mod, it slides back less than half as far as the
  truck sets off.
- [Planes landing](docs/common/integration/planes-landing.md): two planes of the game, of 5.5 and 49 t, landed by
  MechJeb. Both land whole in both; the light one bounces in stock KSP, and not with this mod.

## Installing

Requires KSP 1.12, [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes),
[HarmonyKSP](https://github.com/KSPModdingLibs/HarmonyKSP) (the usual `GameData/000_Harmony`, also installed by KSP
Community Fixes) and [ModuleManager](https://github.com/sarbian/ModuleManager), which gives every docking port and
every suspension the module of its fix.

Copy `GameData/KSPFixNoMoreWorkarounds` into the `GameData` folder of KSP. Every fix is on by default.

Each fix was a mod of its own before: **remove every `GameData/KSPFix...` folder of those mods** (such as
`KSPFixTerrainPrecision`, `KSPFixConstructionGround` or `KSPFixAutoStrut`), or their patches would be applied twice.

**Not compatible with [Parking Brake](https://github.com/jarosm/KSP-ParkingBrake)**: remove it from `GameData`. The
[wheels](docs/wheels/README.md#other-fixes-and-parking-brake) say why.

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
