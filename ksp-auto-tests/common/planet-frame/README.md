# The runs: the safeguard

Part of [No More Workarounds](../../../README.md#common-the-services),
[Planet Frame](../../../docs/common/planet-frame/README.md#the-safeguard): the saves and the `KSP.log`
([filtered](../ground/README.md)) of [This mod's safeguard](../../../docs/common/planet-frame/safeguard.md) on Venus,
Mars and Mercury in Real Solar System.

## On Real Solar System

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[Real Solar System](https://github.com/KSP-RO/RealSolarSystem) 20.1.3.0 with what it requires (Kopernicus,
Modular Flight Integrator, KSPTextureLoader, the RSS textures), as released. This mod ran at
`logLevel = Debug`, so each log also holds one line per quad placed, with how far it was moved. Read in
[This mod's safeguard](../../../docs/common/planet-frame/safeguard.md).

- [`reload-venus-mars-rss-fix.log.gz`](safeguard/reload-venus-mars-rss-fix.log.gz) — no instrument, one
  session: six loads of [`reload-venus-rss.sfs.zip`](safeguard/reload-venus-rss.sfs.zip), then six of
  [`reload-mars-rss.sfs.zip`](safeguard/reload-mars-rss.sfs.zip). The six loads after them, on a second site of Mars,
  are not used.
- [`reload-mercury-rss-fix.log.gz`](safeguard/reload-mercury-rss-fix.log.gz) — no instrument: six loads of
  [`reload-mercury-rss.sfs.zip`](safeguard/reload-mercury-rss.sfs.zip). Each one logs KSP moving the craft down 22.4 m,
  the terrain detail its save describes.
