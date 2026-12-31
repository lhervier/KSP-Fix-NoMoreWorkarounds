using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles
{
    /// <summary>
    /// The warning triangle beside the spring's values: white, tinted by the image that shows it, its exclamation mark
    /// cut out.
    /// </summary>
    internal static class WarningSprite
    {
        // Drawn larger than shown, then scaled down, for smooth edges.
        private const int Size = 56;

        private static Sprite sprite;

        public static Sprite Get()
        {
            if (sprite != null)
            {
                return sprite;
            }
            var texture = new Texture2D(Size, Size, TextureFormat.RGBA32, true)
            {
                filterMode = FilterMode.Trilinear,
                wrapMode = TextureWrapMode.Clamp,
                hideFlags = HideFlags.HideAndDontSave
            };
            for (int y = 0; y < Size; y++)
            {
                for (int x = 0; x < Size; x++)
                {
                    // From the bottom left corner, 0 to 1; the triangle from 0.08 to 0.94 high.
                    float u = (x + 0.5f) / Size, v = (y + 0.5f) / Size, fromAxis = Mathf.Abs(u - 0.5f);
                    bool triangle = v > 0.08f && fromAxis < 0.49f * (0.94f - v) / 0.86f;
                    bool mark = fromAxis < 0.055f && ((v > 0.36f && v < 0.68f) || (v > 0.18f && v < 0.28f));
                    texture.SetPixel(x, y, new Color(1f, 1f, 1f, triangle && !mark ? 1f : 0f));
                }
            }
            texture.Apply(true);
            sprite = Sprite.Create(texture, new Rect(0f, 0f, Size, Size), new Vector2(0.5f, 0.5f));
            sprite.hideFlags = HideFlags.HideAndDontSave;
            return sprite;
        }
    }
}
