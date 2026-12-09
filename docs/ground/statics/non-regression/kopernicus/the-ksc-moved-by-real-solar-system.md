# Kopernicus: the KSC moved by Real Solar System

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on Kopernicus.

**Status: checked, no problem — the KSC is taken out of its sphere where Kopernicus puts it, and put
back.** Kopernicus can move the KSC to another place on the home body. Real Solar System has it
do so, to Cape Canaveral, with a `SpaceCenter` node in its configuration of Earth. Kopernicus does it
through the KSC's own `PQSCity`, before any flight, and this fix places a static from where its
`PQSCity` says it is.

## Checked on Earth

With Kopernicus 248, in a session on Earth of [Scene changes](../stock/scene-changes.md), played before its scripts
with Real Solar System 20.1.3.0: a craft on the
launchpad at Cape Canaveral, through every way of leaving the flight and coming back, a trip to the Moon
included, logged in
[`scene-changes-earth-rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/kopernicus/the-ksc-moved-by-real-solar-system/scene-changes-earth-rss-fix.log.gz).

The KSC is taken out of its sphere at Cape Canaveral at each of the twelve arrivals of a craft in flight
near it, corrected each time by a different amount, from 147 to 1 086 mm, and put back under it before
every scene change, and when the second craft reaches the Moon. The launchpad comes back to the same
place every time, within 0.2 mm, and a craft launched from the SPH stands on the runway. The space centre
opens each time, and every building in it, without an error the session without this fix does not show,
although Kopernicus looks the KSC up under the home body's terrain sphere when it opens (see
[The flag fix](../../limits/kopernicus/the-flag-fix.md#where-kopernicus-looks-for-the-ksc)).
