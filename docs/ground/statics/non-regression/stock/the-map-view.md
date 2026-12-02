# The map view

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: nothing to test, read in the code — the markers of the launch sites follow their statics
wherever this fix places them.** The map draws the bodies from scaled space, which this fix does not touch.
What it does to the terrain while the map is open is in
[the map view of the ground](../../../terrain/non-regression/stock/the-map-view.md).

## The launch sites on the map

The map marks each launch site with a node, placed from the site's `Transform`
(`SiteNode`, through `LaunchSite.GetWorldPos`). That `Transform` belongs to a static, which this fix
takes out of its sphere in flight, near a craft (see [The fix: the statics](../../the-fix.md)).
`LaunchSite.GetWorldPos` would look for it by its path under the sphere, and not find it there; but it
only does so when nothing is cached, and `LaunchSite.Setup` caches it when the game loads the planetary
system, long before any flight. The node then follows the `Transform` itself, wherever this fix
places it, and this fix keeps the static at its place on the ground.
