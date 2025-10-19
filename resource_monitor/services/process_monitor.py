"""Process monitoring service."""

import psutil
from typing import List
from resource_monitor.models import ProcessInfo


async def get_top_processes(sort_by: str = "cpu", limit: int = 20) -> List[ProcessInfo]:
    """
    Get top N processes sorted by specified criteria.

    Args:
        sort_by: Sort criteria ("cpu", "memory", "pid", "name")
        limit: Maximum number of processes to return

    Returns:
        List of ProcessInfo for top processes
    """
    processes = []

    # Iterate through all processes
    for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = proc.info

            processes.append(
                ProcessInfo(
                    pid=info["pid"],
                    name=info["name"] or "Unknown",
                    cpu_percent=info["cpu_percent"] or 0.0,
                    memory_percent=info["memory_percent"] or 0.0,
                )
            )
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            # Skip processes that no longer exist or we can't access
            continue
        except Exception:
            # Skip any other problematic processes
            continue

    # Sort by specified criteria
    if sort_by == "cpu":
        processes.sort(key=lambda p: p.cpu_percent, reverse=True)
    elif sort_by == "memory":
        processes.sort(key=lambda p: p.memory_percent, reverse=True)
    elif sort_by == "pid":
        processes.sort(key=lambda p: p.pid)
    elif sort_by == "name":
        processes.sort(key=lambda p: p.name.lower())

    return processes[:limit]
