namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// Who carries whom across a decoupler, a docking port or a claw, as the player said it in the suspension window.
    /// Added by ModuleManager to those parts; saved with the craft and the vessel. It names the two parts, not a parent
    /// and a child: docking may turn the tree over. Read and written by <see cref="Of"/> and <see cref="Declare"/>.
    /// </summary>
    public class ModuleSuspensionLink : PartModule
    {
        /// <summary>What was said: one of the constants below, empty when the player said nothing.</summary>
        [KSPField(isPersistant = true)]
        public string said = "";

        /// <summary>The part on the other side it was said of, by craft id, which a launch keeps.</summary>
        [KSPField(isPersistant = true)]
        public string with = "";

        /// <summary>The side of this part carries the other.</summary>
        public const string Carries = "carries";
        /// <summary>The side of this part stands on the other.</summary>
        public const string Carried = "carried";
        /// <summary>Neither carries the other.</summary>
        public const string Apart = "apart";

        /// <summary>What was said of <paramref name="a"/> towards <paramref name="b"/>, whichever part keeps it; empty
        /// when nothing was.</summary>
        internal static string Of(Part a, Part b)
        {
            if (a == null || b == null)
            {
                return "";
            }
            ModuleSuspensionLink link = a.FindModuleImplementing<ModuleSuspensionLink>();
            if (link != null && link.said != "" && link.with == b.craftID.ToString())
            {
                return link.said;
            }
            link = b.FindModuleImplementing<ModuleSuspensionLink>();
            return link != null && link.said != "" && link.with == a.craftID.ToString() ? Reversed(link.said) : "";
        }

        /// <summary>Keeps what is said of <paramref name="a"/> towards <paramref name="b"/>; empty forgets it.</summary>
        internal static void Declare(Part a, Part b, string what)
        {
            if (a == null || b == null)
            {
                return;
            }
            Forget(a, b);
            Forget(b, a);
            if (what == "")
            {
                return;
            }
            ModuleSuspensionLink link = a.FindModuleImplementing<ModuleSuspensionLink>();
            Part other = b;
            if (link == null)
            {
                link = b.FindModuleImplementing<ModuleSuspensionLink>();
                other = a;
                what = Reversed(what);
            }
            if (link != null)
            {
                link.said = what;
                link.with = other.craftID.ToString();
            }
        }

        private static void Forget(Part part, Part other)
        {
            ModuleSuspensionLink link = part.FindModuleImplementing<ModuleSuspensionLink>();
            if (link != null && link.with == other.craftID.ToString())
            {
                link.said = "";
                link.with = "";
            }
        }

        private static string Reversed(string what)
        {
            return what == Carries ? Carried : what == Carried ? Carries : what;
        }
    }
}
