using System;
using System.IO;
using com.github.lhervier.ksp.shared;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>
    /// The toolbar icon of the suspension window: a shock absorber; with a warning, an orange triangle with an
    /// exclamation mark over its lower right corner. Two images of the mod's Textures folder, drawn from the .svg files
    /// of the icons folder beside this file.
    /// </summary>
    internal static class ToolbarIcon
    {
        private static Texture2D icon;
        private static Texture2D warning;

        public static Texture2D Get(bool warn = false)
        {
            if (!warn)
            {
                return icon != null ? icon : icon = Load("suspensions_icon");
            }
            return warning != null ? warning : warning = Load("suspensions_warning_icon");
        }

        /// <summary>An image of the Textures folder, or a plain white square, said in KSP.log, when it cannot be read.
        /// </summary>
        private static Texture2D Load(string name)
        {
            // Read from disk, not from GameDatabase, which compresses the images and makes no mipmaps: the icon is
            // twice the size it shows at, for a scaled interface, and would come out blurred or jagged.
            string file = Path.Combine(KSPUtil.ApplicationRootPath, "GameData", Constants.ModName, "Textures",
                name + ".png");
            try
            {
                Texture2D texture = new Texture2D(2, 2, TextureFormat.RGBA32, true);
                texture.LoadImage(File.ReadAllBytes(file));
                texture.filterMode = FilterMode.Trilinear;
                texture.wrapMode = TextureWrapMode.Clamp;
                texture.hideFlags = HideFlags.HideAndDontSave;
                return texture;
            }
            catch (Exception e)
            {
                Log.Error($"Could not read the toolbar icon {file}: {e.Message}");
                return Texture2D.whiteTexture;
            }
        }
    }
}
