"""Data formatting utilities."""


def format_bytes(bytes_value: int) -> str:
    """
    Convert bytes to human-readable format.

    Args:
        bytes_value: Number of bytes

    Returns:
        Human-readable string (e.g., "1.5 GB")
    """
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if bytes_value < 1024.0:
            return f"{bytes_value:.1f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.1f} PB"


def format_speed(bytes_per_sec: float) -> str:
    """
    Format network speed in human-readable format.

    Args:
        bytes_per_sec: Speed in bytes per second

    Returns:
        Human-readable speed string (e.g., "10.5 MB/s")
    """
    return f"{format_bytes(int(bytes_per_sec))}/s"


def format_percent(value: float) -> str:
    """
    Format percentage value.

    Args:
        value: Percentage value (0-100)

    Returns:
        Formatted percentage string (e.g., "75.3%")
    """
    return f"{value:.1f}%"
