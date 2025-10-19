# Resource Monitor TUI

> 🖥️ **Comprehensive system resource monitoring in your terminal**

A beautiful, real-time Text User Interface (TUI) application for monitoring system resources including CPU, memory, disk, network, GPU, and processes. Built with Python and Textual framework.

![Python Version](https://img.shields.io/badge/python-3.11+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)

## ✨ Features

### Core Monitoring
- **CPU Usage** - Overall and per-core utilization with historical graphs
- **GPU Monitoring** - NVIDIA GPU usage and temperature (gracefully degrades if unavailable)
- **Memory Usage** - RAM and swap memory with historical trends
- **Disk Usage** - All mounted drives with usage percentages
- **Network Activity** - Real-time upload/download speeds and bandwidth
- **System Temperatures** - Temperature sensor readings (platform-dependent)
- **Process Monitor** - Top processes sortable by CPU, memory, PID, or name

### User Interface
- 🎨 **Beautiful TUI** - Professional terminal interface with rich colors
- 📊 **Real-time Updates** - Live data refresh every 1-2 seconds (configurable)
- 📈 **Historical Graphs** - Track metrics over time (last 60 data points)
- 🎯 **Color-coded Indicators** - Green/yellow/red thresholds for quick status
- ⌨️ **Keyboard Shortcuts** - Intuitive controls for navigation and actions
- 📱 **Responsive Layout** - Automatically adapts to terminal size
- ❓ **Help Screen** - Built-in help with all keyboard bindings

### Technical Highlights
- ⚡ **Async/Await** - Non-blocking updates for smooth performance
- 🛡️ **Graceful Degradation** - Handles missing sensors and permissions elegantly
- 🔧 **Configurable** - Customize refresh rates, colors, and display options
- 🧪 **Well-tested** - Comprehensive test suite with 100% pass rate
- 🔌 **Cross-platform** - Works on Linux, macOS, and Windows

## 📸 Screenshot

```
┌─ Resource Monitor TUI ───────────────────────────────────────┐
│  CPU Usage: 45.2%         │  Memory: 65.5%                   │
│  History: ▁▂▃▄▅▆▇█▇▆     │  Used: 8.0 GB / 16.0 GB         │
├───────────────────────────┼──────────────────────────────────┤
│  ↑ Upload: 125.3 KB/s     │  Disks                          │
│  ↓ Download: 1.5 MB/s     │  /: 50.0% (250GB / 500GB)       │
├───────────────────────────┴──────────────────────────────────┤
│  Top Processes                                               │
│  PID      NAME                CPU%   MEM%                    │
│  1234     python              25.0%  10.5%                   │
│  5678     chrome              15.0%  20.0%                   │
└──────────────────────────────────────────────────────────────┘
```

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Install from Source

```bash
# Clone the repository
git clone https://github.com/snedea/resource-monitor-tui.git
cd resource-monitor-tui

# Install dependencies
pip install -e .

# Optional: Install GPU monitoring support (NVIDIA GPUs only)
pip install -e ".[gpu]"
```

### Quick Start

```bash
# Run the application
python -m resource_monitor

# Or use the installed command
resource-monitor
```

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `q` | Quit application |
| `p` | Pause/Resume updates |
| `r` | Force refresh |
| `h` or `?` | Toggle help screen |
| `1` | Focus CPU widget |
| `2` | Focus Memory widget |
| `3` | Focus Network widget |
| `4` | Focus Disk widget |
| `5` | Focus GPU widget |
| `6` | Focus Process table |
| `ESC` | Close help screen |

## ⚙️ Configuration

Create a `config.toml` file to customize behavior:

```toml
[monitor]
# Refresh rate in seconds
refresh_rate = 1.0

# Number of historical data points to retain (60 = 1 minute at 1s refresh)
history_length = 60

# Color thresholds (percentage)
color_threshold_warning = 60.0
color_threshold_critical = 85.0

# Widget visibility
show_gpu = true
show_temperature = true

# Process table settings
process_limit = 20
```

## 🎨 Color Indicators

- 🟢 **Green** - Normal usage (<60%)
- 🟡 **Yellow** - Warning (60-85%)
- 🔴 **Red** - Critical (>85%)

## 📋 Requirements

### Core Dependencies
- **textual** >= 0.47.0 - TUI framework
- **psutil** >= 5.9.0 - System metrics collection

### Optional Dependencies
- **nvidia-ml-py** >= 12.0.0 - GPU monitoring (NVIDIA GPUs only)

### Development Dependencies
- pytest >= 7.4.0
- pytest-asyncio >= 0.21.0
- pytest-mock >= 3.11.0
- pytest-cov >= 4.1.0

## 🧪 Testing

Run the test suite:

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run all tests
pytest

# Run with coverage
pytest --cov=resource_monitor --cov-report=html

# Run specific test categories
pytest tests/unit/
pytest tests/integration/
```

**Test Results:** 26/26 tests passing (100%)

## 📚 Documentation

- [Installation Guide](docs/INSTALLATION.md) - Detailed installation instructions
- [Usage Guide](docs/USAGE.md) - Complete usage documentation
- [Architecture](docs/ARCHITECTURE.md) - Technical architecture details
- [Testing](docs/TESTING.md) - Testing strategy and guidelines

## 🏗️ Project Structure

```
resource-monitor-tui/
├── resource_monitor/        # Main package
│   ├── app.py              # Main Textual application
│   ├── models/             # Data models
│   ├── services/           # Data collection services
│   ├── widgets/            # UI widgets
│   ├── config/             # Configuration management
│   └── utils/              # Utility functions
├── tests/                  # Test suite
│   ├── unit/              # Unit tests
│   └── integration/       # Integration tests
├── docs/                   # Documentation
├── config.toml            # Default configuration
└── pyproject.toml         # Project metadata
```

## 🔧 Troubleshooting

### GPU Not Detected
- Ensure you have an NVIDIA GPU
- Install nvidia-ml-py: `pip install nvidia-ml-py`
- The application will work fine without GPU monitoring

### Temperature Sensors Not Showing
- Temperature sensors are platform-dependent
- macOS may not support sensor readings
- Linux requires appropriate kernel modules

### Permission Errors
- Some process information requires elevated privileges
- Run with sudo for full process access: `sudo resource-monitor`
- The application handles permission errors gracefully

### High CPU Usage
- Reduce refresh rate in `config.toml`
- Increase `refresh_rate` to 2.0 or higher

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Textual](https://textual.textualize.io/) by Textualize
- System metrics via [psutil](https://github.com/giampaolo/psutil)
- Inspired by htop, btop, and similar system monitors

## 🤖 About

**Built autonomously by [Claude Code Context Foundry](https://claude.com/claude-code)**

This entire application was designed, implemented, tested, and documented through an autonomous multi-agent workflow:
- **Scout Agent**: Requirements analysis and technology research
- **Architect Agent**: System design and implementation planning
- **Builder Agent**: Code implementation with comprehensive testing
- **Tester Agent**: Quality assurance and validation
- **Documentation Agent**: Complete documentation generation

---

**Made with ❤️ and 🤖 by Context Foundry**
