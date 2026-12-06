# BurstPQS: the bodies it leaves to stock

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#limits-and-solutions): one
limit, on BurstPQS.

**Status: checked, a limit this fix handles by itself. With Real Solar System 20.2.0.0, its latest release, it
only affects the Earth.** BurstPQS builds a body only if every terrain mod of that body has a Burst version.
Otherwise it gives the whole body back to stock, and says so in `KSP.log`:
`[BurstPQS] BatchPQS not supported for surface <body>. Falling back to regular PQS`. On stock KSP, BurstPQS builds
every body. On Real Solar System, the bodies it leaves to stock depend on the release:

- **Real Solar System 20.2.0.0** (the latest): the Earth. The Earth keeps its stock name in the log, `Kerbin`.
- **Real Solar System 20.1.3**: the Earth, the Moon and Mars.

On a body left to stock, the ground moves as on stock, and nothing corrects it if this mod's terrain fix is off.
**This mod's terrain fix takes over there by itself**, and steps back on the bodies BurstPQS builds. `KSP.log`
says `Earth: terrain given back to stock by BurstPQS`, then `Earth: terrain placed in double precision`. With
it, the ground of these bodies holds as without BurstPQS.

## With Real Solar System 20.2.0.0

Real Solar System 20.2.0.0 uses Kopernicus's own `VertexHeightMap` in place of `PQSMod_VertexHeightMapRSS`. It
also ships a Burst version of its other terrain mod, `PQSMod_VertexDefineCoastSmooth`, in
`RealSolarSystem.BurstPQS.dll`. BurstPQS now builds the Moon and Mars (`BatchPQS enabled for surface`).

**The Earth still falls back to stock, because KSP does not load that Burst version.**
`RealSolarSystem.BurstPQS.dll` asks for Real Solar System 21.0.0, while the release's `RealSolarSystem.dll` is
20.2.0. KSP writes:

```
AssemblyLoader: Assembly 'RealSolarSystem.BurstPQS' has not met dependency 'RealSolarSystem' V21.0.0
[BurstPQS] PQSMod PQSMod_VertexDefineCoastSmooth is not supported by BatchPQS
[BurstPQS] BatchPQS not supported for surface Kerbin. Falling back to regular PQS
```

The version numbers come from the release workflow of Real Solar System. It writes the release number into
the main assembly only; the Burst assembly keeps the numbers written in its source (21.0.0). Until a release
ships a Burst assembly that KSP loads, the Earth stays with stock.

The test is [the loading protocol](../../checking/loading.md#the-protocol): six loads, the spread of the
ground under the craft, in millimetres. It was played on 2026-12-05 by
[its scripts](../../checking/loading.md#played-by-a-script), BurstPQS installed by hand. The mods were the latest versions CKAN offered that day: Real Solar System 20.2.0.0, Kopernicus
257, KSPTextureLoader 1.0.47, BurstPQS 1.0.36 and KSPBurst 1.7.4.15.

| | without BurstPQS | BurstPQS | BurstPQS + this fix |
|---|---|---|---|
| Moon | 286.0 | **0.10** | 0.18 |
| Earth | 1 022.0 | 1 032.8 | **0.40** |

- **The Moon:** BurstPQS holds the ground on its own.
- **The Earth:** the ground moves as without BurstPQS, until this mod's terrain fix takes over.

The saves were made with Real Solar System 20.1.3, whose height maps are read slightly differently. On the
Moon, the craft settles by 134 mm at every load, always by the same amount.

CKAN 1.36.4 installed BurstPQS 1.0.36 without KSPBurst, which BurstPQS needs: without it, KSP does not load
`BurstPQS.dll`, and nothing is built by BurstPQS. KSPBurst was installed on its own for this test.

## With Real Solar System 20.1.3

With Real Solar System 20.1.3, two of its terrain mods have no Burst version:
`PQSMod_VertexHeightMapRSS` and `PQSMod_VertexDefineCoastSmooth` (`is not supported by BatchPQS`). BurstPQS
gives the Earth, the Moon and Mars back to stock.

[The loading protocol](../../checking/loading.md#the-protocol) on Real Solar System 20.1.3, six loads, ground
under the craft, spread in millimetres, with BurstPQS 1.0.30 and Kopernicus 252, two series of six loads; on
Mars, the save of [This mod's safeguard](../../../../common/planet-frame/safeguard.md), in Utopia Planitia, and the
terrain fix off, played with BurstPQS 1.0.27 and Kopernicus 248:

| | BurstPQS | BurstPQS + this fix, terrain fix off (1.0.27) | BurstPQS + this fix | this fix alone |
|---|---|---|---|---|
| Earth | 438 and 546 | 1 080 | **0.40 and 0.46** | 0.3 (published) |
| Moon | 126 and 194 | 272 | **0.24 and 0.19** | 0.1 (published) |
| Mars (1.0.27) | 40.8 | 24.9 | **0.13** | 0.12 |

With the terrain fix on, the log says `Earth: terrain placed in double precision`, and the same for the Moon
and Mars: the ground holds as without BurstPQS. With it off, the same bodies show the stock defects in flight (cousins built in flight:
70.6 / 274.1 / 461.5 mm, median / 90th percentile / largest, BurstPQS 1.0.27) and under a rover at a move of
the world. With this fix as it installs: [the flight protocol](../../README.md#checked), 0.45 / 1.05 / 2.15
(BurstPQS 1.0.27; 0.38 / 0.83 / 2.14 with this mod on KSP alone, published); on the runway of Cape Canaveral,
the grass next to it moves by −0.06 at a move of the world (BurstPQS 1.0.30), against +191.9 with BurstPQS
alone and +226 with the terrain fix off (1.0.27). The
steps between subdivision levels, a metre or more on the Earth, are those of
[the seam between subdivision levels](../stock/the-seam-between-subdivision-levels.md),
with or without this fix. The statics fix holds there all the same (see [the campaigns](the-campaigns.md)).

## What it means for this fix

Turning the terrain fix off everywhere, because BurstPQS is installed, would leave uncorrected the bodies
BurstPQS gives back to stock: the Earth with Real Solar System 20.2.0.0, and the Moon and Mars too with 20.1.3.
It has to be turned off only on the bodies BurstPQS builds, and kept on the others. **It does so by itself**:
`KSP.log` says `Moon: terrain placed by BurstPQS` for a body BurstPQS builds, and
`Earth: terrain given back to stock by BurstPQS`, then `Earth: terrain placed in double precision`, for one it
leaves to stock. This was checked with BurstPQS 1.0.27, 1.0.30 and 1.0.36.

## Once the Burst version of Real Solar System loads

Built from the master branch of Real Solar System, where both assemblies carry the same version, KSP loads
`RealSolarSystem.BurstPQS.dll`. The test was played in place of Real Solar System 20.1.3, the rest of the install
unchanged (BurstPQS 1.0.27, Kopernicus 248). `KSP.log` says `BatchPQS enabled for surface` for every body, the
Earth (`Kerbin`), the Moon and Mars included, and nothing falls back to stock. The same loading protocol, six
loads, ground under the craft, spread in millimetres:

| | without BurstPQS | BurstPQS |
|---|---|---|
| Earth | 846.5 | **0.38** |
| Moon | 210.9 | **0.15** |
| Mars | 29.3 | **0.17** |

Built that way, BurstPQS holds the ground of these bodies as this mod's terrain fix does (0.3, 0.1 and
0.12). The saves were made with Real Solar System 20.1.3: the craft settles once at every load (about 3 mm on
the Earth, 134 mm on the Moon, 52 mm on Mars), always by the same amount.

**Outer Planets Mod** 2.2.12 (with Kopernicus 251): `BatchPQS enabled for surface` for every body, the
stock ones and its own (Hale, Ovok, Slate, Tekto, Priax, Polta, Wal, Tal, Thatmo, Nissee, Plock, Karen),
nothing left to stock.

## Work in progress

- **Wait for a Real Solar System release whose Burst assembly KSP loads.** Until then, this mod's terrain fix
  stays needed on the Earth. Once it is out, the loading protocol is played again with it. If the Earth holds
  with BurstPQS alone, BurstPQS builds every body of the planet packs checked here, and this limit goes away.
- **Look at the darker quads with Kopernicus 252 or later**, which no longer ships the mask that caused them (see
  [Darker quads: not from this fix](README.md#darker-quads-not-from-this-fix),
  [BurstPQS issue #14](https://github.com/Phantomical/BurstPQS/issues/14)). With both, dropping this mod's
  terrain fix, to depend on BurstPQS for the ground, can be considered.
