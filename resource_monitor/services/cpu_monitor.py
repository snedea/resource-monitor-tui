"""CPU monitoring service."""

import psutil
from resource_monitor.models import CPUMetrics


async def get_cpu_metrics() -> CPUMetrics:
    """
    Get current CPU metrics.

    Returns:
        CPUMetrics with overall and per-core usage
    """
    # Get overall CPU percentage
    overall = psutil.cpu_percent(interval=0.1)

    # Get per-core CPU percentages
    per_core = psutil.cpu_percent(interval=0.1, percpu=True)

    return CPUMetrics(overall=overall, cores=per_core)
