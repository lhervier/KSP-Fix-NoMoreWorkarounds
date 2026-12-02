# Mods that look for a static under its sphere

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#work-in-progress): one
point of the work in progress, on other mods.

**Status: planned — two mods read and patched, one read with nothing to patch, the others unknown.** To place a static in double, this fix takes
it out of its terrain sphere ([The fix: the statics](../../the-fix.md)). That changes
the hierarchy of Unity objects, and any mod that looks for a static where stock puts it — among the
children of a body's terrain sphere — or reads its `localPosition` as a position relative to the
centre of the body, will find it missing, or somewhere else.

What limits the exposure: a static is only out of its sphere in flight, while a craft is near it, and it
is put back before every scene change. A mod that looks for it at the main menu, at the space centre or
in an editor finds it where stock puts it.

**Read, and patched.** Each of these two mods looks for a static under its sphere once in flight, and
this fix patches that one place; the patch, and the small change in the mod it stands for, are
described with the fix:

- [Kerbal Konstructs](../../limits/kerbal-konstructs/the-group-editor.md), its group editor, when a
  group is moved with its gizmo;
- [Kopernicus](../../limits/kopernicus/the-flag-fix.md), its flag fix, when a facility is upgraded: not needed
  while the KSC is out of its sphere, which keeps its flags steady, so the patch keeps it from running
  then.

**Read, nothing to patch.** [Kerbal Planetary Base Systems](../../../terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground.md)
never looks up a static.

*To test:* the other mods. Any mod that places things relative to the KSC, or looks up a `PQSCity` or a
`PQSCity2`, is to read; if one of them looks for a static under its sphere in flight, a player would see
something it places or moves, near a craft, end up somewhere else on the body.
