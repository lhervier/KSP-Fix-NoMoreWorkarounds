using KSP.UI.Screens;
using UnityEngine;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui.popup;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.titleBar;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>
    /// The suspension window and its toolbar button, in the editors and in flight: the vessel cut into its pieces, a bar
    /// per suspension, and per piece the settings for its full or dry mass, a common spring and the levelling. The window
    /// is a shared PopupController that keeps its own position and open state; this only opens and closes it.
    /// </summary>
    public abstract class SuspensionsUI : MonoBehaviour
    {
        private const string DialogId = "KSPFixNoMoreWorkarounds.Suspensions";

        private ApplicationLauncherButton toolbarButton;
        private SuspensionsViewModel viewModel;
        private PopupController popup;

        /// <summary>The scenes of the toolbar button.</summary>
        protected abstract ApplicationLauncher.AppScenes Scenes { get; }

        private void Start()
        {
            if (!FixedTuning.Enabled)
            {
                Destroy(this);
                return;
            }
            // A question left open by a scene change no longer hides the window.
            LaunchCheck.Asking = false;
            TuningChoices.Defaults();

            viewModel = gameObject.AddComponent<SuspensionsViewModel>();
            popup = new PopupBuilder<TitleBarController, ContentController, MonoBehaviour>()
                .WithHost(gameObject)
                .WithPopupID(DialogId)
                .WithTitle(ModLocalization.GetString("suspensions_title"))
                .WithTitleBarBuilder(new TitleBarBuilder().WithViewModel(viewModel))
                .WithContentBuilder(new ContentBuilder().WithViewModel(viewModel))
                .WithSize(new Vector2(SuspensionsPalette.WindowWidth, SuspensionsPalette.WindowHeight))
                .Build();
            if (popup != null)
            {
                popup.OnOpenChanged.Add(OnOpenChanged);
            }

            GameEvents.onGUIApplicationLauncherReady.Add(AddButton);
            if (ApplicationLauncher.Ready)
            {
                AddButton();
            }
        }

        private void OnDestroy()
        {
            GameEvents.onGUIApplicationLauncherReady.Remove(AddButton);
            if (toolbarButton != null && ApplicationLauncher.Instance != null)
            {
                ApplicationLauncher.Instance.RemoveModApplication(toolbarButton);
            }
            toolbarButton = null;
            if (popup != null)
            {
                popup.OnOpenChanged.Remove(OnOpenChanged);
                popup = null;
            }
        }

        /// <summary>Whether the window is open; false while the launch question is asked.</summary>
        public bool IsOpen => popup != null && popup.IsOpen;

        /// <summary>Opens the window, for the MCP tools.</summary>
        public void Show()
        {
            if (popup != null)
            {
                popup.Show();
            }
        }

        public void Hide()
        {
            if (popup != null)
            {
                popup.Hide();
            }
        }

        private void Update()
        {
            // The launch question covers the window: hide it meanwhile.
            if (popup != null && LaunchCheck.Asking && popup.IsOpen)
            {
                popup.Hide();
            }
        }

        private void OnOpenChanged()
        {
            bool open = IsOpen;
            if (toolbarButton != null)
            {
                if (open)
                {
                    toolbarButton.SetTrue(false);
                }
                else
                {
                    toolbarButton.SetFalse(false);
                }
            }
            if (viewModel != null)
            {
                viewModel.WindowOpen = open;
                if (open)
                {
                    viewModel.Refresh();
                }
            }
        }

        // An instance method: GameEvents refuse static handlers.
        private void AddButton()
        {
            if (toolbarButton != null || ApplicationLauncher.Instance == null)
            {
                return;
            }
            toolbarButton = ApplicationLauncher.Instance.AddModApplication(Show, Hide, null, null, null, null, Scenes,
                ToolbarIcon.Get());
            if (IsOpen)
            {
                toolbarButton.SetTrue(false);
            }
        }
    }

    /// <summary>The suspension window in the editors.</summary>
    [KSPAddon(KSPAddon.Startup.EditorAny, false)]
    public class SuspensionsUIEditor : SuspensionsUI
    {
        protected override ApplicationLauncher.AppScenes Scenes =>
            ApplicationLauncher.AppScenes.VAB | ApplicationLauncher.AppScenes.SPH;
    }

    /// <summary>The suspension window in flight.</summary>
    [KSPAddon(KSPAddon.Startup.Flight, false)]
    public class SuspensionsUIFlight : SuspensionsUI
    {
        protected override ApplicationLauncher.AppScenes Scenes => ApplicationLauncher.AppScenes.FLIGHT;
    }
}
