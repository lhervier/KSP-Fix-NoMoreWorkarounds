# What the fixes share

Part of [No More Workarounds](../../README.md#common-the-services): what holds for every fix of this mod at once — what
they cost, how to set them, and the tests that cover them all.

## Performance

**The fix does not slow the game down.** Timed frame by frame with
[KSPProfiler](https://github.com/KSPModdingLibs/KSPProfiler), on the same flight, every run of the fix came
out a little cheaper than every run of stock on the coroutines the terrain is updated in — by more than the
fix's own saving can explain, so not a gain to claim, but no cost. Measured vertex by vertex with
[PQS Bench](https://github.com/lhervier/KSP-Util-PQSBench), the fix even places a vertex faster than stock, but
that saving is about 0.04 % of the time played, too small for a frame to show. Turned on, the scatter fix
shows no cost these runs can resolve. What the statics fix costs with statics near a craft is not measured
yet.

**→ Full chapter: [Performance](performance.md)**, and the runs in [`diag/perfs`](../../ksp-auto-tests/common/ground/perfs/README.md)

## Settings

Each fix of this mod has its node in `settings.cfg`, with `enabled`, on by default, and `logLevel`.

**→ Full chapter: [Settings](settings.md)**

## Non-regression tests

What works without this mod still works with it, for every fix at once. Unless a page says otherwise, each
test is played in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and this mod, plus the
instrument and the mods it names. The runs shared by every fix are in
[the runs of what the fixes share](../../ksp-auto-tests/common/ground/README.md).

**Existing saves: checked, no problem — a landed craft goes through one more draw, always the same one.** A
craft saved without this mod comes back once on the corrected ground; saved again with it, on the Moon in
Real Solar System, the workaround that moves a landed craft back onto the ground never had to move it, in
36 loads.

**→ Full chapter: [Existing saves](existing-saves.md)**

**Principia, the bodies it moves and turns: checked, no problem.**
[Principia](https://github.com/mockingbirdnest/Principia) replaces KSP's orbital mechanics, and takes over
the rotation and the position of every body: the two values this mod places the terrain from. With it
installed, a landed craft comes back from a load, and the ground is built under a rocket in flight, as
without it.

**→ Full chapter: [Principia: the bodies it moves and turns](non-regression/principia/the-bodies-it-moves-and-turns.md)**

## Integration tests

The whole mod on vessels nobody built for a test. A player's base on the Mun and a crane holding a tanker, each loaded,
warped and loaded again, and a rover held by two pairs of docking ports, one of them undocked, are played with this mod only; a
small rover parked on a truck that drives, brakes and turns,
and two planes landed by MechJeb, are played in stock KSP too.

**→ [A base on the Mun](integration/mun-base.md)**, **[A crane on the Mun](integration/mun-crane.md)**,
**[One pair of two undocked](integration/undocking-one-pair.md)**, **[A rover on a truck](integration/rover-on-a-truck.md)**, **[Planes landing](integration/planes-landing.md)**, and
their runs in
[`common/integration`](../../ksp-auto-tests/common/integration/README.md)

## Work in progress

What is still to check, for mods nothing has been checked with yet: why it is a question, what is already
known, and the test planned to answer it.

**Tilt'Em: planned, read in the source.** [Tilt'Em Continued](https://github.com/ballisticfox/TiltEm-Continued)
gives the planets an axial tilt by rewriting the rotation of every body: the ground of a tilted body, when a
craft comes down to where the world turns with it.

**→ Full chapter: [Tilt'Em: a tilted body](work-in-progress/tilt-em/a-tilted-body.md)**

**KAS: planned, read in the source.** Kerbal Attachment System holds parts to the ground and docks crafts
with joints of its own; read in its code, its harpoon is pinned to the world, not to the terrain, and none
of its links should reach what this mod corrects.

**→ Full chapter: [KAS: a part attached to the ground](work-in-progress/kas/a-part-attached-to-the-ground.md)**
