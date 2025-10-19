"""Main Textual application for Resource Monitor TUI."""

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Static, DataTable, Sparkline
from textual.reactive import reactive
from textual.binding import Binding

from resource_monitor.config import load_config
from resource_monitor.services import MetricsCollector
from resource_monitor.widgets import HelpScreen
from resource_monitor.utils import format_bytes, format_speed, format_percent, get_usage_color


class CPUWidget(Static):
    """CPU usage widget with sparkline graph."""

    cpu_percent = reactive(0.0)
    cpu_history = reactive([])

    def __init__(self):
        super().__init__()
        self.border_title = "CPU"

    def render(self) -> str:
        """Render CPU widget."""
        color = get_usage_color(self.cpu_percent)
        history_str = ""
        if self.cpu_history:
            # Simple ASCII sparkline
            max_val = max(self.cpu_history) if self.cpu_history else 100
            bars = []
            for val in self.cpu_history[-20:]:  # Last 20 points
                height = int((val / max_val) * 8) if max_val > 0 else 0
                bars.append("▁▂▃▄▅▆▇█"[min(height, 7)])
            history_str = "".join(bars)

        return f"""
[{color}]CPU Usage: {format_percent(self.cpu_percent)}[/{color}]

History: {history_str}
"""


class MemoryWidget(Static):
    """Memory usage widget with details."""

    mem_percent = reactive(0.0)
    mem_used = reactive(0)
    mem_total = reactive(0)

    def __init__(self):
        super().__init__()
        self.border_title = "Memory"

    def render(self) -> str:
        """Render memory widget."""
        color = get_usage_color(self.mem_percent)
        used_str = format_bytes(self.mem_used)
        total_str = format_bytes(self.mem_total)

        return f"""
[{color}]Memory: {format_percent(self.mem_percent)}[/{color}]

Used: {used_str} / {total_str}
"""


class NetworkWidget(Static):
    """Network activity widget."""

    upload_speed = reactive(0.0)
    download_speed = reactive(0.0)

    def __init__(self):
        super().__init__()
        self.border_title = "Network"

    def render(self) -> str:
        """Render network widget."""
        up_str = format_speed(self.upload_speed)
        down_str = format_speed(self.download_speed)

        return f"""
[cyan]↑ Upload:[/cyan]   {up_str}
[green]↓ Download:[/green] {down_str}
"""


class DiskWidget(Static):
    """Disk usage widget."""

    disks = reactive([])

    def __init__(self):
        super().__init__()
        self.border_title = "Disks"

    def render(self) -> str:
        """Render disk widget."""
        if not self.disks:
            return "[dim]No disks detected[/dim]"

        lines = []
        for disk in self.disks[:3]:  # Show top 3 disks
            color = get_usage_color(disk["percent"])
            mount = disk["mountpoint"][:20]  # Truncate long paths
            used = format_bytes(disk["used"])
            total = format_bytes(disk["total"])
            lines.append(
                f"[{color}]{mount}: {format_percent(disk['percent'])}[/{color}]"
            )
            lines.append(f"  {used} / {total}")

        return "\n".join(lines)


class GPUWidget(Static):
    """GPU monitoring widget."""

    gpu_available = reactive(False)
    gpu_name = reactive("")
    gpu_percent = reactive(0.0)
    gpu_temp = reactive(0.0)

    def __init__(self):
        super().__init__()
        self.border_title = "GPU"

    def render(self) -> str:
        """Render GPU widget."""
        if not self.gpu_available:
            return "[dim]GPU: Not Available[/dim]"

        color = get_usage_color(self.gpu_percent)
        temp_color = "red" if self.gpu_temp > 80 else "yellow" if self.gpu_temp > 70 else "cyan"

        return f"""
{self.gpu_name[:30]}

[{color}]Usage: {format_percent(self.gpu_percent)}[/{color}]
[{temp_color}]Temp: {self.gpu_temp:.1f}°C[/{temp_color}]
"""


class ProcessTableWidget(Static):
    """Process table widget."""

    processes = reactive([])

    def __init__(self):
        super().__init__()
        self.border_title = "Top Processes"

    def render(self) -> str:
        """Render process table."""
        if not self.processes:
            return "[dim]No processes[/dim]"

        lines = ["[bold]PID      NAME                CPU%   MEM%[/bold]"]

        for proc in self.processes[:10]:  # Top 10
            pid = str(proc["pid"]).ljust(8)
            name = proc["name"][:20].ljust(20)
            cpu_color = get_usage_color(proc["cpu_percent"])
            mem_color = get_usage_color(proc["memory_percent"])

            lines.append(
                f"{pid} {name} [{cpu_color}]{proc['cpu_percent']:5.1f}%[/{cpu_color}] "
                f"[{mem_color}]{proc['memory_percent']:5.1f}%[/{mem_color}]"
            )

        return "\n".join(lines)


class ResourceMonitorApp(App):
    """Main TUI application for resource monitoring."""

    CSS = """
    Screen {
        background: $surface;
    }

    Header {
        background: $accent;
    }

    Footer {
        background: $panel;
    }

    Static {
        border: solid $primary;
        padding: 1;
        margin: 1;
        height: auto;
    }

    .top-row {
        height: 12;
    }

    .middle-row {
        height: 12;
    }

    .bottom-row {
        height: 20;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("p", "toggle_pause", "Pause"),
        Binding("r", "refresh", "Refresh"),
        Binding("h", "show_help", "Help"),
        Binding("question_mark", "show_help", "Help"),
    ]

    paused = reactive(False)

    def __init__(self):
        super().__init__()
        self.config = load_config()
        self.collector = MetricsCollector(self.config)

        # Widget references
        self.cpu_widget = CPUWidget()
        self.memory_widget = MemoryWidget()
        self.network_widget = NetworkWidget()
        self.disk_widget = DiskWidget()
        self.gpu_widget = GPUWidget()
        self.process_widget = ProcessTableWidget()

    def compose(self) -> ComposeResult:
        """Compose the application layout."""
        yield Header(show_clock=True)

        with Vertical():
            with Horizontal(classes="top-row"):
                yield self.cpu_widget
                yield self.memory_widget

            with Horizontal(classes="middle-row"):
                yield self.network_widget
                yield self.disk_widget
                yield self.gpu_widget

            with Container(classes="bottom-row"):
                yield self.process_widget

        yield Footer()

    def on_mount(self) -> None:
        """Start metrics collection when app mounts."""
        self.title = "Resource Monitor TUI"
        self.sub_title = "Real-time System Monitoring"

        # Set up timer for periodic updates
        self.set_interval(self.config.refresh_rate, self.update_metrics)

    async def update_metrics(self) -> None:
        """Collect and update all metrics."""
        if self.paused:
            return

        try:
            metrics = await self.collector.collect_all()

            # Update CPU widget
            if "cpu" in metrics:
                self.cpu_widget.cpu_percent = metrics["cpu"]["overall"]
                self.cpu_widget.cpu_history = metrics["cpu"].get("history", [])

            # Update Memory widget
            if "memory" in metrics:
                self.memory_widget.mem_percent = metrics["memory"]["percent"]
                self.memory_widget.mem_used = metrics["memory"]["used"]
                self.memory_widget.mem_total = metrics["memory"]["total"]

            # Update Network widget
            if "network" in metrics:
                self.network_widget.upload_speed = metrics["network"]["upload_speed"]
                self.network_widget.download_speed = metrics["network"][
                    "download_speed"
                ]

            # Update Disk widget
            if "disks" in metrics:
                self.disk_widget.disks = metrics["disks"]

            # Update GPU widget
            if "gpu" in metrics:
                self.gpu_widget.gpu_available = metrics["gpu"]["available"]
                if metrics["gpu"]["available"]:
                    self.gpu_widget.gpu_name = metrics["gpu"]["name"]
                    self.gpu_widget.gpu_percent = metrics["gpu"]["percent"]
                    self.gpu_widget.gpu_temp = metrics["gpu"]["temperature"]

            # Update Process widget
            if "processes" in metrics:
                self.process_widget.processes = metrics["processes"]

        except Exception:
            # Silently ignore errors during updates
            pass

    def action_toggle_pause(self) -> None:
        """Toggle pause state."""
        self.paused = not self.paused
        status = "PAUSED" if self.paused else "RUNNING"
        self.sub_title = f"Real-time System Monitoring [{status}]"

    def action_refresh(self) -> None:
        """Force refresh of metrics."""
        self.paused = False
        self.sub_title = "Real-time System Monitoring [RUNNING]"

    def action_show_help(self) -> None:
        """Show help screen."""
        self.push_screen(HelpScreen())
