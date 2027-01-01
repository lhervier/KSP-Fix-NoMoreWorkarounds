using com.github.lhervier.ksp.shared;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// The one line, at the top left of the screen, that tells how the alignment of the active vessel's ports goes:
    /// rewritten in place, where a new message each time would pile up.
    /// </summary>
    internal static class AlignmentMessage
    {
        private const float ProgressSeconds = 3f;
        private const float DoneSeconds = 5f;
        private const float ErrorSeconds = 12f;

        private static ScreenMessage line;

        /// <summary>How the alignment goes: replaces the line, for a few seconds.</summary>
        public static void Progress(Vessel vessel, string key, params object[] args)
        {
            Post(vessel, ModLocalization.GetString(key, args), ProgressSeconds);
        }

        /// <summary>The alignment reached its end.</summary>
        public static void Done(Vessel vessel, string key, params object[] args)
        {
            Post(vessel, "<color=#99ff00ff>" + ModLocalization.GetString(key, args) + "</color>", DoneSeconds);
        }

        /// <summary>The alignment stopped before its end: in orange, and longer.</summary>
        public static void Error(Vessel vessel, string key, params object[] args)
        {
            Post(vessel, "<color=#ff9900ff>" + ModLocalization.GetString(key, args) + "</color>", ErrorSeconds);
        }

        private static void Post(Vessel vessel, string text, float seconds)
        {
            if (vessel == null || vessel != FlightGlobals.ActiveVessel)
            {
                return;
            }
            if (line == null)
            {
                line = new ScreenMessage(text, seconds, ScreenMessageStyle.UPPER_LEFT);
            }
            // The game reads the duration on the message: posting a message again does not change it.
            line.duration = seconds;
            ScreenMessages.PostScreenMessage(text, seconds, ScreenMessageStyle.UPPER_LEFT, line);
        }
    }
}
