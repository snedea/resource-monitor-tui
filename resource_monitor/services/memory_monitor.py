"""Memory monitoring service."""

import psutil
from resource_monitor.models import MemoryMetrics


async def get_memory_metrics() -> MemoryMetrics:
    """
    Get current memory metrics.

    Returns:
        MemoryMetrics with RAM and swap usage
    """
    # Get virtual memory stats
    mem = psutil.virtual_memory()

    # Get swap memory stats
    swap = psutil.swap_memory()

    return MemoryMetrics(
        percent=mem.percent,
        used=mem.used,
        total=mem.total,
        available=mem.available,
        swap_percent=swap.percent,
    )
