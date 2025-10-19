"""Historical data management with rolling buffers."""

from collections import deque
from typing import List


class HistoricalDataManager:
    """Manage rolling historical data buffers for metrics."""

    def __init__(self, maxlen: int = 60):
        """
        Initialize historical data manager.

        Args:
            maxlen: Maximum number of data points to retain
        """
        self.cpu_history: deque = deque(maxlen=maxlen)
        self.memory_history: deque = deque(maxlen=maxlen)
        self.network_upload_history: deque = deque(maxlen=maxlen)
        self.network_download_history: deque = deque(maxlen=maxlen)

    def add_cpu(self, value: float) -> None:
        """Add CPU usage data point."""
        self.cpu_history.append(value)

    def add_memory(self, value: float) -> None:
        """Add memory usage data point."""
        self.memory_history.append(value)

    def add_network(self, upload: float, download: float) -> None:
        """Add network speed data points."""
        self.network_upload_history.append(upload)
        self.network_download_history.append(download)

    def get_cpu_history(self) -> List[float]:
        """Get CPU usage history."""
        return list(self.cpu_history)

    def get_memory_history(self) -> List[float]:
        """Get memory usage history."""
        return list(self.memory_history)

    def get_network_upload_history(self) -> List[float]:
        """Get network upload speed history."""
        return list(self.network_upload_history)

    def get_network_download_history(self) -> List[float]:
        """Get network download speed history."""
        return list(self.network_download_history)
