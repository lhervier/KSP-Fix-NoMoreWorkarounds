# Lone Part Mass

Part of [No More Workarounds](../../../README.md#stock-workarounds-squads-own-taken-out): a part lying alone on the
ground, a craft of a single part, such as a battery, a strut or a wheel dropped in EVA construction. Unlike the ground,
the statics and the scatter, its culprit is not a rounding: stock makes such a part much heavier for 3 seconds, which
throws the parts with a suspension. What it does, how this fix takes it away, how that is checked, and what is still
to check.

> **Set a wheel down on the ground in EVA construction, or reload your save: sometimes it flies off. The
> culprit is a huge weight stock adds, for 3 seconds, to every part lying alone.** A wheel presses its
> spring under it, and is thrown when its own mass comes back. With the ground fixed, a part alone comes
> back where it was saved, and nothing calls for that weight any more: so this fix takes it away.

![A wheel set down on the Mun in EVA construction, thrown into the air three seconds later](imgs/thesis.gif)

*KSP 1.12 without this fix, with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes)
and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) as the only mods installed. On the
Mun, the save [`wheel-drop-mun.sfs.zip`](../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/wheel-drop-mun.sfs.zip): in EVA
construction, Récas Kerman takes a wheel off the crane and sets it down on the ground a few metres away,
nothing touched afterwards. The countdown, added to the film, runs from the moment the wheel is let go to
the moment it moves.*

## Why it matters

EVA construction puts parts on the ground all the time: a wheel taken off a rover, a strut or a battery
set down for later. Seeing them bounce into the air and come down on the base is not pleasant.

![The same wheel set down on the Mun with this fix: it tips onto its side and stays there](imgs/with-mod.gif)

*The film above, played again with this fix installed: KSP 1.12 with this fix,
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), the same save, the same wheel set
down at the same spot. The countdown, added to the film, runs as long after the wheel is let go as in the
film above.*

## The culprit

On stock's moving ground, a part lying alone sometimes starts inside the ground at a load, and pops out of
it. Stock, written as if the ground came back at the same height, answered the way we read it: every time
such a part goes off rails, it makes it much heavier for 3 seconds, 4 t on Kerbin, 20 t on the Mun. But
a wheel, a landing leg or a landing gear presses its spring under those tons, and is thrown high in the air
when its own mass comes back, with or without the fix of the ground.

**→ Full chapter: [The culprit: parts lying alone](the-culprit.md)**

## The fix

With the ground fixed, a part alone comes back where it was saved, and the extra mass is no longer called
for. A setting of its own, `LonePartMass`, on by default, gives every part its own mass back as soon as stock
raises it, whether the fix of the ground is on or off.

**→ Full chapter: [The fix: parts lying alone](the-fix.md)**

## Checked

Measured on stock and with this mod as installed, and, for a wheel dropped and on the runway, with
`enabled = false` in the `LonePartMass` node as well, in an install with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5,
Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel), which reads how high each part
goes above where it starts (*Highest*) and where it ends (*Moved*), and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocols.

- **A wheel dropped in EVA construction**, five drops on Kerbin and five on the Mun. On stock and with
  `enabled = false` in the `LonePartMass` node, the wheel is thrown 13 to 15 m up on Kerbin whenever it lands on its tyre, 0.7
  to 5.3 m on the Mun at every drop; with this fix as installed, never.

  **→ Full chapter: [Checking parts lying alone: a wheel dropped in EVA construction](checking/wheel-drop.md)**

- **Loading the same save**, ten times, six parts lying alone around a crane on the Mun, set down on stock. On
  stock, the wheels are thrown at every load, by 1.2 to 5.9 m, and the other parts pop out of the ground at every
  load but one, by up to 102 mm. With this mod as installed, from the same parts saved again with it, no part goes up
  by more than 2.1 mm, and each ends within a millimetre of where it starts.

  **→ Full chapter: [Checking parts lying alone: loading the same save](checking/loading.md)**

- **On the runway**, ten loads, six parts lying alone on the runway of the KSC. On stock, the wheels are thrown
  13 to 16 m up at nearly every load, and the panels pop up by up to 135 mm. With this fix as installed, the wheels
  never go up; the panels still go 103 to 107 mm up at every load and fall back, and a battery resting on an edge
  of its base ends lower.

  **→ Full chapter: [Checking parts lying alone: on the runway](checking/runway.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of parts lying alone](../../../ksp-auto-tests/stock-workarounds/lone-parts/README.md).

## Limits and solutions

What this fix makes worse, with the solution to each.

### Stock

**A landing leg set down alone in EVA construction is thrown into the air: solved by [Damper
Bounce](../../wheels/damper-bounce/README.md) — played on Kerbin and on Minmus.** On Kerbin, stock's extra mass makes
the leg tip over onto its side, its spring off the ground, and it stays there; with this fix, the leg keeps its own
mass, its spring stays on the ground, and a stock flaw of the suspensions throws it at once. On Minmus, the leg is
thrown even without this fix: it is still rolling when its own mass comes back, and its foot touches the ground again.

**→ Full chapter: [A landing leg set down alone](limits/stock/a-landing-leg-set-down-alone.md)**

### Existing saves

**A part lying alone in a save made without this fix can pop up once, higher than in stock: not fixed —
read in the code, not measured.** The part was saved on the ground of one stock draw, and comes back on
this mod's ground, which can be a few centimetres higher. Under 10 cm, `Vessel.CheckGroundCollision` leaves
it where it was saved: it starts inside the ground, as at a stock load
([The culprit: parts lying alone](the-culprit.md#a-part-alone-on-the-moving-ground)), but without the extra
mass, and the physics pushes the part out under its own mass. It
happens at one load at most: once the save is made again with this fix, the part rests on this mod's ground,
which comes back at the same height at every load. The solution is to load the save and save it again; a
part already pushed out stays where it came to rest. The same one-time draw, for every craft, is in
[Existing saves](../../common/existing-saves.md).

## Work in progress

What is still to check: why it is a question, and the test planned to answer it.

### Stock

**A tall part on a steep slope: on hold — no candidate part found yet.** Stock sinks a craft put back onto
a slope, whatever the ground, and a part alone over 3 m tall standing there could still need the extra
mass. A flat part is never sunk: a structural panel slid off a slope of 30° and came to rest on 21.9°.

**→ Full chapter: [A tall part on a steep slope](work-in-progress/a-large-part-on-a-steep-slope.md)**

### KAS

**A pylon linked to a craft: planned — read in the source, not played; expected no worse than stock.** A
pylon of KAS at the end of a hose that does not couple is a part lying alone. With this fix, a hose pulled
taut at a load should move the 20 kg pylon by a few centimetres, where stock's 20 t pylon does not move;
the hose breaks at 1 kN, far over that pull, either way.

**→ Full chapter: [KAS: a pylon linked to a craft](work-in-progress/kas/a-pylon-linked-to-a-craft.md)**
