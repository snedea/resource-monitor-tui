"""Data models for system metrics."""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class CPUMetrics:
    """CPU usage metrics."""

    overall: float  # Overall CPU usage percentage
    cores: List[float]  # Per-core CPU usage percentages


@dataclass
class MemoryMetrics:
    """Memory usage metrics."""

    percent: float  # Memory usage percentage
    used: int  # Used memory in bytes
    total: int  # Total memory in bytes
    available: int  # Available memory in bytes
    swap_percent: float  # Swap usage percentage


@dataclass
class NetworkMetrics:
    """Network activity metrics."""

    upload_speed: float  # Upload speed in bytes/sec
    download_speed: float  # Download speed in bytes/sec
    total_sent: int  # Total bytes sent
    total_received: int  # Total bytes received


@dataclass
class DiskMetrics:
    """Disk usage metrics."""

    device: str  # Device identifier
    mountpoint: str  # Mount point path
    percent: float  # Usage percentage
    used: int  # Used space in bytes
    total: int  # Total space in bytes


@dataclass
class GPUMetrics:
    """GPU usage metrics (NVIDIA GPUs)."""

    name: str  # GPU name/model
    percent: float  # GPU utilization percentage
    temperature: float  # GPU temperature in Celsius
    mem_used: int  # GPU memory used in bytes
    mem_total: int  # GPU total memory in bytes


@dataclass
class TempSensor:
    """Temperature sensor reading."""

    label: str  # Sensor label/name
    current: float  # Current temperature in Celsius
    high: Optional[float]  # High threshold temperature
    critical: Optional[float]  # Critical threshold temperature
