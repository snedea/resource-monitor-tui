# Usage Guide

Complete guide to using Resource Monitor TUI.

## Starting the Application

### Basic Usage

```bash
# Start with default settings
resource-monitor

# Or use Python module syntax
python -m resource_monitor
```

### With Custom Configuration

```bash
# Specify custom config file
resource-monitor --config /path/to/config.toml
```

### Check Version

```bash
resource-monitor --version
```

## Understanding the Interface

### Layout Overview

The application window is divided into several sections:

```
┌─ Header (Title + Clock) ──────────────────────────────┐
│                                                        │
├─ Top Row ─────────────────────────────────────────────┤
│  CPU Widget               │  Memory Widget            │
│  - Overall usage          │  - RAM usage              │
│  - Per-core usage         │  - Swap usage             │
│  - Historical graph       │  - Total/Used/Available   │
├───────────────────────────┴───────────────────────────┤
│  Network Widget           │  Disk Widget  │ GPU       │
│  - Upload speed           │  - All drives │ - Usage   │
│  - Download speed         │  - Usage %    │ - Temp    │
├───────────────────────────┴───────────────┴───────────┤
│  Process Table                                        │
│  - Top 20 processes by CPU/Memory                     │
│  - PID, Name, CPU%, Memory%                          │
│  - Sortable columns                                   │
├───────────────────────────────────────────────────────┤
│  Footer (Keyboard shortcuts)                          │
└───────────────────────────────────────────────────────┘
```

### CPU Widget

- **Overall Usage**: Large percentage showing total CPU usage
- **Per-Core Usage**: Individual bars for each CPU core
- **Historical Graph**: Sparkline showing CPU trend over last 60 seconds

**Colors:**
- 🟢 Green: <60% usage (normal)
- 🟡 Yellow: 60-85% usage (warning)
- 🔴 Red: >85% usage (critical)

### Memory Widget

- **Memory Usage**: Current RAM usage percentage
- **Used/Total**: Human-readable format (GB)
- **Swap**: Swap memory usage if available

### Network Widget

- **Upload Speed**: Current upload bandwidth
- **Download Speed**: Current download bandwidth
- **Historical Graph**: Network activity over time

### Disk Widget

- **All Partitions**: Lists all mounted drives
- **Usage Percentage**: Color-coded usage for each drive
- **Capacity**: Used and total space

### GPU Widget (Optional)

If NVIDIA GPU detected:
- **GPU Model**: Name of the GPU
- **Usage**: GPU utilization percentage
- **Temperature**: Current GPU temperature in Celsius

If no GPU:
- Shows "GPU: Not Available"

### Process Table

- **Top Processes**: Top 20 processes by selected sort
- **Columns**: PID, Name, CPU%, Memory%
- **Sorting**: Click column headers to change sort order

## Keyboard Controls

### Navigation

| Key | Action | Description |
|-----|--------|-------------|
| `1` | Focus CPU | Jump to CPU widget |
| `2` | Focus Memory | Jump to Memory widget |
| `3` | Focus Network | Jump to Network widget |
| `4` | Focus Disk | Jump to Disk widget |
| `5` | Focus GPU | Jump to GPU widget |
| `6` | Focus Process | Jump to Process table |
| `Tab` | Next Widget | Move to next widget |
| `Shift+Tab` | Previous Widget | Move to previous widget |

### Actions

| Key | Action | Description |
|-----|--------|-------------|
| `q` | Quit | Exit the application |
| `p` | Pause/Resume | Pause/resume metric updates |
| `r` | Refresh | Force immediate refresh |
| `h` or `?` | Help | Show/hide help screen |
| `ESC` | Close Modal | Close help screen |

## Configuration

### Configuration File Location

Create `config.toml` in:
1. Current directory (highest priority)
2. Application will use defaults if not found

### Configuration Options

```toml
[monitor]
# Refresh rate in seconds (how often to update metrics)
refresh_rate = 1.0

# Number of historical data points to keep (60 = 1 minute at 1s refresh)
history_length = 60

# Color threshold for warning state (percentage)
color_threshold_warning = 60.0

# Color threshold for critical state (percentage)
color_threshold_critical = 85.0

# Show GPU widget (true/false)
show_gpu = true

# Show temperature sensors (true/false)
show_temperature = true

# Maximum number of processes to show
process_limit = 20
```

### Example Configurations

**Low-refresh setup (conserve CPU):**
```toml
[monitor]
refresh_rate = 5.0
history_length = 120
```

**High-performance monitoring:**
```toml
[monitor]
refresh_rate = 0.5
history_length = 120
process_limit = 50
```

**Minimal setup (no GPU/temperature):**
```toml
[monitor]
show_gpu = false
show_temperature = false
process_limit = 10
```

## Understanding Metrics

### CPU Usage
- **Overall**: Average across all cores
- **Per-Core**: Individual core utilization
- 100% = fully utilized
- Spikes are normal during intensive tasks

### Memory Usage
- **Used**: Memory currently in use
- **Available**: Memory available for new programs
- **Swap**: Disk-based memory (slower than RAM)
- High swap usage may indicate insufficient RAM

### Network Activity
- **Upload**: Data sent from your computer
- **Download**: Data received by your computer
- Speeds shown in bytes/second (B/s, KB/s, MB/s, GB/s)

### Disk Usage
- **Used**: Space consumed by files
- **Total**: Total disk capacity
- Percentage shows how full the drive is

### Process Information
- **PID**: Process ID (unique identifier)
- **Name**: Process/program name
- **CPU%**: Percentage of CPU used by process
- **Memory%**: Percentage of RAM used by process

## Common Workflows

### Monitoring System Performance

1. Start the application
2. Watch CPU widget for sustained high usage
3. Check Process table to identify heavy processes
4. Monitor Memory to ensure RAM isn't exhausted

### Diagnosing Network Issues

1. Focus on Network widget
2. Observe upload/download speeds
3. Compare with expected bandwidth
4. Check if specific processes are using network (external tools)

### Checking Disk Space

1. Look at Disk widget
2. Identify drives nearing capacity
3. Red-colored drives need attention
4. Use external tools to clean up space

### Identifying Resource-Heavy Programs

1. Sort Process table by CPU% (default)
2. Top processes are using most CPU
3. Sort by Memory% to find memory-heavy programs
4. Note PID for further investigation

## Tips and Best Practices

### Performance

- **Reduce Refresh Rate**: If the monitor itself uses too much CPU, increase `refresh_rate` to 2.0 or higher
- **Limit Processes**: Set `process_limit` to 10 if you don't need many processes
- **Disable Unused Widgets**: Set `show_gpu = false` if you don't have GPU

### Terminal Setup

- **Use Modern Terminal**: iTerm2 (macOS), Windows Terminal (Windows), or modern Linux terminal
- **Enable 256 Colors**: Most terminals support this by default
- **Larger Terminal**: Resize terminal for better widget layout
- **Font**: Use monospace font for proper alignment

### Running as Background Monitor

```bash
# Run in tmux session
tmux new -s monitor
resource-monitor
# Detach with Ctrl+B, D

# Reattach later
tmux attach -t monitor
```

### Remote Monitoring

```bash
# Monitor remote server via SSH
ssh user@server
resource-monitor
```

## Troubleshooting

### "Access Denied" for Some Processes

**Cause**: Insufficient permissions to access process information

**Solution**: Run with elevated privileges:
```bash
sudo resource-monitor
```

### Temperature Sensors Not Showing

**Cause**: Platform doesn't support temperature sensors (e.g., macOS)

**Solution**: This is expected. Disable in config:
```toml
[monitor]
show_temperature = false
```

### High CPU Usage from Monitor

**Cause**: Refresh rate too high or system constraints

**Solution**: Reduce refresh frequency:
```toml
[monitor]
refresh_rate = 2.0
```

### GPU Not Detected

**Cause**: No NVIDIA GPU or nvidia-ml-py not installed

**Solution**: Either install nvidia-ml-py or disable GPU widget:
```bash
pip install nvidia-ml-py
```
or
```toml
[monitor]
show_gpu = false
```

### Terminal Too Small

**Cause**: Terminal window too small for layout

**Solution**: Resize terminal to at least 80x24 characters

## Advanced Usage

### Integration with Other Tools

Export metrics using external tools:
```bash
# Run in background, capture with another process
resource-monitor &
```

### Automation

Monitor for specific thresholds (external script needed):
```bash
# Custom script to alert on high CPU
while true; do
  # Parse output and send alerts
  sleep 60
done
```

## Getting Help

- Press `h` or `?` in the application for quick reference
- Check [GitHub Issues](https://github.com/snedea/resource-monitor-tui/issues)
- Read [ARCHITECTURE.md](ARCHITECTURE.md) for technical details
- Review [TESTING.md](TESTING.md) for development info
