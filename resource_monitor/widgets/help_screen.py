"""Help screen modal with keyboard shortcuts."""

from textual.app import ComposeResult
from textual.containers import Container
from textual.widgets import Static
from textual.screen import ModalScreen


class HelpScreen(ModalScreen):
    """Modal screen displaying keyboard shortcuts and help information."""

    DEFAULT_CSS = """
    HelpScreen {
        align: center middle;
    }

    HelpScreen > Container {
        width: 60;
        height: auto;
        border: thick $background 80%;
        background: $surface;
        padding: 1 2;
    }

    HelpScreen .help-title {
        text-align: center;
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }

    HelpScreen .help-content {
        margin-top: 1;
    }
    """

    def compose(self) -> ComposeResult:
        """Compose the help screen."""
        with Container():
            yield Static("Resource Monitor TUI - Help", classes="help-title")
            yield Static(
                """
[bold cyan]Keyboard Shortcuts:[/bold cyan]

[yellow]q[/yellow]       - Quit application
[yellow]p[/yellow]       - Pause/Resume updates
[yellow]r[/yellow]       - Force refresh
[yellow]h[/yellow] or [yellow]?[/yellow] - Toggle this help screen
[yellow]1[/yellow]       - Focus CPU widget
[yellow]2[/yellow]       - Focus Memory widget
[yellow]3[/yellow]       - Focus Network widget
[yellow]4[/yellow]       - Focus Disk widget
[yellow]5[/yellow]       - Focus GPU widget (if available)
[yellow]6[/yellow]       - Focus Process table

[bold cyan]Process Table:[/bold cyan]
Click column headers to sort processes
by that column (CPU, Memory, PID, Name)

[bold cyan]Color Indicators:[/bold cyan]
[green]Green[/green]  - Normal (<60%)
[yellow]Yellow[/yellow] - Warning (60-85%)
[red]Red[/red]    - Critical (>85%)

Press [yellow]ESC[/yellow] or [yellow]h[/yellow] to close this help.
                """,
                classes="help-content",
            )

    def on_key(self, event) -> None:
        """Handle key presses."""
        if event.key in ["escape", "h", "question_mark"]:
            self.app.pop_screen()
