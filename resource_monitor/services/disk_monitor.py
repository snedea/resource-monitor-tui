"""Disk monitoring service."""

import psutil
from typing import List
from resource_monitor.models import DiskMetrics


async def get_disk_metrics() -> List[DiskMetrics]:
    """
    Get disk usage for all mounted partitions.

    Returns:
        List of DiskMetrics for each accessible partition
    """
    disks = []

    for partition in psutil.disk_partitions():
        try:
            # Get usage stats for this partition
            usage = psutil.disk_usage(partition.mountpoint)

            disks.append(
                DiskMetrics(
                    device=partition.device,
                    mountpoint=partition.mountpoint,
                    percent=usage.percent,
                    used=usage.used,
                    total=usage.total,
                )
            )
        except PermissionError:
            # Skip partitions we don't have permission to access
            continue
        except Exception:
            # Skip any other problematic partitions
            continue

    return disks
