"""Temperature sensor monitoring service."""

import psutil
from typing import List
from resource_monitor.models import TempSensor


async def get_temperature_metrics() -> List[TempSensor]:
    """
    Get all available temperature sensors.

    Returns:
        List of TempSensor readings (empty if not supported on platform)
    """
    temps = []

    # Check if temperature sensors are supported on this platform
    if not hasattr(psutil, "sensors_temperatures"):
        return []

    try:
        sensors = psutil.sensors_temperatures()

        if not sensors:
            return []

        for name, entries in sensors.items():
            for entry in entries:
                temps.append(
                    TempSensor(
                        label=entry.label or name,
                        current=entry.current,
                        high=entry.high if entry.high else None,
                        critical=entry.critical if entry.critical else None,
                    )
                )
    except Exception:
        # Return empty list if any error occurs
        pass

    return temps
