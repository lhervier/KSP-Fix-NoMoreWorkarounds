using System.Collections.Generic;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>
    /// The parts lit on the vessel, in the window's green, while the mouse is over what stands for them in the window.
    /// </summary>
    internal class PartHighlight
    {
        private readonly List<Part> _parts = new List<Part>();

        /// <summary>Lights the part, as the game does for the parts picked for an action group
        /// (EditorActionPartSelector): always on, until <see cref="Clear"/>. Nothing for a null or a part already lit.</summary>
        public void Add(Part part)
        {
            if (part == null || _parts.Contains(part))
            {
                return;
            }
            _parts.Add(part);
            part.SetHighlightType(Part.HighlightType.AlwaysOn);
            part.SetHighlightColor(SuspensionsPalette.HighlightColor);
            part.SetHighlight(true, false);
        }

        /// <summary>Gives the parts back to the game's own highlighting.</summary>
        public void Clear()
        {
            foreach (Part part in _parts)
            {
                if (part != null)
                {
                    part.SetHighlightDefault();
                }
            }
            _parts.Clear();
        }
    }
}
