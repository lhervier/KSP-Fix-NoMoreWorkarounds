# Checking parts lying alone: on the runway

Part of [No More Workarounds](../../../../README.md#stock-workarounds-squads-own-taken-out),
[Lone Part Mass](../README.md#checked): the measurements that check [their culprit](../the-culprit.md) on a static,
parts left alone on the runway of the KSC, the same save loaded ten times on stock, with this mod and `enabled = false`
in the `LonePartMass` node, and with this fix as installed.

A part dropped on the runway lies on a static, not on the terrain, and stock makes it heavier there as
anywhere else. The runway moves at every load on stock, as the ground does
([the statics](../../../ground/statics/README.md)); this fix places it where it was. The readings, the install and the
script are those of [Loading the same save](loading.md).

## The protocol

Unzip [`lone-parts-runway.sfs.zip`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/lone-parts-runway.sfs.zip) into the
folder of a sandbox game and load it: Bill Kerman on EVA on the runway of the KSC, next to the rover of
[`Diag2-Rover.craft`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/Diag2-Rover.craft), and around them six parts
lying alone, each a craft of a single part, taken off the rover in EVA construction and dropped there: two
OX-STAT photovoltaic panels, two Z-400 batteries and two TR-2L rover wheels. Then, by hand, ten times:

1. load the save, and wait 15 seconds: every part has come to rest;
2. set each part as target in turn, in the order of the table below, and *Record*;
3. clear the table before the next load.

![Bill Kerman on the runway, the rover, and the parts lying around it](../imgs/checking/runway/fix-scene.jpg)

*The save loaded with this fix as installed, 5.5 seconds in.*

The campaign is played by [`run-lone-parts.py`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/automation/run-lone-parts.py). In
each install, the log of the session, what the script printed and every line it recorded are in
[`ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/). The line of the fix, once for
each part at each load, is written at the `Debug` level: with this fix as installed, `logLevel = Info` in the
`LonePartMass` node, the log has only `Lone part mass fix installed`.

## On stock

*Highest*, in millimetres, as recorded:

| load | panel 1 | panel 2 | battery 1 | battery 2 | wheel 1 | wheel 2 |
|---|---|---|---|---|---|---|
| 1 | +120.1 | +120.1 | +5.6 | +5.8 | +14,444.5 | +14,408.8 |
| 2 | +105.0 | +105.0 | +0.0 | +0.0 | +13,453.3 | +13,588.7 |
| 3 | +101.7 | +101.7 | +0.0 | +0.0 | +13,510.6 | +13,575.8 |
| 4 | +101.5 | +101.5 | +0.0 | +0.0 | +13,501.6 | +13,439.3 |
| 5 | +110.4 | +110.4 | +0.0 | +1.0 | +13,455.1 | +13,267.5 |
| 6 | +128.5 | +128.5 | +13.8 | +10.6 | +14,434.1 | +14,416.0 |
| 7 | +0.0 | +0.0 | +0.0 | +0.0 | +15,741.3 | +137.2 |
| 8 | +135.4 | +135.5 | +20.7 | +14.6 | +14,554.8 | +14,254.8 |
| 9 | +130.1 | +130.1 | +15.3 | +11.6 | +14,475.6 | +14,527.7 |
| 10 | +125.0 | +124.9 | +10.1 | +8.7 | +14,437.0 | +14,409.4 |

The runway comes back at another height at every load, and the panels and the batteries pop out of it at
most loads, the batteries by up to 21 mm. The wheels are thrown 13 to 16 m up at every load but one.

<p class="thumbs">
<a href="../imgs/checking/runway/stock-load01.jpg"><img src="../imgs/checking/runway/stock-load01.jpg" alt="Load 1 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load02.jpg"><img src="../imgs/checking/runway/stock-load02.jpg" alt="Load 2 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load03.jpg"><img src="../imgs/checking/runway/stock-load03.jpg" alt="Load 3 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load04.jpg"><img src="../imgs/checking/runway/stock-load04.jpg" alt="Load 4 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load05.jpg"><img src="../imgs/checking/runway/stock-load05.jpg" alt="Load 5 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load06.jpg"><img src="../imgs/checking/runway/stock-load06.jpg" alt="Load 6 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load07.jpg"><img src="../imgs/checking/runway/stock-load07.jpg" alt="Load 7 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load08.jpg"><img src="../imgs/checking/runway/stock-load08.jpg" alt="Load 8 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load09.jpg"><img src="../imgs/checking/runway/stock-load09.jpg" alt="Load 9 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/stock-load10.jpg"><img src="../imgs/checking/runway/stock-load10.jpg" alt="Load 10 on stock, read by Diag LandedVessel: one line per part" width="96"></a>
</p>

<details>
<summary>The 10 screenshots</summary>

![Load 1 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load01.jpg)

![Load 2 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load02.jpg)

![Load 3 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load03.jpg)

![Load 4 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load04.jpg)

![Load 5 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load05.jpg)

![Load 6 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load06.jpg)

![Load 7 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load07.jpg)

![Load 8 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load08.jpg)

![Load 9 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load09.jpg)

![Load 10 on stock, read by Diag LandedVessel: one line per part](../imgs/checking/runway/stock-load10.jpg)

</details>

## This mod, `enabled = false` in the `LonePartMass` node

| load | panel 1 | panel 2 | battery 1 | battery 2 | wheel 1 | wheel 2 |
|---|---|---|---|---|---|---|
| 1 | +107.1 | +107.1 | +0.0 | +0.0 | +13,401.2 | +188.5 |
| 2 | +107.3 | +107.3 | +0.0 | +0.0 | +195.6 | +13,403.7 |
| 3 | +107.2 | +107.2 | +0.0 | +0.0 | +13,555.5 | +13,421.2 |
| 4 | +107.3 | +107.3 | +0.0 | +0.0 | +13,219.0 | +13,438.7 |
| 5 | +107.3 | +107.3 | +0.0 | +0.0 | +13,463.1 | +13,507.4 |
| 6 | +107.4 | +107.3 | +0.0 | +0.0 | +13,362.5 | +13,567.7 |
| 7 | +107.3 | +107.3 | +0.0 | +0.0 | +13,587.0 | +13,302.4 |
| 8 | +107.3 | +107.2 | +0.0 | +0.0 | +13,443.9 | +13,538.4 |
| 9 | +107.4 | +107.3 | +0.0 | +0.0 | +13,502.5 | +13,477.8 |
| 10 | +107.3 | +107.3 | +0.0 | +0.0 | +13,317.8 | +13,547.7 |

The batteries never go above where they start; the panels go 107 mm up and fall back at every load, the
same to the tenth of a millimetre. The wheels are still thrown 13 to 14 m up, at every load but one each.

<p class="thumbs">
<a href="../imgs/checking/runway/no-lone-part-mass-load01.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load01.jpg" alt="Load 1 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load02.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load02.jpg" alt="Load 2 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load03.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load03.jpg" alt="Load 3 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load04.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load04.jpg" alt="Load 4 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load05.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load05.jpg" alt="Load 5 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load06.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load06.jpg" alt="Load 6 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load07.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load07.jpg" alt="Load 7 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load08.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load08.jpg" alt="Load 8 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load09.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load09.jpg" alt="Load 9 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/no-lone-part-mass-load10.jpg"><img src="../imgs/checking/runway/no-lone-part-mass-load10.jpg" alt="Load 10 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part" width="96"></a>
</p>

<details>
<summary>The 10 screenshots</summary>

![Load 1 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load01.jpg)

![Load 2 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load02.jpg)

![Load 3 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load03.jpg)

![Load 4 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load04.jpg)

![Load 5 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load05.jpg)

![Load 6 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load06.jpg)

![Load 7 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load07.jpg)

![Load 8 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load08.jpg)

![Load 9 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load09.jpg)

![Load 10 with this fix and the LonePartMass fix off, read by Diag LandedVessel: one line per part](../imgs/checking/runway/no-lone-part-mass-load10.jpg)

</details>

## This fix as installed

| load | panel 1 | panel 2 | battery 1 | battery 2 | wheel 1 | wheel 2 |
|---|---|---|---|---|---|---|
| 1 | +103.5 | +103.5 | +0.0 | +0.0 | +0.0 | +0.0 |
| 2 | +107.3 | +107.2 | +0.0 | +0.0 | +0.0 | +0.0 |
| 3 | +103.5 | +103.3 | +0.0 | +0.0 | +0.0 | +0.0 |
| 4 | +103.4 | +103.4 | +0.0 | +0.0 | +0.0 | +0.0 |
| 5 | +107.2 | +107.2 | +0.0 | +0.0 | +0.0 | +0.0 |
| 6 | +103.4 | +103.4 | +0.0 | +0.0 | +0.0 | +0.0 |
| 7 | +103.4 | +103.3 | +0.0 | +0.0 | +0.0 | +0.0 |
| 8 | +103.4 | +103.3 | +0.0 | +0.0 | +0.0 | +0.0 |
| 9 | +103.4 | +103.4 | +0.0 | +0.0 | +0.0 | +0.0 |
| 10 | +103.4 | +103.2 | +0.0 | +0.0 | +0.0 | +0.0 |

The batteries never go above where they start, and the panels go 103 or 107 mm up at every load and fall back
(107 mm with `enabled = false` in the `LonePartMass` node). The wheels never go up, and none is thrown; they drop 41 to
42 mm at every load (*Moved*): the save was written before this fix held the colliders under a wheel's
suspension where the suspension is at its highest (the `SuspensionColliders` node), and the bracket of the
TR-2L, moved by the suspension then, held the wheel up. Saved again once at rest, they no longer move (below).
Battery 2 ends 20 to 192 mm lower at every load, and still 72 to 126 mm with the save written at rest: it rests
on an edge of its base.

<p class="thumbs">
<a href="../imgs/checking/runway/fix-load01.jpg"><img src="../imgs/checking/runway/fix-load01.jpg" alt="Load 1 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load02.jpg"><img src="../imgs/checking/runway/fix-load02.jpg" alt="Load 2 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load03.jpg"><img src="../imgs/checking/runway/fix-load03.jpg" alt="Load 3 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load04.jpg"><img src="../imgs/checking/runway/fix-load04.jpg" alt="Load 4 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load05.jpg"><img src="../imgs/checking/runway/fix-load05.jpg" alt="Load 5 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load06.jpg"><img src="../imgs/checking/runway/fix-load06.jpg" alt="Load 6 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load07.jpg"><img src="../imgs/checking/runway/fix-load07.jpg" alt="Load 7 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load08.jpg"><img src="../imgs/checking/runway/fix-load08.jpg" alt="Load 8 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load09.jpg"><img src="../imgs/checking/runway/fix-load09.jpg" alt="Load 9 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
<a href="../imgs/checking/runway/fix-load10.jpg"><img src="../imgs/checking/runway/fix-load10.jpg" alt="Load 10 with this fix as installed, read by Diag LandedVessel: one line per part" width="96"></a>
</p>

<details>
<summary>The 10 screenshots</summary>

![Load 1 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load01.jpg)

![Load 2 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load02.jpg)

![Load 3 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load03.jpg)

![Load 4 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load04.jpg)

![Load 5 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load05.jpg)

![Load 6 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load06.jpg)

![Load 7 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load07.jpg)

![Load 8 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load08.jpg)

![Load 9 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load09.jpg)

![Load 10 with this fix as installed, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-load10.jpg)

</details>

![The same scene 5.5 seconds into a load, on stock and with this fix](../imgs/checking/runway/stock-fix-scenes.jpg)

*5.5 seconds into the second load: on stock, left; with this fix as installed, right.*

### Saved again once at rest

A save written with this fix: the save above loaded with this fix as installed, every vessel left to come to
rest (below 5 mm/s for 5 seconds, after 15 seconds at least), saved as `lone-parts-runway-settled`, then the
same ten loads from it, by [`run-all.py --settled`](../../../../ksp-auto-tests/run-all.py) as well. *Moved*, in millimetres:

| load | panel 1 | panel 2 | battery 1 | battery 2 | wheel 1 | wheel 2 |
|---|---|---|---|---|---|---|
| 1 | +0.0 | +0.0 | -0.8 | -75.5 | +0.2 | +0.3 |
| 2 | +0.0 | +0.5 | +3.2 | -126.3 | +0.1 | +0.2 |
| 3 | +0.3 | +0.1 | +2.4 | -121.5 | +0.1 | +0.5 |
| 4 | +0.0 | +0.0 | +2.4 | -126.3 | +0.1 | +0.3 |
| 5 | +0.0 | +0.0 | +0.3 | -71.9 | -0.1 | +0.1 |
| 6 | +0.2 | +0.2 | +2.9 | -126.2 | -0.0 | +0.6 |
| 7 | +0.0 | +0.0 | +2.5 | -113.3 | -0.0 | +0.1 |
| 8 | +0.2 | +0.1 | +2.5 | -126.3 | -0.1 | +0.2 |
| 9 | +0.0 | +0.0 | +2.4 | -126.3 | +0.2 | +0.1 |
| 10 | +0.1 | +0.1 | +2.6 | -126.3 | +0.5 | +0.1 |

The wheels end within 0.6 mm of where they start, and go no higher (*Highest*); the panels still go 103 or 107 mm
up and fall back. Battery 2 still ends lower.

![Load 10 from the save written at rest, read by Diag LandedVessel: one line per part](../imgs/checking/runway/fix-settled-load10.jpg)

## What the measurements say

- **On this mod's runway, the extra mass changes nothing for the parts without a suspension.** The batteries
  and the panels read the same with it and without it, at every load.
- **It throws the wheels**, on the runway as on the ground, and this fix takes it away.
- **The panels' 107 mm are not the extra mass**: they read the same with it and without it, and on stock
  as well, where the moving runway adds to them or takes from them; nor a save written before this fix, since
  they read the same from a save written with it.
- **A wheel saved before this fix drops once, onto the runway**: 41 mm at the first load, then it stays.
