# Settings

Part of [No More Workarounds](../../README.md#common-the-services), [what the fixes share](README.md).

The fixes of the ground, the ground anchor and the parts lying alone each have their node in
`GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read when KSP starts (see
[Settings](../../README.md#settings) for the file). To change one: quit KSP, edit the file, start KSP again. Every
node has `enabled`, `true` by default, and `logLevel`.

| node | what it does |
|---|---|
| `Terrain` | `enabled = true` places the terrain in double precision; `false` leaves it as stock builds it |
| `Statics` | `enabled = true` places the statics in double precision; `false` leaves them where stock places them |
| `Scatter` | `enabled = true` draws the terrain scatter from the terrain quads it was built on; `false` leaves it where stock draws it, a few centimetres off the corrected ground, and jumping against it every 500 m while you drive. It moves stock objects other mods may look for: turn it off if one of them misbehaves around rocks, grass or trees. See [On by default: when to turn it off](../ground/scatter/the-fix.md#on-by-default-when-to-turn-it-off) |
| `ScatterDensity` | `enabled = true` grows the terrain scatter of each quad from that quad alone; `false` leaves stock's count, which carries a negative density left by the terrain of a beach to the quads built after it: they grow fewer trees and less grass, or none, until the game is loaded again. See [The fix: the scatter density](../ground/scatter-density/the-fix.md) |
| `Rocs` | `enabled = true` draws Breaking Ground's surface features (ROCs) from the terrain quads they were built on; `false` leaves them where stock draws them, a few centimetres off the corrected ground, differently at each load, and with their collider: a kerbal or a part resting on one is moved with it. It moves stock objects other mods may look for: turn it off if one of them misbehaves around surface features. See [Other mods that look for the holders](../ground/rocs/the-fix.md#other-mods-that-look-for-the-holders) |
| `GroundAnchor` | three parts, each with its own switch under `enabled`: `model = true` brings the collider of the stock ground anchor down to the bottom of the anchor, so that a load puts it back where it was placed (`false` leaves the stock collider, which stops 2 cm above it); `load = true` loads a vessel holding a stock ground anchor where it was saved (`false` lets stock raise it to the height it computes for the terrain, where the anchor then holds it); `rivet = true` freezes a loaded anchor from the moment it is loaded, until stock rivets it again (`false` lets stock rivet it one frame late, which below 50 frames per second lets it move by under a millimetre first, a base in the air sinking a little at every load) |
| `LonePartMass` | `enabled = true` gives a part lying alone on the ground its own mass back as soon as stock makes it heavier, 4 t on Kerbin and 20 t on the Mun, for 3 seconds every time it goes off rails; `false` leaves the extra mass, which throws a wheel, a landing leg or a landing gear up when its own mass comes back. It works with the terrain fix on or off. See [The fix: parts lying alone](../stock-workarounds/lone-parts/the-fix.md) |
| `KopernicusCompat` | `enabled = true` patches Kopernicus, when installed, to cope with the statics fix. With `false` and the statics fix on, Kopernicus' flag fix throws when a facility is upgraded in flight near the KSC, which only a Making History mission does: an error in the log whose stack trace names Kopernicus, and nothing else, since the statics fix keeps the flags steady there. Meant only to see what the patch is for |
| `KerbalKonstructsCompat` | `enabled = true` patches Kerbal Konstructs, when installed, to cope with the statics fix. With `false` and the statics fix on, moving a group with its group editor in flight sends it elsewhere on its body, and saves it there: meant only to see what the patch is for |
| `RealSolarSystemCompat` | `enabled = true` turns Real Solar System's runway fix off, when Real Solar System is installed and the statics fix on: the floating origin then moves every 500 m on the runway of the KSC as anywhere else, and the colliders of the runway's sections stay as stock leaves them, the statics fix placing the runway itself. With `false`, the runway fix runs as it does without this mod, and the statics fix works as well. See [Real Solar System: the runway fix](../ground/statics/non-regression/real-solar-system/the-runway-fix.md) |
| `BurstPQSCompat` | a service, without `enabled`: when BurstPQS is installed, the terrain fix leaves it the bodies it builds itself |

What each node's `logLevel` sends to `KSP.log`:

| `logLevel` | what goes to `KSP.log` |
|---|---|
| `Info` (default) | a few lines at startup, then one line per body the first time its terrain (`Terrain`), its statics (`Statics`), its scatter (`Scatter`), its surface features (`Rocs`) are corrected, or a negative density of its scatter is no longer carried (`ScatterDensity`) |
| `Debug` | adds one line per quad placed, with how far it was moved (`Terrain`), one line per static taken out of its sphere or put back under it (`Statics`), one line per scatter or surface feature holder hung from its quad (`Scatter`, `Rocs`), one line per quad whose negative density of scatter is set back to zero (`ScatterDensity`), one line per vessel holding a ground anchor loaded, with how far stock would have raised it, and one line per anchor frozen as it is loaded (`GroundAnchor`) |
| `Trace` | adds, per quad, how far its vertices were moved within it (`Terrain`), and one line per scatter or surface feature holder handed back to its pool (`Scatter`, `Rocs`) — slower, meant for measuring |

`Error` and `Warning` are accepted too.
