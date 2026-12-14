# BurstPQS

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#limits-and-solutions): what
this fix makes worse with BurstPQS, or would break without a support of its own, and the solution to each.

[BurstPQS](https://github.com/Phantomical/BurstPQS) builds the terrain in place of stock, in Burst-compiled
jobs, and places it in double precision on its own. It requires Kopernicus. The protocols of this fix are played
again with it, in two installs: **BurstPQS** (KSP, KSP Community Fixes, BurstPQS and what it requires) and **BurstPQS
with this fix, as it installs**. BurstPQS holds the ground still on the bodies it builds, but not the statics nor the
scatter, which this fix still corrects. Without a support of its own, this fix would get two things wrong with
BurstPQS: its terrain fix would place the same quads as BurstPQS, or, turned off, would leave uncorrected the bodies
BurstPQS gives back to stock; and its scatter fix would miss the holders built as a scene opens. **This fix supports
BurstPQS by itself**, with nothing to set: its terrain fix steps back on every body BurstPQS builds and keeps
correcting the bodies it leaves to stock, and its scatter fix hangs every holder there.

Unless a page says otherwise, each limit is measured in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes
1.41.1, BurstPQS and what it requires (Kopernicus, Modular Flight Integrator, KSPTextureLoader, KSPBurst) at the
latest version CKAN offers, which each page gives, and this fix, plus the instrument and the mods it names.

## The campaigns played with BurstPQS

**Checked, nothing worse with this fix.** On the bodies BurstPQS builds, the ground holds at a load, an approach, a
vessel switch, a move of the world and in a fast flight, with BurstPQS alone as with this fix too, and it is the
ground this fix builds without BurstPQS, within 0.039 mm: two codes, written apart, place the same ground. This
fix's terrain fix steps back by itself on the bodies BurstPQS builds: nothing placed twice.

**→ Full chapter: [BurstPQS: the campaigns](the-campaigns.md)**, and for the statics,
[BurstPQS: the campaigns, the statics](../../../statics/non-regression/burst-pqs/the-campaigns.md)

## The bodies BurstPQS leaves to stock

**A limit this fix handles by itself, on the Earth of Real Solar System.** BurstPQS gives a body back to stock when
one of its terrain mods has no Burst version, and its ground then moves as on stock. With Real Solar System 20.2.0.0,
its latest release, that is the Earth: the release ships a Burst version of its coast mod, but KSP does not load it,
because it asks for Real Solar System 21.0.0. This fix's terrain fix takes over there by itself, while it steps back
on the Moon, which BurstPQS builds: the ground of the Earth comes back within 0.354 mm over six loads, against 530 mm
with BurstPQS alone. Built with a Burst version that loads, the Earth would be BurstPQS's, and the case would go away:
the script of the page says when.

**→ Full chapter: [BurstPQS: the bodies it leaves to stock](the-bodies-it-leaves-to-stock.md)**

## The scatter

**A problem this mod fixes, the scatter fix on by default.** BurstPQS lets stock spawn the scatter, which stock
still places through the sphere, rounded at planet scale: the rocks, grass and trees move against the ground BurstPQS
holds. This mod's scatter fix hangs them on their quads.

**→ Full chapter: [Checking the scatter: under BurstPQS](../../../scatter/checking/burst-pqs.md)**
