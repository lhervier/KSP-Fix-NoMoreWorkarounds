# Wheel Creep Fix

**⚠️ Not finished yet.** This is a new fix, not a finished mod. The code and the conclusions on this page can still
change.

A fix for stock KSP 1.12: a few Harmony patches. Here is what it fixes:

> **In KSP, a vessel standing on its wheels never quite stands still.** Parked with its brakes on, a heavy vessel of
> many parts creeps slowly sideways, and a rover coming to rest with its brakes off turns on itself.

<table>
<tr>
<td width="33%"><img src="imgs/crane-without-fix.gif" alt="A crane parked on the Mun, brakes on, for twenty minutes"></td>
<td width="33%"><img src="imgs/rover-eve.gif" alt="A rover released in a hollow on Eve"></td>
<td width="33%"><img src="imgs/probe-kick.gif" alt="A probe on three LT-05 legs struck from the side by a piston"></td>
</tr>
<tr>
<td valign="top"><em>A crane of 33 t parked on the Mun, brakes on, twenty minutes sped up about 200 times
(<a href="a-tyre-fights-a-slide-that-does-not-exist.md#what-you-see">how</a>).</em></td>
<td valign="top"><em>A rover of 10 t on six TR-2L wheels, brakes released in a hollow on Eve
(<a href="a-tyre-has-no-static-grip.md#what-you-see">how</a>).</em></td>
<td valign="top"><em>A probe of 100 kg on three LT-05 legs, struck from the side by a piston; this mod installed with
<code>tyreRespondsInTime = false</code> and <code>staticGrip = false</code>
(<a href="a-leg-answers-a-second-late.md#what-you-see">how</a>).</em></td>
</tr>
</table>

*KSP 1.12.5, KSP Community Fixes, Terrain Precision Fix, KSP-Fix-AutoStrut and Suspension Bounce Fix, without this
mod but for the probe.*

The cause: three faults of the tyres of Vehicle Physics Pro (VPP), the wheel library of KSP, none of them in the
suspension. On a vessel of many parts, the velocity each tyre reads holds a phantom velocity left by the joints: the
tyres fight a slide that does not exist, and the parked vessel creeps. Below 1 m/s, a VPP tyre only holds while it
slides: it has no static grip, and whatever pushes the vessel for long, a slope its tyres miss or a docking port's pull,
makes it slide. And the tyre of the LT-05 landing leg answers a slide a second late, where every other wheel of KSP
answers in a tenth (see [The culprits](#the-culprits)). This mod gives each tyre the velocity of its wheel as the
physics really moved it, the response of the other wheels, and a spring towards the point where it came to rest.

This mod works alone, but without three other fixes, these faults are drowned in larger errors of the same
vessels. Every figure on these pages was measured with all three installed:

- [Terrain Precision Fix](https://github.com/lhervier/KSP-Fix-TerrainPrecision): the ground is built again at another
  height at each load, and the rover of Eve above breaks its wheels as it loads.
- [KSP-Fix-AutoStrut](https://github.com/lhervier/KSP-Fix-AutoStrut): a heavy rover bends as it loads, and its
  autostruts, rebuilt bent, fight each other and move it.
- [Suspension Bounce Fix](https://github.com/lhervier/KSP-Fix-SuspensionBounce): a wheel resting on its end-stop hides
  part of its load from its tyre, which then holds less, while the end-stop holds the vessel in jolts.

**How this was made.** The investigation and the code were written with Claude, Anthropic's AI assistant.
Everything here was reviewed and validated by a human — me. I am saying so up front, because contributions made with
an AI deserve a closer look than others, and because some people would rather stop reading here. That look should be
quick: the stock code involved is named and quoted on these pages, and each patch of the fix is quoted and explained
in the page of its culprit.

## The culprits

### First culprit: a tyre fights a slide that does not exist

A vessel is made of parts held together by joints. When those joints carry a lasting load, such as the weight of a
parked vessel, the physics pulls them back together at each step by moving the parts a little, then takes that
correction out of the velocity it gives back. Each part's velocity keeps a small steady offset that moves nothing, of
opposite signs on parts pushing against each other. VPP reads the tyre's slide from that velocity: each tyre answers
a slide that is not there, and the vessel creeps, brakes on, though no tyre uses more than a quarter of its grip. The mod gives the
tyre the velocity of its contact as the wheel really moved, from its pose at this step and the step before.

**→ Full chapter: [First culprit: a tyre fights a slide that does not exist](a-tyre-fights-a-slide-that-does-not-exist.md)**

### Second culprit: a tyre has no static grip

A real tyre at rest holds without sliding, up to the limit of its grip. Below 1 m/s, VPP holds its tyre with a force
proportional to how fast it slides, with no memory of the way travelled: a force that lasts is only held while the
tyre slides. Brakes off, a rover coming to rest in a hollow turns on itself, about a degree a second. The mod sets an
anchor point under each wheel all but at rest, and a spring that pulls it back there; the tyre's grip still caps what
the spring passes on.

**→ Full chapter: [Second culprit: a tyre has no static grip](a-tyre-has-no-static-grip.md)**

### Third culprit: the LT-05 leg answers a second late

VPP smooths the tyre force before applying it: the force applied follows the tyre's with a lag that each wheel sets.
Every wheel and leg of KSP lags about a tenth of a second, but one: the config of the LT-05 landing leg sets a lag of
about a second, which means nothing physically. Its tyre keeps pushing a vessel that already moved on: a light probe on
three LT-05, struck from the side, moves out of step with the blow. And the spring of the second culprit's fix, acting that late, would make that
probe swing on itself without end. The mod gives every wheel at least the response of the stock wheels.

**→ Full chapter: [Third culprit: the LT-05 leg answers a second late](a-leg-answers-a-second-late.md)**

## Checked

Each case has its page: the save it starts from, how to play it by hand, and what it shows without this mod, with the
fix of its culprit turned off, and with this mod.

### A three-wheel rover parked across a slope

A rover of about 200 kg on three wheels, brakes on, parked across a slope of 3° on Eve: without this mod, it turns on
itself by a degree and a quarter every five minutes, and does not stop; with it, it stands still.

It is really slow: about 13° in an hour, nothing a player sees by looking at the rover. Only the heading on the navball,
circled in red below, gives it away, after a few minutes; the GIF shows the whole hour in 10 s.

![The three-wheel rover parked across a slope on Eve, for an hour](imgs/trike-turning.gif)

*KSP 1.12.5, KSP Community Fixes, Terrain Precision Fix, KSP-Fix-AutoStrut and Suspension Bounce Fix, without this mod:
the save [diag/WheelCreepTrikeEve.sfs](../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepTrikeEve.sfs), brakes on, nothing touched, a screenshot every
15 s for an hour from three minutes after loading, played 360 times faster; the time elapsed is written on each
frame.*

**→ Full chapter: [A three-wheel rover parked across a slope](checked/a-three-wheel-rover-parked-across-a-slope.md)**

## Limits

- **The anchor needs the third culprit fixed.** Its spring goes through VPP's smoothing: it holds still while the
  wheel's smoothing passes about 1.8 at the normal physics step, whatever the mass of the vessel and the width of its
  wheels. Every stock wheel is set at 10; the mod raises any wheel set lower to 10, the LT-05 and wheels from other
  mods alike. With `tyreRespondsInTime = false` and `staticGrip = true`, a light probe on three LT-05 legs swings on
  itself, wider and wider; KSP.log warns about it when the game starts.
- **The anchor needs the first culprit fixed.** With the phantom velocities, each anchor would add up its wheel's,
  and the wheels would pull against each other; with `tyreReadsPoses = false` and `staticGrip = true`, KSP.log warns
  about it when the game starts.

Each of the three settings of `settings.cfg` turns the fix of one culprit on or off, whatever the other two.

## Work in progress

- **Wheels from other mods set to answer slowly.** The mod raises them to the response of the stock wheels, as it does
  the LT-05: a wheel its author tuned on a slow response may grip or roll differently. Drive or land a vessel on such
  wheels, with this mod, then with `tyreRespondsInTime = false`.
- **A vessel pulled by a docking port.** A vessel standing on its wheels, pulled by the docking port of a vessel
  anchored to the ground, should no longer slide towards it before the docking: bring the two ports within reach,
  and watch the distance between the two vessels, with this mod, then without.
- **The cases played without Suspension Bounce Fix.** Every figure on these pages was measured with it; the same
  cases, played with this mod alone, may hold less on wheels resting on their end-stops.

## Installing

Part of [No More Workarounds](../../../README.md): installed with it, see [Installing](../../../README.md#installing).
On by default; its node of the settings turns it off ([Settings](#settings)).

Keep [Terrain](../../ground/terrain/README.md), [Auto Strut](../../off-rails/auto-strut/README.md) and the
suspension fixes of the [wheels](../README.md) on with it, for the reasons given at the top of this page.
## Settings

Its `WheelCreep` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// 3 patches, each with its own switch under enabled:
// tyreReadsPoses: whether the tyres read how fast their contact slides from how the physics really moved the wheel
// over the last step, so that a parked vessel no longer creeps (true), or from the wheel's Rigidbody velocity, as in
// stock (false).
// tyreRespondsInTime: whether every tyre answers a slide as fast as the stock wheels do (true), or the LT-05 leg's,
// and those of other mods set as slowly, about a second late, as in stock (false).
// staticGrip: whether a slow tyre holds a force that lasts without creeping, so that a rover no longer turns on itself
// as it comes to rest with its brakes off, nor slides towards a docking port pulling it (true), or holds it only while
// it slides, as in stock (false). It needs the two patches above: without tyreReadsPoses, the wheels of a parked
// vessel pull against each other; without tyreRespondsInTime, a light vessel on LT-05 legs swings on itself without
// end.
WheelCreep
{
    enabled = true
    logLevel = Info
    tyreReadsPoses = true
    tyreRespondsInTime = true
    staticGrip = true
}
```
