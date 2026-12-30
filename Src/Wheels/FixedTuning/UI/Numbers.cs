using System.Globalization;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>Reads the numbers the player types in the window.</summary>
    internal static class Numbers
    {
        /// <summary>Reads a number typed with a dot or a comma.</summary>
        public static bool Parse(string text, out float value)
        {
            return float.TryParse((text ?? "").Trim().Replace(',', '.'), NumberStyles.Float, CultureInfo.InvariantCulture,
                out value);
        }
    }
}
