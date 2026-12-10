# A launch pad placed by a mission

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: nothing to test, read in the code — a mission places its launch pads before any flight, where this
fix does nothing; and on stock, no craft can be launched from such a pad.**

## What the mission does to its launch pad

A mission of Making History can place a launch pad of its own, anywhere on a body: a *Create Launch Site* node
linked to the start node of the mission. KSP builds it while the game runs rather than with the planets, from the
mobile launch pad of the expansion (`PSystemSetup.mobileLaunchSitePrefab`), as a `PQSCity2` hung from the sphere of
the body. Like the launch sites of the desert, it is a static this fix takes out of its sphere in flight, near a
craft (see [The fix: the statics](../../the-fix.md)).

Unlike them, stock code calls one more method on it, and only there.
`LaunchSiteSituation.createLaunchSiteObject` places the pad, waits one frame (`yield return null`), then calls
`PQSCity2.SetBody`, which finds the body by looking up the hierarchy from the pad
(`GetComponentInParent<CelestialBody>`), and writes the pad's `localPosition` in the frame of the sphere. It is the
only call of `SetBody` in KSP. Taken out of its sphere in that frame, the pad would find no body: `PQSCity2.Orientate`
would then write to `KSP.log` that it *is not parented to a valid CelestialBody*. This fix puts a static back under
its sphere for the time of that call (`StaticsFix`, `SetBody2Patch`), as it does for every stock method that reads
its parents.

## When it does it

That frame never comes in flight. `LaunchSiteSituation.createLaunchSiteObject` is reached only through
`LaunchSiteSituation.AddLaunchSite`, from `Mission.GenerateMissionLaunchSites`, which places only the pads of the
nodes linked to the start node (`MENode.IsLaunchPadNode`, `MENode.IsDockedToStartNode`; `ActionCreateLaunchSite.Fire`
does nothing else). `Mission.GenerateMissionLaunchSites` is called:

- by `MissionSystem.SetupMissionGame`, while the game of the mission is set up: from the main menu (*Play Missions*,
  `MissionPlayDialog`), or from the Mission Builder when it tests the mission (`MissionEditorLogic`);
- by `MissionsApp`, when the Mission Builder tests the mission from the editor.

The Mission Builder itself calls `LaunchSiteSituation.AddLaunchSite` with `createObject: false`
(`MEGUIParameterLaunchSiteSituation`): a launch site with no pad, no `PQSCity2`. None of these is the flight scene,
and this fix takes statics out in flight only (`StaticsFix.IsWithinReach`: never outside it). So `SetBody` always
finds the pad under its sphere; the patch of `SetBody` only guards against a mod that would place such a pad in
flight.

## Why it cannot be played on stock

The test it would take: a mission whose start node places a launch pad and opens the VAB; played from the main menu
with this fix, a craft launched from that pad, standing on it, the feet of the pad on the ground, and no line saying
that the pad *is not parented to a valid CelestialBody*.

KSP places the pad and adds it to its launch sites, but never finds it again by its name.
`PSystemSetup.GetLaunchSite` passes over a launch site whose `BundleName` is neither empty, `stock` nor
`makinghistory_assets`, and the constructor of `LaunchSite` that `LaunchSiteSituation.createLaunchSiteObject` calls
leaves it unset (`null`). Everything that looks a launch site up by its name goes through `GetLaunchSite`, so:

- the pad is missing from the launch site selector of the VAB (`UILaunchsiteController`);
- a mission that spawns a craft on it does not start: `MissionSystem` writes *Unable to find LaunchSite for Vessel*
  and gives up.

We see no other way to put a craft on that pad. If you find one, an issue or a pull request is welcome;
[the mission we used](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-launch-pad-placed-by-a-mission/Missions)
places the pad on Kerbin, at latitude 3.1597°, longitude −141.1279°, and opens the VAB. To see the pad missing:
copy its folder into `Missions` of KSP, play it from the main menu, and open the launch site selector of the VAB.
