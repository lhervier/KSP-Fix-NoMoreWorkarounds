# Kerbal Konstructs: a section of the runway at the first loading

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#work-in-progress): one
point of the work in progress, on Kerbal Konstructs.

**Status: planned — seen, not explained.** The statics of [Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs)
hang from a stock `PQSCity` and carry the same defect as the KSC's
([The culprit: the statics](../../the-culprit.md)). On a runway it placed on the Mun, this fix
brings the deck back within 0.014 mm from the second load to the sixth, instead of 22.3 mm on stock,
and the ground beside it within 0.034 mm. At the first load of a session, two sections of the deck,
`Section2_Mesh` and `Section3_Mesh`, have their collider on, and the craft on the runway rests on them,
21.3 mm above the deck; from the second load on, their colliders are off. Stock does the same, read by
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) at every series. It is not a
rounding, and this fix does not touch it. The readings: [Checking the statics: loading the same
save](../../checking/loading.md).

*To test:* why those sections are on at the first load of a session only — which of Kerbal Konstructs or
the game switches their colliders off afterwards, and when.
