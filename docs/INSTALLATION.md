# Installation Guide

Complete installation instructions for Resource Monitor TUI.

## System Requirements

### Operating Systems
- **Linux** - Fully supported (all features)
- **macOS** - Fully supported (temperature sensors may not be available)
- **Windows** - Supported (some features may vary)

### Python Version
- Python 3.11 or higher required
- Python 3.9+ may work but is not officially supported

### Hardware
- Any modern CPU (multi-core recommended for accurate per-core monitoring)
- 50MB free RAM minimum
- Terminal emulator with color support

## Installation Methods

### Method 1: Install from Source (Recommended)

This is the recommended installation method as it gives you the latest version.

```bash
# 1. Clone the repository
git clone https://github.com/snedea/resource-monitor-tui.git
cd resource-monitor-tui

# 2. Install in development mode
pip install -e .

# 3. Verify installation
resource-monitor --version
```

### Method 2: Install with GPU Support

If you have an NVIDIA GPU and want GPU monitoring:

```bash
# Install with optional GPU dependencies
pip install -e ".[gpu]"
```

### Method 3: Install for Development

If you want to contribute or run tests:

```bash
# Install with development dependencies
pip install -e ".[dev]"

# Verify tests pass
pytest
```

## Dependency Installation

### Core Dependencies

The following will be installed automatically:

- **textual** (>=0.47.0) - TUI framework
- **psutil** (>=5.9.0) - System metrics collection

### Optional Dependencies

#### GPU Monitoring (NVIDIA only)
```bash
pip install nvidia-ml-py
```

#### Development Tools
```bash
pip install pytest pytest-asyncio pytest-mock pytest-cov
```

## Platform-Specific Notes

### Linux

**Ubuntu/Debian:**
```bash
# Install Python 3.11 if not available
sudo apt update
sudo apt install python3.11 python3-pip

# Install system dependencies
sudo apt install python3-dev

# Then follow standard installation
```

**Fedora/RHEL:**
```bash
# Install Python 3.11
sudo dnf install python3.11 python3-pip

# Then follow standard installation
```

**Arch Linux:**
```bash
# Python 3.11+ usually available
sudo pacman -S python python-pip

# Then follow standard installation
```

### macOS

**Using Homebrew:**
```bash
# Install Python 3.11+
brew install python@3.11

# Set Python 3.11 as default (optional)
brew link python@3.11

# Then follow standard installation
```

**Note:** Temperature sensors may not be available on macOS. The application will work fine without them.

### Windows

**Using Python.org installer:**
1. Download Python 3.11+ from [python.org](https://www.python.org/downloads/)
2. Run installer, check "Add Python to PATH"
3. Open Command Prompt or PowerShell
4. Follow standard installation

**Using Windows Subsystem for Linux (WSL):**
Follow Linux instructions within WSL.

## Verification

After installation, verify everything works:

```bash
# Test that the command is available
resource-monitor --version

# Test that imports work
python -c "from resource_monitor.app import ResourceMonitorApp; print('✓ OK')"

# Run the application
resource-monitor
```

## Troubleshooting Installation

### Problem: "Command not found: resource-monitor"

**Solution:**
```bash
# Make sure pip install location is in PATH
python -m resource_monitor
```

Or add pip binaries to PATH:
```bash
# Add to ~/.bashrc or ~/.zshrc
export PATH="$HOME/.local/bin:$PATH"
```

### Problem: "ModuleNotFoundError: No module named 'textual'"

**Solution:**
Dependencies weren't installed. Run:
```bash
pip install textual psutil
```

### Problem: "Python version too old"

**Solution:**
Install Python 3.11+:
```bash
# macOS
brew install python@3.11

# Ubuntu
sudo apt install python3.11

# Or use pyenv
pyenv install 3.11.0
pyenv global 3.11.0
```

### Problem: "Permission denied" errors

**Solution:**
Use a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -e .
```

### Problem: GPU not detected

**Solution:**
1. Ensure you have an NVIDIA GPU
2. Install nvidia-ml-py: `pip install nvidia-ml-py`
3. Verify nvidia-smi works: `nvidia-smi`

If you don't have NVIDIA GPU, the app will work fine without GPU monitoring.

## Updating

To update to the latest version:

```bash
cd resource-monitor-tui
git pull origin main
pip install -e . --upgrade
```

## Uninstallation

To remove Resource Monitor TUI:

```bash
pip uninstall resource-monitor-tui
```

To remove the source directory:
```bash
rm -rf resource-monitor-tui
```

## Next Steps

After installation:
1. Read [USAGE.md](USAGE.md) for usage instructions
2. Customize [config.toml](../config.toml) to your preferences
3. Run the application: `resource-monitor`
