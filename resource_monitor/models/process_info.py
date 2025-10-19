"""Process information model."""

from dataclasses import dataclass


@dataclass
class ProcessInfo:
    """Information about a running process."""

    pid: int  # Process ID
    name: str  # Process name
    cpu_percent: float  # CPU usage percentage
    memory_percent: float  # Memory usage percentage
