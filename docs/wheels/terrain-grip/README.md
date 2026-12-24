# Terrain Grip Fix

[← No More Workarounds: Wheels](../../../README.md#wheels)

> **In KSP, every terrain is ice.** A rocket standing on its landing legs slides down a gentle grassy slope of Kerbin,
> brakes on. A rover braked on the Mun keeps sliding down a slope a car would park on, and takes ages to stop.

<img src="imgs/legs-slide.gif" width="49%" alt="A rocket on its landing legs, brakes on, sliding down a grassy slope of Kerbin past a kerbal standing still"> <img src="imgs/rover-slide.gif" width="49%" alt="A rover on six wheels, brakes on, sliding down a slope of the Mun past a kerbal standing still">

*KSP 1.12.5, KSP Community Fixes, without this mod, brakes on; Valentina stands still. One minute, sped up 10 times.
Left: a rocket of 6.5 t on four LT-2 landing legs, on a grassy slope of Kerbin
([save and protocol](checking/legs-on-grass.md)). Right: a rover of 14 t on six TR-2L wheels, on a slope of the Mun
([save and protocol](checking/rover-on-the-mun.md)).*

The wheel physics of KSP can give each terrain its own grip, but the game never uses it: a landing leg has the grip of
metal on ice wherever it stands. And the grip of tyres drops with gravity twice over (see *The causes*).

## The causes

**One grip for every terrain.** The tyres of the wheel physics multiply their grip by that of the ground material
they touch, given by a ground material manager. The game installs none: every terrain has a grip of 1, and only the
tyre curve of each part counts. The landing legs have the curve of metal on ice (`frictionAdherent = 0.1`): at rest,
it gives them a tenth of their load, enough for a slope of about 6°, whatever they stand on. (The game counts 10 kN on a
leg that carries less: where gravity is low, a light vessel holds on steeper slopes, see
[A rocket on its legs, on ice](checking/legs-on-ice.md).)

**A tyre grip that drops with gravity.** In automatic friction, the game scales the tyre curve by `1.6 × g + 0.4`
(`ModuleWheelBase.ApplyGeeBias`): ×2 on Kerbin, ×0.67 on the Mun, ×0.48 on Minmus, ×3.1 on Eve. The weight a tyre
carries already follows gravity: its grip went as the square of gravity.

**One friction for everything that touches the ground without wheels.** A part with no physic material of its own gets
the game's default, "Metal": 0.25, combined with the other collider by its maximum. Against it, no terrain can lower the
friction: a capsule on its side, or a lander resting on its engines, holds on ice as on rock. (On a flat contact, PhysX
caps the friction of each of the two anchors of the contact at the coefficient times the normal force of the whole
contact: two parts actually rub at 0.5.)

## What the fix does

- **The grip of the terrain.** Each wheel gets a grip that depends on what it is made of (a tyre, the metal foot of a
  landing leg) and on what it stands on: the body and the biome under it, a building, a part of a vessel. A tyre on
  the soil of Kerbin keeps the grip it has in the game; a landing leg slides on ice, but is held by soil, sand or
  regolith.
- **The same tyre grip on every body.** Automatic friction keeps its value on Kerbin everywhere: nothing changes on
  Kerbin, grip rises on every smaller body, and drops by a third on Eve, the only body above 1 g, where a tyre still
  holds 1.7 times what it holds on Kerbin. The friction slider of the wheels, in manual, works as before.

- **The friction of the terrain.** The collider of each terrain quad gets the physic material of the material of the
  biome under its centre, combined by multiplication; so do the parts without a physic material of their own, at a
  value that leaves two parts rubbing as in the game. A part resting on the terrain gets the friction of its material:
  a lander on its engines holds on rock and slides on ice. The grip pads of Breaking Ground keep their values,
  multiplied too; the buildings of the space centre are concrete.

Each of the three can be turned off in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg` (`terrainGrip`,
`terrainFriction`, `kerbinAutoFriction`), read when KSP starts: see [Settings](#settings).

## Configuration packs

The fix changes nothing on a body no configuration pack names. Two packs come with this mod, in
`GameData/KSPFixNoMoreWorkarounds/`: `Wheels/TerrainGripStock` gives the terrain of the stock bodies, biome by biome;
`Wheels/TerrainGripRSS` that of the bodies of [Real Solar System](https://github.com/KSP-RO/RealSolarSystem) (it needs
ModuleManager, and does nothing without RSS). Both are installed together: with RSS, the stock bodies are gone, and
their pack names none of its bodies. The materials and their frictions are in `Wheels/TerrainGrip.cfg`, one value per
material for the wheels and the terrain alike; the bodies of a pack in nodes any mod can add to or patch with
ModuleManager:

```
TERRAINGRIP_BODY
{
    name = Minmus
    material = snow
    BIOME
    {
        name = Flats
        material = ice
    }
}
```

What is not terrain has a material too: buildings and launch sites are concrete, the parts of a vessel metal (but a
grip pad of Breaking Ground the material picked in its menu), an asteroid rock, a comet ice.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes.

- **A rocket on its legs, on grass**: 6.5 t on four LT-2 landing legs, brakes on, on a grassy slope of 9.6° of Kerbin,
  left alone for a minute, twice. On stock, it slides by 9.4 and 8.9 m, and does not stop. With this mod, it settles by
  5 mm, then does not move.

  **→ Full chapter: [Checking the culprit: a rocket on its legs, on grass](checking/legs-on-grass.md)**

- **The same rocket, on ice**: on a slope of Vall as steep. On stock, it moves by 10 and 12 cm, then holds: the ice
  holds what the grass lets go. With this mod, it slides by 21.5 m, and does not stop.

  **→ Full chapter: [Checking the culprit: a rocket on its legs, on ice](checking/legs-on-ice.md)**

- **A braked rover on the Mun**: 14 t on six TR-2L wheels, brakes on, on a slope of 14.8°, left alone for a minute,
  twice. On stock, it slides by 48.5 m, and does not stop. With this mod, it does not move.

  **→ Full chapter: [Checking the culprit: a braked rover on the Mun](checking/rover-on-the-mun.md)**

- **The same rover, on ice**: on the slope of Vall, 9.4° under it. On stock, it settles by 4 cm, and holds. With this
  mod, it slides by 80.5 m, and does not stop.

  **→ Full chapter: [Checking the culprit: a braked rover on ice](checking/rover-on-ice.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Terrain Grip](../../../ksp-auto-tests/wheels/terrain-grip/README.md).

## Limits

- **A rover accelerating hard on a very small body lifts its front wheels.** With more grip, its motors can push
  harder than its small weight holds down. The traction control of the wheels limits their torque with gravity, but at
  its default setting, not enough; set higher, it leaves too little torque to climb a slope.
- Wheels of other mods with their own friction model are left as they are.
- **A vessel already parked on an icy slope may start sliding** once the fix is installed: on stock, the ice of
  Vall holds a rocket [on its legs](checking/legs-on-ice.md) or a braked [rover](checking/rover-on-ice.md) on slopes of
  nearly 10°. Ice is now ice: park on flatter ground.
- **Parts whose physic material another mod chose keep it.** One combined by its maximum ignores the terrain: it keeps
  its own friction on ice as on rock.
- **One material per terrain quad**, the one of the biome under its centre: near the border of two biomes, a quad
  may have the material of the other (a quad is about 1.7 km wide on Kerbin, 190 m on the Mun). The wheels read the
  biome under each contact.
- **A kerbal on its feet ignores the terrain.** Walking up or down an icy slope, or standing on it, a kerbal holds as
  on rock: the game moves it its own way, without friction. Fallen over, it slides on ice.
- **The fix replaces the physic material other mods give the terrain**: the one Kopernicus gives every body (Kerbin's,
  0.9 combined by its maximum), and the one Parallax gives the Mun (0.6).

## Work in progress

- The grips of the materials are a first guess, to be tried in game.
- The RSS pack is written from the configurations of RSS, not yet tried in game.

## Settings

The fix changes nothing on a body no configuration pack names. Two packs come with it, both installed:
`Wheels/TerrainGripStock` for the stock bodies and `Wheels/TerrainGripRSS` for those of Real Solar System, each
naming nothing the other does.

Its `TerrainGrip` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Gives the wheels the grip of the terrain they stand on, on the bodies the packs name (Wheels/TerrainGripStock,
// Wheels/TerrainGripRSS), the materials and their friction being in Wheels/TerrainGrip.cfg. 3 parts, each with its
// own switch under enabled:
// terrainGrip: whether wheels and landing legs get the grip of the terrain they stand on, as the packs give it
// (true), or the same grip everywhere, as in stock (false).
// terrainFriction: whether the colliders of the terrain get the friction of the material of their biome, for what
// touches the ground without wheels (true), or keep the one the game, Kopernicus or Parallax give them (false).
// kerbinAutoFriction: whether automatic friction keeps its value on Kerbin on every body of the packs (true), or
// drops with gravity, as in stock (false).
// At Debug, one line each time what a wheel stands on, or its grip, changes.
TerrainGrip
{
    enabled = true
    logLevel = Info
    terrainGrip = true
    terrainFriction = true
    kerbinAutoFriction = true
}
```
