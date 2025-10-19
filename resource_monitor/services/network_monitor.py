"""Network monitoring service with speed calculation."""

import time
import psutil
from resource_monitor.models import NetworkMetrics


class NetworkMonitor:
    """Network monitor that tracks bandwidth and calculates speeds."""

    def __init__(self):
        """Initialize network monitor with baseline counters."""
        self.prev_bytes_sent = 0
        self.prev_bytes_recv = 0
        self.prev_time = time.time()
        self._initialized = False

    async def get_network_metrics(self) -> NetworkMetrics:
        """
        Get current network metrics with calculated speeds.

        Returns:
            NetworkMetrics with upload/download speeds and totals
        """
        # Get current network I/O counters
        io = psutil.net_io_counters()
        now = time.time()

        # On first call, initialize baseline and return zero speeds
        if not self._initialized:
            self.prev_bytes_sent = io.bytes_sent
            self.prev_bytes_recv = io.bytes_recv
            self.prev_time = now
            self._initialized = True
            return NetworkMetrics(
                upload_speed=0.0,
                download_speed=0.0,
                total_sent=io.bytes_sent,
                total_received=io.bytes_recv,
            )

        # Calculate time delta
        delta_time = now - self.prev_time
        if delta_time == 0:
            delta_time = 0.001  # Prevent division by zero

        # Calculate speeds (bytes per second)
        upload_speed = (io.bytes_sent - self.prev_bytes_sent) / delta_time
        download_speed = (io.bytes_recv - self.prev_bytes_recv) / delta_time

        # Update previous values
        self.prev_bytes_sent = io.bytes_sent
        self.prev_bytes_recv = io.bytes_recv
        self.prev_time = now

        return NetworkMetrics(
            upload_speed=max(0.0, upload_speed),  # Ensure non-negative
            download_speed=max(0.0, download_speed),
            total_sent=io.bytes_sent,
            total_received=io.bytes_recv,
        )
