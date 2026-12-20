using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>
    /// The toolbar icon of the suspension window, drawn once: a spring between two plates; with a warning, an orange
    /// triangle with an exclamation mark over its lower right corner.
    /// </summary>
    internal static class ToolbarIcon
    {
        private const int Size = 38;

        private static readonly Color Orange = new Color(1f, 0.6f, 0.1f, 1f);
        private static readonly Color Dark = new Color(0.1f, 0.1f, 0.1f, 1f);

        private static Texture2D icon;
        private static Texture2D warning;

        public static Texture2D Get(bool warn = false)
        {
            if (!warn)
            {
                if (icon == null)
                {
                    icon = Spring();
                    icon.Apply();
                }
                return icon;
            }
            if (warning == null)
            {
                warning = Spring();
                Triangle(warning);
                warning.Apply();
            }
            return warning;
        }

        /// <summary>A spring between two plates, white on clear.</summary>
        private static Texture2D Spring()
        {
            Texture2D texture = new Texture2D(Size, Size, TextureFormat.ARGB32, false);
            Color clear = new Color(0f, 0f, 0f, 0f);
            for (int x = 0; x < Size; x++)
            {
                for (int y = 0; y < Size; y++)
                {
                    texture.SetPixel(x, y, clear);
                }
            }
            Color white = Color.white;
            Line(texture, 8, 5, 30, 5, white);
            Line(texture, 8, 33, 30, 33, white);
            int[] xs = { 19, 28, 10, 28, 10, 28, 10, 19 };
            for (int i = 0; i + 1 < xs.Length; i++)
            {
                int y0 = 5 + i * 4, y1 = 5 + (i + 1) * 4;
                Line(texture, xs[i], y0, xs[i + 1], y1, white);
            }
            return texture;
        }

        /// <summary>An orange warning triangle, outlined dark, with an exclamation mark, over the lower right corner.
        /// </summary>
        private static void Triangle(Texture2D texture)
        {
            const int left = 17, right = 37, bottom = 0, top = 18;
            float middle = (left + right) / 2f;
            for (int y = bottom; y <= top; y++)
            {
                // Half the width at this height: the whole base at the bottom, a point at the top.
                float half = (right - left) / 2f * (top - y) / (top - bottom);
                for (int x = left; x <= right; x++)
                {
                    float d = Mathf.Abs(x - middle);
                    if (d <= half + 1.5f)
                    {
                        texture.SetPixel(x, y, d <= half - 0.5f && y > bottom ? Orange : Dark);
                    }
                }
            }
            // The exclamation mark: a bar, then a dot.
            for (int y = 6; y <= 13; y++)
            {
                texture.SetPixel(27, y, Dark);
                texture.SetPixel(28, y, Dark);
            }
            for (int y = 2; y <= 3; y++)
            {
                texture.SetPixel(27, y, Dark);
                texture.SetPixel(28, y, Dark);
            }
        }

        /// <summary>Draws a line two pixels thick.</summary>
        private static void Line(Texture2D texture, int x0, int y0, int x1, int y1, Color color)
        {
            int steps = Mathf.Max(Mathf.Abs(x1 - x0), Mathf.Abs(y1 - y0), 1);
            for (int i = 0; i <= steps; i++)
            {
                int x = Mathf.RoundToInt(Mathf.Lerp(x0, x1, (float)i / steps));
                int y = Mathf.RoundToInt(Mathf.Lerp(y0, y1, (float)i / steps));
                for (int dx = 0; dx <= 1; dx++)
                {
                    for (int dy = 0; dy <= 1; dy++)
                    {
                        if (x + dx < texture.width && y + dy < texture.height)
                        {
                            texture.SetPixel(x + dx, y + dy, color);
                        }
                    }
                }
            }
        }
    }
}
