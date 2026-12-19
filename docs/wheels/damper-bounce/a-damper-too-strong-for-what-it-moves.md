# A damper too strong for what it moves in a step

Part of [No More Workarounds](../../../README.md#wheels), [Damper Bounce](README.md#the-culprits): a culprit that the
player's setting leaves in place.

With the player's setting ([Fixed Tuning](../fixed-tuning/README.md)), a suspension's damper is sized for the mass it
was set to carry: 2 ζ √(k m), ζ the damping ratio, k the spring, m that mass. It is right for that mass, once the whole
vessel follows. But within a physics step, the damper does not move that mass: it moves the leg and the part the leg
hangs from, and the rest of the vessel follows a step later (see [why a damper can throw a vessel](README.md#why-it-matters)).
When they weigh much less than what the damper was sized for, it is far too strong for them, and sends them back
faster than they came. Two kinds of vessels meet it; on stock, only the first shows it.

## A wheel on a light mount

A rover of 14 t on six TR-2L wheels, each at the end of a truss, set down on Eve: each wheel carries about 2.3 t, and
gets a damper sized for it. Within a step, that damper moves a wheel and its 375 kg truss, half a ton: far too strong
for them. Without this fix, KSP's own damper, sized from the spring of that wheel on Eve, does the same: the rover
hops off its wheels as soon as physics starts ([A heavy rover on Eve](checking/heavy-rover.md)); a base
of 5 t lowered onto the same wheels by its hinges does not come to rest
([A rover lowered onto its wheels on Eve](checking/hinge-rover.md)).

<img src="imgs/bulldozer-stock-eve.gif" alt="A heavy rover loaded on Eve, in stock" width="50%">

*KSP 1.12.5, KSP Community Fixes and KSP-Mod-Bulldozer, without this fix: the bulldozer of
[A heavy rover on Eve](checking/heavy-rover.md), 14 t on six TR-2L wheels, set down on Eve, saved,
and loaded there.*

## A part set for another vessel

A setting stays with its part: nothing changes it behind the player's back, not even the part leaving its vessel. A
landing leg taken off a lander in EVA construction keeps the damper it had there, sized for its share of the lander,
nearly half a ton. Set down alone, the leg weighs 50 kg: that damper is ten times too strong for it.

On stock, it never shows: `ModuleCargoPart.MakePartSettle` makes a part placed alone weigh 4 t, or 20 t below 0.8 g,
for its first 3 s on the ground, which holds the leg down while it tips over onto its side. With this mod, the leg
weighs its own 50 kg from the start, and its damper is bounded for it: it is never thrown, and comes to rest on its
side as on stock, more slowly ([A landing leg placed alone](non-regression/stock/landing-leg.md)).

## What bounds it

This fix sizes each damper for what it moves within a step, the leg and the part it hangs from, as well as for the
vessel: [The fix](README.md#the-fix).
