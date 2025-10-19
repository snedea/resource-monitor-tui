"""Test data formatters."""

from resource_monitor.utils import format_bytes, format_speed, format_percent


def test_format_bytes():
    """Test byte formatting."""
    assert format_bytes(500) == "500.0 B"
    assert format_bytes(1024) == "1.0 KB"
    assert format_bytes(1048576) == "1.0 MB"
    assert format_bytes(1073741824) == "1.0 GB"
    assert format_bytes(1536) == "1.5 KB"


def test_format_speed():
    """Test speed formatting."""
    assert format_speed(1024) == "1.0 KB/s"
    assert format_speed(1048576) == "1.0 MB/s"
    assert format_speed(500) == "500.0 B/s"


def test_format_percent():
    """Test percentage formatting."""
    assert format_percent(75.5) == "75.5%"
    assert format_percent(100.0) == "100.0%"
    assert format_percent(0.0) == "0.0%"
