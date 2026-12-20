using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>The toolbar icon of the suspension window, drawn once: a spring between two plates.</summary>
    internal static class ToolbarIcon
    {
        private static Texture2D icon;

        public static Texture2D Get()
        {
            if (icon != null)
            {
                return icon;
            }
            const int size = 38;
            icon = new Texture2D(size, size, TextureFormat.ARGB32, false);
            Color clear = new Color(0f, 0f, 0f, 0f);
            for (int x = 0; x < size; x++)
            {
                for (int y = 0; y < size; y++)
                {
                    icon.SetPixel(x, y, clear);
                }
            }
            Color white = Color.white;
            Line(icon, 8, 5, 30, 5, white);
            Line(icon, 8, 33, 30, 33, white);
            int[] xs = { 19, 28, 10, 28, 10, 28, 10, 19 };
            for (int i = 0; i + 1 < xs.Length; i++)
            {
                int y0 = 5 + i * 4, y1 = 5 + (i + 1) * 4;
                Line(icon, xs[i], y0, xs[i + 1], y1, white);
            }
            icon.Apply();
            return icon;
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
