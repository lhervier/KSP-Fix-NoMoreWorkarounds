using System.Collections.Generic;
using HarmonyLib;
using KSP.UI.Screens;
using KSP.UI.Screens.Flight;
using UnityEngine;
using UnityEngine.UI;

namespace com.github.lhervier.ksp.nmw.ui.brakesbutton
{
    /// <summary>
    /// Lets the clicks through the altimeter's frame to the brakes, lights and gear buttons beneath it, at every
    /// point where the frame does not show over them, and leaves every other click to the frame as on stock.
    ///
    /// The frame (with its gauges and its drawer of buttons) is drawn after those buttons, so it takes the
    /// clicks first. Its rectangle, transparent at its edges, reaches under the lower left of the brakes button:
    /// there, the player sees the button but the click reaches the frame, and does nothing.
    /// </summary>
    internal class AltimeterFrameFilter : MonoBehaviour, ICanvasRaycastFilter
    {
        // The alpha from which a pixel of the frame counts as shown: below it, what lies beneath shows through
        // more than the frame hides it.
        private const float ShownAlpha = 0.5f;

        // The action groups whose buttons the frame lets the clicks through to.
        private static readonly KSPActionGroup[] Groups =
        {
            KSPActionGroup.Brakes, KSPActionGroup.Light, KSPActionGroup.Gear
        };

        // The alpha of each sprite the frame shows, read once and kept for the whole game; null for a sprite
        // that could not be read, taken as opaque.
        private static readonly Dictionary<Sprite, SpriteAlpha> spriteAlphas = new Dictionary<Sprite, SpriteAlpha>();

        // The buttons beneath the frame that clicks may go through to.
        private List<ActionGroupToggleButton> buttons;

        // Everything drawn as part of the frame, itself included.
        private Graphic[] graphics;

        // The last answer, for the point and frame it was given for: every image of the frame asks for each
        // raycast.
        private int lastFrame = -1;
        private Vector2 lastPoint;
        private bool lastValid = true;

        // The button the last raycast went through the frame to, if any, for the log.
        private ActionGroupToggleButton passingTo;

        /// <summary>Patches AltimeterSliderButtons.Start with <see cref="Postfix"/>.</summary>
        public static void Install(Harmony harmony)
        {
            var target = AccessTools.Method(typeof(AltimeterSliderButtons), "Start");
            harmony.Patch(target, postfix: new HarmonyMethod(typeof(AltimeterFrameFilter), nameof(Postfix)));
        }

        /// <summary>Puts this fix on the altimeter's frame of <paramref name="__instance"/>, once stock has set it up.</summary>
        private static void Postfix(AltimeterSliderButtons __instance)
        {
            if (__instance.GetComponent<AltimeterFrameFilter>() == null)
            {
                __instance.gameObject.AddComponent<AltimeterFrameFilter>().Init();
            }
        }

        /// <summary>
        /// Finds the brakes, lights and gear buttons the frame is drawn over, and what the frame draws. Removes
        /// itself, leaving the frame as on stock, when there is no such button.
        /// </summary>
        private void Init()
        {
            Transform parent = transform.parent;
            buttons = new List<ActionGroupToggleButton>();
            if (parent != null)
            {
                int frameIndex = transform.GetSiblingIndex();
                foreach (ActionGroupToggleButton button in parent.GetComponentsInChildren<ActionGroupToggleButton>(true))
                {
                    if (System.Array.IndexOf(Groups, button.group) >= 0 && DrawnBefore(button.transform, parent, frameIndex))
                    {
                        buttons.Add(button);
                    }
                }
            }
            if (buttons.Count == 0)
            {
                Log.Warning("No brakes, lights or gear button beneath the altimeter's frame, it is left as on stock");
                Destroy(this);
                return;
            }
            graphics = GetComponentsInChildren<Graphic>(true);
            Log.Debug($"Altimeter frame found, {graphics.Length} images, drawn over the buttons " +
                string.Join(", ", buttons.ConvertAll(b => b.group.ToString())));
        }

        /// <summary>
        /// Whether <paramref name="child"/>, under <paramref name="parent"/>, is drawn before the child of
        /// <paramref name="parent"/> at <paramref name="frameIndex"/>.
        /// </summary>
        private static bool DrawnBefore(Transform child, Transform parent, int frameIndex)
        {
            // Up to the child of parent that holds it: siblings are drawn in their order.
            while (child.parent != parent)
            {
                child = child.parent;
            }
            return child.GetSiblingIndex() < frameIndex;
        }

        /// <summary>
        /// Whether the frame, or the part of it at <paramref name="screenPoint"/>, takes the raycast: false over
        /// a brakes, lights or gear button where nothing of the frame shows, true anywhere else. Unity asks every
        /// filter on an image and its parents, so this answers for the whole frame.
        /// </summary>
        public bool IsRaycastLocationValid(Vector2 screenPoint, Camera eventCamera)
        {
            if (Time.frameCount == lastFrame && screenPoint == lastPoint)
            {
                return lastValid;
            }
            ActionGroupToggleButton button = ButtonAt(screenPoint, eventCamera);
            bool valid = button == null || FrameShowsAt(screenPoint, eventCamera);
            lastFrame = Time.frameCount;
            lastPoint = screenPoint;
            lastValid = valid;
            LogPassing(valid ? null : button, screenPoint);
            return valid;
        }

        private void LateUpdate()
        {
            // No raycast reached the frame this frame: the pointer went off it, where no point is known.
            if (lastFrame != Time.frameCount)
            {
                LogPassing(null, null);
            }
        }

        /// <summary>
        /// Writes a Debug line when the button the clicks go through the frame to changes, with the pointer's
        /// position in pixels from the top left corner of the screen when known.
        /// </summary>
        private void LogPassing(ActionGroupToggleButton button, Vector2? screenPoint)
        {
            if (button == passingTo)
            {
                return;
            }
            if (Log.IsDebugEnabled)
            {
                // Unity counts y up from the bottom of the screen; the line counts it down from the top.
                string point = screenPoint.HasValue
                    ? $"Pointer at ({screenPoint.Value.x:F0}, {Screen.height - 1 - screenPoint.Value.y:F0})"
                    : "Pointer off the altimeter's frame";
                Log.Debug(button != null
                    ? $"{point}, over the {button.group} button where the altimeter's frame does not show: clicks go through to the button"
                    : $"{point}: clicks no longer go through the altimeter's frame");
            }
            passingTo = button;
        }

        /// <summary>The brakes, lights or gear button shown at <paramref name="screenPoint"/>, or null.</summary>
        private ActionGroupToggleButton ButtonAt(Vector2 screenPoint, Camera eventCamera)
        {
            foreach (ActionGroupToggleButton button in buttons)
            {
                if (button != null && button.gameObject.activeInHierarchy &&
                    RectTransformUtility.RectangleContainsScreenPoint((RectTransform)button.transform, screenPoint, eventCamera))
                {
                    return button;
                }
            }
            return null;
        }

        /// <summary>Whether something of the frame shows at <paramref name="screenPoint"/>.</summary>
        private bool FrameShowsAt(Vector2 screenPoint, Camera eventCamera)
        {
            foreach (Graphic graphic in graphics)
            {
                if (graphic == null || !graphic.isActiveAndEnabled || graphic.canvasRenderer.cull)
                {
                    continue;
                }
                float alpha = graphic.color.a * graphic.canvasRenderer.GetInheritedAlpha();
                if (alpha < ShownAlpha ||
                    !RectTransformUtility.RectangleContainsScreenPoint(graphic.rectTransform, screenPoint, eventCamera))
                {
                    continue;
                }
                if (alpha * PixelAlpha(graphic, screenPoint, eventCamera) >= ShownAlpha)
                {
                    return true;
                }
            }
            return false;
        }

        /// <summary>
        /// The alpha <paramref name="graphic"/> draws at <paramref name="screenPoint"/>, its colour left out: that
        /// of its sprite's pixel for an image that stretches its sprite, 1 for anything else.
        /// </summary>
        private static float PixelAlpha(Graphic graphic, Vector2 screenPoint, Camera eventCamera)
        {
            Image image = graphic as Image;
            // Text, a sliced or tiled image: taken as opaque over its whole rectangle, as stock takes its clicks.
            if (image == null || image.sprite == null || (image.type != Image.Type.Simple && image.type != Image.Type.Filled))
            {
                return 1f;
            }
            SpriteAlpha sprite = AlphaOf(image.sprite);
            if (sprite == null)
            {
                return 1f;
            }
            Vector2 local;
            if (!RectTransformUtility.ScreenPointToLocalPointInRectangle(image.rectTransform, screenPoint, eventCamera, out local))
            {
                return 1f;
            }
            // From the pivot to the lower left corner, then to the sprite's pixels, as Image.IsRaycastLocationValid
            // maps a point for its own alpha test.
            Rect rect = image.GetPixelAdjustedRect();
            Vector2 pivot = image.rectTransform.pivot;
            float x = (local.x + pivot.x * rect.width) * image.sprite.rect.width / rect.width;
            float y = (local.y + pivot.y * rect.height) * image.sprite.rect.height / rect.height;
            return sprite.At(Mathf.FloorToInt(x), Mathf.FloorToInt(y));
        }

        /// <summary>The alpha of <paramref name="sprite"/>'s pixels, read once; null when it cannot be read.</summary>
        private static SpriteAlpha AlphaOf(Sprite sprite)
        {
            SpriteAlpha alpha;
            if (!spriteAlphas.TryGetValue(sprite, out alpha))
            {
                alpha = SpriteAlpha.Read(sprite);
                spriteAlphas[sprite] = alpha;
            }
            return alpha;
        }

        /// <summary>The alpha of a sprite's pixels, copied from its texture.</summary>
        private class SpriteAlpha
        {
            private readonly int width;
            private readonly int height;
            private readonly byte[] alpha;

            private SpriteAlpha(int width, int height, byte[] alpha)
            {
                this.width = width;
                this.height = height;
                this.alpha = alpha;
            }

            /// <summary>The alpha of the pixel at <paramref name="x"/>, <paramref name="y"/> from the lower left; 0 outside.</summary>
            public float At(int x, int y)
            {
                if (x < 0 || y < 0 || x >= width || y >= height)
                {
                    return 0f;
                }
                return alpha[y * width + x] / 255f;
            }

            /// <summary>
            /// Reads the alpha of <paramref name="sprite"/>'s pixels from its texture, readable or not. Returns null,
            /// with a warning, when it cannot.
            /// </summary>
            public static SpriteAlpha Read(Sprite sprite)
            {
                Texture2D texture = sprite.texture;
                if (texture == null)
                {
                    return null;
                }
                // The textures of the game's interface cannot be read from the CPU: the texture is drawn into a
                // render texture, and the sprite's part of it read back once.
                Rect area = sprite.textureRect;
                int x = Mathf.FloorToInt(area.x), y = Mathf.FloorToInt(area.y);
                int width = Mathf.Max(1, Mathf.RoundToInt(area.width)), height = Mathf.Max(1, Mathf.RoundToInt(area.height));
                RenderTexture previous = RenderTexture.active;
                RenderTexture target = RenderTexture.GetTemporary(texture.width, texture.height, 0,
                    RenderTextureFormat.ARGB32, RenderTextureReadWrite.Linear);
                Texture2D copy = null;
                try
                {
                    Graphics.Blit(texture, target);
                    RenderTexture.active = target;
                    copy = new Texture2D(width, height, TextureFormat.RGBA32, false);
                    copy.ReadPixels(new Rect(x, y, width, height), 0, 0, false);
                    Color32[] pixels = copy.GetPixels32();
                    byte[] alpha = new byte[pixels.Length];
                    int shown = 0;
                    for (int i = 0; i < pixels.Length; i++)
                    {
                        alpha[i] = pixels[i].a;
                        if (alpha[i] >= ShownAlpha * 255f)
                        {
                            shown++;
                        }
                    }
                    Log.Debug($"Read the sprite {sprite.name} of the altimeter's frame: {width} x {height} pixels, " +
                        $"{100 * shown / pixels.Length} % shown");
                    return new SpriteAlpha(width, height, alpha);
                }
                catch (System.Exception e)
                {
                    Log.Warning($"Could not read the sprite {sprite.name} of the altimeter's frame, " +
                        $"it takes the clicks over its whole rectangle as on stock: {e.Message}");
                    return null;
                }
                finally
                {
                    RenderTexture.active = previous;
                    RenderTexture.ReleaseTemporary(target);
                    if (copy != null)
                    {
                        Destroy(copy);
                    }
                }
            }
        }
    }
}
