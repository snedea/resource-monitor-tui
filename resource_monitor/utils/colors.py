"""Color calculation utilities for threshold-based coloring."""


def get_usage_color(percent: float, warning: float = 60.0, critical: float = 85.0) -> str:
    """
    Return color name based on usage percentage thresholds.

    Args:
        percent: Usage percentage (0-100)
        warning: Warning threshold percentage (default: 60.0)
        critical: Critical threshold percentage (default: 85.0)

    Returns:
        Color name: "green", "yellow", or "red"
    """
    if percent >= critical:
        return "red"
    elif percent >= warning:
        return "yellow"
    else:
        return "green"


def get_temp_color(temp: float, high: float = 70.0, critical: float = 85.0) -> str:
    """
    Return color for temperature based on thresholds.

    Args:
        temp: Temperature in Celsius
        high: High threshold (default: 70.0)
        critical: Critical threshold (default: 85.0)

    Returns:
        Color name: "cyan", "yellow", or "red"
    """
    if temp >= critical:
        return "red"
    elif temp >= high:
        return "yellow"
    else:
        return "cyan"
