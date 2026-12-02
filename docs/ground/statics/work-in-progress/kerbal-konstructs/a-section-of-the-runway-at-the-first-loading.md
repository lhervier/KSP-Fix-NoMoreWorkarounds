# Kerbal Konstructs: a section of the runway at the first loading

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#work-in-progress): one
point of the work in progress, on Kerbal Konstructs.

**Status: planned — seen, not explained.** The statics of [Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs)
hang from a stock `PQSCity` and carry the same defect as the KSC's
([The culprit: the statics](../../the-culprit.md)). On a runway it placed on the Mun, this fix
brings the deck back within 0.015 mm from the second loading to the sixth, instead of 17.7 mm on stock,
and the ground beside it within 0.034 mm. At the first loading of a session, a section of the runway
21.3 mm above the deck is still active under the craft. It is not a rounding, and this fix does not touch
it. The readings: [Checking the statics: loading the same save](../../checking/loading.md).

*To test:* why that section of the runway is only there at the first loading of a session — whether
Kerbal Konstructs turns it off afterwards, and whether stock shows it too.
