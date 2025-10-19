# Architecture Specification: Resource Monitor TUI

**Project:** resource-monitor-tui
**Date:** 2025-10-18
**Based on:** Scout Report v1.0

## System Architecture Overview

### Architecture Diagram
```
┌──────────────────────────────────────────────────────────────────┐
│                     RESOURCE MONITOR TUI                         │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │              UI Layer (Textual App)                    │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐            │    │
│  │  │CPU Widget│  │Mem Widget│  │Net Widget│  ...       │    │
│  │  └──────────┘  └──────────┘  └──────────┘            │    │
│  │  ┌──────────────────────────────────────┐            │    │
│  │  │      Process Table Widget            │            │    │
│  │  └──────────────────────────────────────┘            │    │
│  │  ┌──────────────────────────────────────┐            │    │
│  │  │         Help Screen Modal            │            │    │
│  │  └──────────────────────────────────────┘            │    │
│  └────────────────────────────────────────────────────────┘    │
│                          ↕ Reactive Properties                   │
│  ┌────────────────────────────────────────────────────────┐    │
│  │           Service Layer (Data Collection)              │    │
│  │  ┌──────────────────────────────────────────────┐     │    │
│  │  │      MetricsCollector (Orchestrator)         │     │    │
│  │  └──────────────────────────────────────────────┘     │    │
│  │         ↓          ↓          ↓          ↓             │    │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐    │    │
│  │  │CPU Srv  │ │Mem Srv  │ │Net Srv  │ │Proc Srv │    │    │
│  │  └─────────┘ └─────────┘ └─────────┘ └─────────┘    │    │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────────────────┐    │    │
│  │  │Disk Srv │ │GPU Srv  │ │HistoricalDataMgr    │    │    │
│  │  └─────────┘ └─────────┘ └─────────────────────┘    │    │
│  └────────────────────────────────────────────────────────┘    │
│                          ↕ System Calls                         │
│  ┌────────────────────────────────────────────────────────┐    │
│  │          Data Access Layer (System APIs)               │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐            │    │
│  │  │  psutil  │  │nvidia-ml │  │ sensors  │            │    │
│  │  └──────────┘  └──────────┘  └──────────┘            │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

## Complete File and Directory Structure

```
resource-monitor-tui/
├── pyproject.toml                 # Project metadata and dependencies
├── setup.py                       # Setup script (for compatibility)
├── README.md                      # User documentation
├── LICENSE                        # MIT License
├── .gitignore                     # Git ignore rules
├── config.toml                    # Default configuration
│
├── resource_monitor/              # Main package
│   ├── __init__.py               # Package initialization
│   ├── __main__.py               # Entry point for python -m
│   ├── app.py                    # Main Textual application
│   │
│   ├── widgets/                  # UI widget components
│   │   ├── __init__.py
│   │   ├── cpu_widget.py         # CPU usage display with graph
│   │   ├── memory_widget.py      # Memory usage display with graph
│   │   ├── network_widget.py     # Network activity display
│   │   ├── disk_widget.py        # Disk usage display
│   │   ├── gpu_widget.py         # GPU monitoring (optional)
│   │   ├── temperature_widget.py # System temperature sensors
│   │   ├── process_table.py      # Sortable process table
│   │   └── help_screen.py        # Help modal with keybindings
│   │
│   ├── services/                 # Data collection services
│   │   ├── __init__.py
│   │   ├── metrics_collector.py  # Main orchestrator
│   │   ├── cpu_monitor.py        # CPU data collection
│   │   ├── memory_monitor.py     # Memory data collection
│   │   ├── network_monitor.py    # Network data collection
│   │   ├── disk_monitor.py       # Disk data collection
│   │   ├── gpu_monitor.py        # GPU data collection (optional)
│   │   ├── process_monitor.py    # Process enumeration
│   │   ├── temperature_monitor.py # Temperature sensor reading
│   │   └── historical_data.py    # Historical data management
│   │
│   ├── models/                   # Data models
│   │   ├── __init__.py
│   │   ├── metrics.py            # Metrics data classes
│   │   └── process_info.py       # Process information model
│   │
│   ├── config/                   # Configuration management
│   │   ├── __init__.py
│   │   └── config_loader.py      # TOML configuration loader
│   │
│   └── utils/                    # Utility functions
│       ├── __init__.py
│       ├── formatters.py         # Data formatting (bytes, percentages)
│       └── colors.py             # Color threshold calculations
│
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── conftest.py               # Pytest configuration and fixtures
│   │
│   ├── unit/                     # Unit tests
│   │   ├── __init__.py
│   │   ├── test_cpu_monitor.py
│   │   ├── test_memory_monitor.py
│   │   ├── test_network_monitor.py
│   │   ├── test_disk_monitor.py
│   │   ├── test_gpu_monitor.py
│   │   ├── test_process_monitor.py
│   │   ├── test_historical_data.py
│   │   ├── test_formatters.py
│   │   ├── test_colors.py
│   │   └── test_config_loader.py
│   │
│   └── integration/              # Integration tests
│       ├── __init__.py
│       ├── test_metrics_collector.py
│       └── test_app_startup.py
│
└── docs/                         # Documentation
    ├── INSTALLATION.md
    ├── USAGE.md
    ├── ARCHITECTURE.md
    ├── TESTING.md
    └── API.md
```

## Module Specifications

### 1. Entry Point and Main Application

#### `resource_monitor/__main__.py`
**Purpose:** Entry point for `python -m resource_monitor`
**Responsibilities:**
- Parse command-line arguments (--config, --refresh-rate, --help)
- Load configuration
- Initialize and run the Textual app
- Handle top-level exceptions

**Key Functions:**
```python
def main() -> None:
    """Entry point for the application."""
    # Parse args, load config, run app
```

#### `resource_monitor/app.py`
**Purpose:** Main Textual application class
**Responsibilities:**
- Compose all widgets into layout
- Handle keyboard shortcuts
- Manage application state (paused, running)
- Coordinate metrics collection timer
- Handle help screen toggle

**Key Classes:**
```python
class ResourceMonitorApp(App):
    """Main TUI application."""

    # Reactive properties
    paused = reactive(False)

    # Composition
    def compose() -> ComposeResult:
        # Yield all widgets in layout

    # Event handlers
    def on_mount() -> None:
        # Start metrics collection timer

    async def action_toggle_pause() -> None:
        # Pause/resume updates

    async def action_show_help() -> None:
        # Show help screen

    async def action_quit() -> None:
        # Exit application
```

**Keyboard Bindings:**
- `q`: Quit
- `p`: Pause/resume
- `r`: Force refresh
- `h` or `?`: Show help
- `1-6`: Focus specific widget

### 2. Widget Layer

#### `resource_monitor/widgets/cpu_widget.py`
**Purpose:** Display CPU usage with historical graph
**UI Elements:**
- Overall CPU percentage (large, colored)
- Per-core usage bars
- Historical sparkline graph (60 points)
- Color-coded by threshold

**Reactive Properties:**
```python
class CPUWidget(Static):
    cpu_percent = reactive(0.0)
    core_percents = reactive([])
    history = reactive([])
```

#### `resource_monitor/widgets/memory_widget.py`
**Purpose:** Display memory usage with historical graph
**UI Elements:**
- Used/Total memory (GB)
- Usage percentage bar
- Historical sparkline graph
- Swap usage (if available)

**Reactive Properties:**
```python
class MemoryWidget(Static):
    mem_percent = reactive(0.0)
    mem_used = reactive(0)
    mem_total = reactive(0)
    history = reactive([])
```

#### `resource_monitor/widgets/network_widget.py`
**Purpose:** Display network activity
**UI Elements:**
- Upload speed (KB/s, MB/s)
- Download speed (KB/s, MB/s)
- Historical graph of bandwidth
- Total bytes sent/received

**Reactive Properties:**
```python
class NetworkWidget(Static):
    upload_speed = reactive(0.0)
    download_speed = reactive(0.0)
    history_upload = reactive([])
    history_download = reactive([])
```

#### `resource_monitor/widgets/disk_widget.py`
**Purpose:** Display disk usage for all mounted drives
**UI Elements:**
- List of partitions with usage bars
- Used/Total for each drive
- Read/write activity (if available)

**Reactive Properties:**
```python
class DiskWidget(Static):
    disks = reactive([])  # List of DiskInfo objects
```

#### `resource_monitor/widgets/gpu_widget.py`
**Purpose:** Display GPU metrics (if available)
**UI Elements:**
- GPU name and index
- Usage percentage
- Temperature (°C)
- Memory usage
- "GPU Not Available" message if no GPU

**Reactive Properties:**
```python
class GPUWidget(Static):
    gpu_available = reactive(False)
    gpu_percent = reactive(0.0)
    gpu_temp = reactive(0.0)
    gpu_mem_used = reactive(0)
```

#### `resource_monitor/widgets/temperature_widget.py`
**Purpose:** Display system temperature sensors
**UI Elements:**
- List of sensors with temperatures
- Color-coded by temperature threshold
- Platform-specific (may not be available)

**Reactive Properties:**
```python
class TemperatureWidget(Static):
    sensors = reactive([])  # List of SensorInfo
```

#### `resource_monitor/widgets/process_table.py`
**Purpose:** Sortable table of top processes
**UI Elements:**
- DataTable with columns: PID, Name, CPU%, Memory%
- Sortable by clicking column headers
- Top 20 processes by selected sort
- Highlight high-usage processes

**Reactive Properties:**
```python
class ProcessTable(DataTable):
    processes = reactive([])
    sort_by = reactive("cpu")  # cpu, memory, pid, name
```

#### `resource_monitor/widgets/help_screen.py`
**Purpose:** Modal overlay with keyboard shortcuts
**UI Elements:**
- List of all keybindings
- Description of each action
- Dismissible with ESC or h

**Structure:**
```python
class HelpScreen(ModalScreen):
    def compose() -> ComposeResult:
        # Render keybinding table
```

### 3. Service Layer

#### `resource_monitor/services/metrics_collector.py`
**Purpose:** Orchestrate all data collection
**Responsibilities:**
- Initialize all monitor services
- Coordinate data collection on timer
- Update reactive properties on app/widgets
- Handle errors from individual monitors

**Key Class:**
```python
class MetricsCollector:
    def __init__(self, config: Config):
        self.cpu_monitor = CPUMonitor()
        self.memory_monitor = MemoryMonitor()
        self.network_monitor = NetworkMonitor()
        self.disk_monitor = DiskMonitor()
        self.gpu_monitor = GPUMonitor()
        self.process_monitor = ProcessMonitor()
        self.temp_monitor = TemperatureMonitor()
        self.historical = HistoricalDataManager(maxlen=60)

    async def collect_all(self) -> Dict[str, Any]:
        """Collect all metrics asynchronously."""
        # Gather all metrics concurrently
        # Update historical data
        # Return consolidated metrics dict
```

#### `resource_monitor/services/cpu_monitor.py`
**Purpose:** Collect CPU metrics
**Responsibilities:**
- Get overall CPU percentage
- Get per-core CPU percentages
- Handle psutil calls safely

**Key Functions:**
```python
async def get_cpu_metrics() -> CPUMetrics:
    """Get current CPU metrics."""
    overall = psutil.cpu_percent(interval=0.1)
    per_core = psutil.cpu_percent(interval=0.1, percpu=True)
    return CPUMetrics(overall=overall, cores=per_core)
```

#### `resource_monitor/services/memory_monitor.py`
**Purpose:** Collect memory metrics
**Key Functions:**
```python
async def get_memory_metrics() -> MemoryMetrics:
    """Get current memory metrics."""
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return MemoryMetrics(
        percent=mem.percent,
        used=mem.used,
        total=mem.total,
        available=mem.available,
        swap_percent=swap.percent
    )
```

#### `resource_monitor/services/network_monitor.py`
**Purpose:** Collect network metrics and calculate speeds
**Responsibilities:**
- Track bytes sent/received
- Calculate upload/download speeds (delta between calls)
- Store previous reading for speed calculation

**Key Functions:**
```python
class NetworkMonitor:
    def __init__(self):
        self.prev_bytes_sent = 0
        self.prev_bytes_recv = 0
        self.prev_time = time.time()

    async def get_network_metrics() -> NetworkMetrics:
        """Calculate network speeds based on delta."""
        io = psutil.net_io_counters()
        now = time.time()
        delta_time = now - self.prev_time

        upload_speed = (io.bytes_sent - self.prev_bytes_sent) / delta_time
        download_speed = (io.bytes_recv - self.prev_bytes_recv) / delta_time

        self.prev_bytes_sent = io.bytes_sent
        self.prev_bytes_recv = io.bytes_recv
        self.prev_time = now

        return NetworkMetrics(upload_speed, download_speed, io.bytes_sent, io.bytes_recv)
```

#### `resource_monitor/services/disk_monitor.py`
**Purpose:** Collect disk usage for all partitions
**Key Functions:**
```python
async def get_disk_metrics() -> List[DiskMetrics]:
    """Get usage for all mounted disks."""
    disks = []
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            disks.append(DiskMetrics(
                device=partition.device,
                mountpoint=partition.mountpoint,
                percent=usage.percent,
                used=usage.used,
                total=usage.total
            ))
        except PermissionError:
            continue
    return disks
```

#### `resource_monitor/services/gpu_monitor.py`
**Purpose:** Collect GPU metrics (with graceful degradation)
**Key Functions:**
```python
class GPUMonitor:
    def __init__(self):
        self.available = False
        try:
            import pynvml
            pynvml.nvmlInit()
            self.available = True
            self.handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        except (ImportError, Exception):
            pass

    async def get_gpu_metrics() -> Optional[GPUMetrics]:
        """Get GPU metrics if available."""
        if not self.available:
            return None

        try:
            import pynvml
            util = pynvml.nvmlDeviceGetUtilizationRates(self.handle)
            temp = pynvml.nvmlDeviceGetTemperature(self.handle, 0)
            mem = pynvml.nvmlDeviceGetMemoryInfo(self.handle)
            name = pynvml.nvmlDeviceGetName(self.handle)

            return GPUMetrics(
                name=name,
                percent=util.gpu,
                temperature=temp,
                mem_used=mem.used,
                mem_total=mem.total
            )
        except Exception:
            return None
```

#### `resource_monitor/services/process_monitor.py`
**Purpose:** Enumerate and rank processes
**Key Functions:**
```python
async def get_top_processes(sort_by: str = "cpu", limit: int = 20) -> List[ProcessInfo]:
    """Get top N processes sorted by criteria."""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            info = proc.info
            processes.append(ProcessInfo(
                pid=info['pid'],
                name=info['name'],
                cpu_percent=info['cpu_percent'] or 0.0,
                memory_percent=info['memory_percent'] or 0.0
            ))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Sort by specified criteria
    processes.sort(key=lambda p: getattr(p, sort_by), reverse=True)
    return processes[:limit]
```

#### `resource_monitor/services/temperature_monitor.py`
**Purpose:** Read system temperature sensors
**Key Functions:**
```python
async def get_temperature_metrics() -> List[TempSensor]:
    """Get all available temperature sensors."""
    temps = []
    if not hasattr(psutil, "sensors_temperatures"):
        return []  # Not supported on this platform

    try:
        sensors = psutil.sensors_temperatures()
        for name, entries in sensors.items():
            for entry in entries:
                temps.append(TempSensor(
                    label=entry.label or name,
                    current=entry.current,
                    high=entry.high,
                    critical=entry.critical
                ))
    except Exception:
        pass

    return temps
```

#### `resource_monitor/services/historical_data.py`
**Purpose:** Manage rolling historical data buffers
**Key Class:**
```python
from collections import deque

class HistoricalDataManager:
    def __init__(self, maxlen: int = 60):
        self.cpu_history = deque(maxlen=maxlen)
        self.memory_history = deque(maxlen=maxlen)
        self.network_upload_history = deque(maxlen=maxlen)
        self.network_download_history = deque(maxlen=maxlen)

    def add_cpu(self, value: float) -> None:
        self.cpu_history.append(value)

    def add_memory(self, value: float) -> None:
        self.memory_history.append(value)

    def add_network(self, upload: float, download: float) -> None:
        self.network_upload_history.append(upload)
        self.network_download_history.append(download)

    def get_cpu_history(self) -> List[float]:
        return list(self.cpu_history)

    # ... similar getters for other metrics
```

### 4. Data Models

#### `resource_monitor/models/metrics.py`
**Purpose:** Define data structures for metrics
**Key Classes:**
```python
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class CPUMetrics:
    overall: float
    cores: List[float]

@dataclass
class MemoryMetrics:
    percent: float
    used: int
    total: int
    available: int
    swap_percent: float

@dataclass
class NetworkMetrics:
    upload_speed: float  # bytes/sec
    download_speed: float
    total_sent: int
    total_received: int

@dataclass
class DiskMetrics:
    device: str
    mountpoint: str
    percent: float
    used: int
    total: int

@dataclass
class GPUMetrics:
    name: str
    percent: float
    temperature: float
    mem_used: int
    mem_total: int

@dataclass
class TempSensor:
    label: str
    current: float
    high: Optional[float]
    critical: Optional[float]
```

#### `resource_monitor/models/process_info.py`
**Purpose:** Process information model
```python
from dataclasses import dataclass

@dataclass
class ProcessInfo:
    pid: int
    name: str
    cpu_percent: float
    memory_percent: float
```

### 5. Configuration

#### `resource_monitor/config/config_loader.py`
**Purpose:** Load and validate configuration from TOML
**Key Class:**
```python
from dataclasses import dataclass
import tomllib  # Python 3.11+
from pathlib import Path

@dataclass
class Config:
    refresh_rate: float = 1.0
    history_length: int = 60
    color_threshold_warning: float = 60.0
    color_threshold_critical: float = 85.0
    show_gpu: bool = True
    show_temperature: bool = True
    process_limit: int = 20

def load_config(config_path: str = "config.toml") -> Config:
    """Load configuration from TOML file."""
    path = Path(config_path)
    if not path.exists():
        return Config()  # Use defaults

    with open(path, "rb") as f:
        data = tomllib.load(f)

    return Config(**data.get("monitor", {}))
```

#### `config.toml` (default configuration file)
```toml
[monitor]
refresh_rate = 1.0
history_length = 60
color_threshold_warning = 60.0
color_threshold_critical = 85.0
show_gpu = true
show_temperature = true
process_limit = 20
```

### 6. Utilities

#### `resource_monitor/utils/formatters.py`
**Purpose:** Format data for display
**Key Functions:**
```python
def format_bytes(bytes: int) -> str:
    """Convert bytes to human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.1f} PB"

def format_speed(bytes_per_sec: float) -> str:
    """Format network speed."""
    return f"{format_bytes(bytes_per_sec)}/s"

def format_percent(value: float) -> str:
    """Format percentage."""
    return f"{value:.1f}%"
```

#### `resource_monitor/utils/colors.py`
**Purpose:** Calculate color codes based on thresholds
**Key Functions:**
```python
def get_usage_color(percent: float, warning: float = 60.0, critical: float = 85.0) -> str:
    """Return color name based on usage percentage."""
    if percent >= critical:
        return "red"
    elif percent >= warning:
        return "yellow"
    else:
        return "green"

def get_temp_color(temp: float, high: float = 70.0, critical: float = 85.0) -> str:
    """Return color for temperature."""
    if temp >= critical:
        return "red"
    elif temp >= high:
        return "yellow"
    else:
        return "cyan"
```

## Implementation Steps (Ordered)

### Step 1: Project Setup (20 min)
1. Create directory structure
2. Create `pyproject.toml` with dependencies:
   - textual >= 0.47.0
   - psutil >= 5.9.0
   - nvidia-ml-py (optional)
3. Create `setup.py` for editable install
4. Create `.gitignore`
5. Create `config.toml` with defaults
6. Initialize git repository

### Step 2: Data Models (15 min)
1. Implement `models/metrics.py` with all dataclasses
2. Implement `models/process_info.py`
3. Add type hints throughout

### Step 3: Utility Functions (15 min)
1. Implement `utils/formatters.py`
2. Implement `utils/colors.py`
3. Write unit tests for utilities

### Step 4: Configuration System (15 min)
1. Implement `config/config_loader.py`
2. Handle missing config files gracefully
3. Test with valid/invalid TOML

### Step 5: Data Collection Services (60 min)
1. Implement `services/cpu_monitor.py`
2. Implement `services/memory_monitor.py`
3. Implement `services/network_monitor.py` (with speed calculation)
4. Implement `services/disk_monitor.py`
5. Implement `services/gpu_monitor.py` (with graceful degradation)
6. Implement `services/process_monitor.py`
7. Implement `services/temperature_monitor.py` (platform-aware)
8. Implement `services/historical_data.py`
9. Write unit tests for each service (mocked psutil)

### Step 6: Metrics Collector Orchestrator (20 min)
1. Implement `services/metrics_collector.py`
2. Integrate all monitor services
3. Handle errors from individual services
4. Test with mocked services

### Step 7: Widget Implementation (90 min)
1. Implement `widgets/cpu_widget.py` with Sparkline
2. Implement `widgets/memory_widget.py` with Sparkline
3. Implement `widgets/network_widget.py` with dual graphs
4. Implement `widgets/disk_widget.py` with partition list
5. Implement `widgets/gpu_widget.py` with availability check
6. Implement `widgets/temperature_widget.py` with sensor list
7. Implement `widgets/process_table.py` with DataTable
8. Implement `widgets/help_screen.py` as ModalScreen
9. Add CSS styling for each widget

### Step 8: Main Application (45 min)
1. Implement `app.py` with ResourceMonitorApp class
2. Compose all widgets in responsive layout
3. Implement keyboard bindings
4. Set up timer for metrics collection
5. Wire reactive properties from collector to widgets
6. Implement pause/resume functionality
7. Add CSS for overall layout

### Step 9: Entry Point (10 min)
1. Implement `__main__.py` with argument parsing
2. Add `__init__.py` files to all packages
3. Test `python -m resource_monitor`

### Step 10: Testing Suite (45 min)
1. Create `tests/conftest.py` with fixtures
2. Write unit tests for all services (mocking psutil)
3. Write unit tests for utilities
4. Write integration test for metrics collector
5. Write integration test for app startup
6. Ensure all tests pass

### Step 11: Integration and Polish (30 min)
1. Test full application flow
2. Verify all widgets update correctly
3. Test keyboard shortcuts
4. Test error handling (permission errors, missing GPU)
5. Test on macOS (primary platform)
6. Fix any bugs discovered

## Testing Requirements and Procedures

### Test Framework Setup
```bash
pip install pytest pytest-asyncio pytest-mock
```

### Unit Test Structure

#### Example: `tests/unit/test_cpu_monitor.py`
```python
import pytest
from unittest.mock import patch, MagicMock
from resource_monitor.services.cpu_monitor import get_cpu_metrics

@pytest.mark.asyncio
async def test_get_cpu_metrics():
    """Test CPU metrics collection."""
    with patch('psutil.cpu_percent') as mock_cpu:
        mock_cpu.side_effect = [45.2, [30.0, 50.0, 60.0, 40.0]]

        metrics = await get_cpu_metrics()

        assert metrics.overall == 45.2
        assert len(metrics.cores) == 4
        assert metrics.cores[0] == 30.0
```

#### Example: `tests/unit/test_historical_data.py`
```python
from resource_monitor.services.historical_data import HistoricalDataManager

def test_historical_buffer_fifo():
    """Test that historical buffer evicts old data."""
    manager = HistoricalDataManager(maxlen=3)

    manager.add_cpu(10.0)
    manager.add_cpu(20.0)
    manager.add_cpu(30.0)
    manager.add_cpu(40.0)  # Should evict 10.0

    history = manager.get_cpu_history()
    assert history == [20.0, 30.0, 40.0]
    assert len(history) == 3
```

#### Example: `tests/unit/test_gpu_monitor.py`
```python
import pytest
from unittest.mock import patch
from resource_monitor.services.gpu_monitor import GPUMonitor

def test_gpu_graceful_degradation():
    """Test GPU monitor when library not available."""
    with patch('builtins.__import__', side_effect=ImportError):
        monitor = GPUMonitor()
        assert monitor.available is False

@pytest.mark.asyncio
async def test_gpu_metrics_when_unavailable():
    """Test GPU metrics return None when unavailable."""
    monitor = GPUMonitor()
    monitor.available = False

    metrics = await monitor.get_gpu_metrics()
    assert metrics is None
```

### Integration Test Structure

#### Example: `tests/integration/test_metrics_collector.py`
```python
import pytest
from resource_monitor.services.metrics_collector import MetricsCollector
from resource_monitor.config.config_loader import Config

@pytest.mark.asyncio
async def test_metrics_collector_full_cycle():
    """Test full metrics collection cycle."""
    config = Config()
    collector = MetricsCollector(config)

    metrics = await collector.collect_all()

    # Verify all expected keys present
    assert 'cpu' in metrics
    assert 'memory' in metrics
    assert 'network' in metrics
    assert 'disks' in metrics
    assert 'processes' in metrics

    # Verify data types
    assert isinstance(metrics['cpu']['overall'], float)
    assert isinstance(metrics['memory']['percent'], float)
```

#### Example: `tests/integration/test_app_startup.py`
```python
import pytest
from textual.pilot import Pilot
from resource_monitor.app import ResourceMonitorApp

@pytest.mark.asyncio
async def test_app_starts_without_errors():
    """Test that app initializes and renders."""
    app = ResourceMonitorApp()
    async with app.run_test() as pilot:
        # App should start without exceptions
        assert app.is_running

        # Verify widgets are present
        assert pilot.app.query_one("CPUWidget")
        assert pilot.app.query_one("MemoryWidget")
        assert pilot.app.query_one("ProcessTable")
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=resource_monitor --cov-report=html

# Run specific test file
pytest tests/unit/test_cpu_monitor.py

# Run with verbose output
pytest -v

# Run only unit tests
pytest tests/unit/

# Run only integration tests
pytest tests/integration/
```

### Test Success Criteria
✅ All unit tests pass (>95% coverage of services layer)
✅ All integration tests pass
✅ Application starts without errors
✅ Application runs for 60 seconds without crashes
✅ Historical data buffers populate correctly
✅ Process table renders and sorts
✅ Help screen displays on 'h' key
✅ Quit command 'q' exits cleanly
✅ No unhandled exceptions in normal operation

## Applied Patterns and Preventive Measures

**Pattern Library Status:** No existing patterns (first build)

**Preventive Measures Implemented:**
1. **GPU Graceful Degradation:** Try/except import, None return pattern
2. **Platform Detection:** Check for sensor availability before use
3. **Process Access Errors:** Wrap in try/except, continue on failure
4. **Async Non-Blocking:** All data collection uses async/await
5. **Configuration Defaults:** Fallback to defaults if config missing
6. **Historical Buffer:** Use deque with maxlen for automatic eviction

## Dependencies (pyproject.toml)

```toml
[project]
name = "resource-monitor-tui"
version = "1.0.0"
description = "Comprehensive system resource monitoring TUI application"
authors = [{name = "Context Foundry", email = "noreply@anthropic.com"}]
requires-python = ">=3.11"
dependencies = [
    "textual>=0.47.0",
    "psutil>=5.9.0",
]

[project.optional-dependencies]
gpu = ["nvidia-ml-py>=12.0.0"]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "pytest-mock>=3.11.0",
    "pytest-cov>=4.1.0",
]

[project.scripts]
resource-monitor = "resource_monitor.__main__:main"

[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"
```

## CSS Styling Approach

Each widget will have custom CSS for professional appearance:
- Color scheme: Dark background with bright accents
- Borders: Rounded, subtle
- Spacing: Comfortable padding/margins
- Typography: Monospace for numbers, sans for labels
- Responsive: Adjust layout based on terminal size

## Success Criteria

✅ Application architecture is clear and modular
✅ All widgets have defined responsibilities
✅ Data flow is unidirectional (services → app → widgets)
✅ Testing strategy covers all layers
✅ Error handling is comprehensive
✅ Configuration is flexible
✅ GPU monitoring degrades gracefully
✅ Platform-specific features handled correctly
✅ Code is well-documented with type hints

## Next Phase: Builder

The Builder phase will implement all modules following this specification exactly. Each file will be created in the order specified in the implementation steps. All code will include proper error handling, type hints, and documentation.
