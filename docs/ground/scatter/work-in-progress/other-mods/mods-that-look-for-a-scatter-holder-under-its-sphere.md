# Mods that look for a scatter holder under its sphere

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#work-in-progress): one
point of the work in progress, on other mods.

**Status: planned — with the scatter fix on, as by default; six mods read, the others unknown.** The
scatter fix, on by default, hangs each holder of terrain scatter in use from its quad, outside the body's hierarchy,
instead of the `Scatter <name>` container under the terrain sphere where stock puts it
([The fix: the scatter](../../the-fix.md)). Any mod that finds the holders through the hierarchy
sees the difference both ways: under the sphere, it no longer finds the holders in use; under a quad, it
finds children stock never puts there. This is not only a hypothesis:
[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) finds the holders through the
hierarchy, and has to search both places to see them with the scatter fix on.

What limits the exposure: a mod tripping over it misbehaves around rocks, grass or trees, and one line of
the settings, `enabled = false` in the `Scatter` node, puts every holder back where stock hangs it
([On by default: when to turn it off](../../the-fix.md#on-by-default-when-to-turn-it-off)).

**Read.** Stock, KSP Community Fixes, Kopernicus, Parallax, TUFX and Kerbal Planetary Base Systems: none
of them finds a holder through
the hierarchy
([Other mods that look for the holders](../../the-fix.md#other-mods-that-look-for-the-holders)).

*To test:* every other mod — visual mods such as Scatterer or EVE, planet pack plugins, anything that
walks the terrain's hierarchy. Such a mod would miss the holders where stock puts them, or find
unexpected children under its quads. Nothing says one does. Nothing says none does, and that can only be
checked one mod at a time: read its source for `PQSMod_LandClassScatterQuad`, or for a walk through the
children of a terrain sphere or of a quad.
