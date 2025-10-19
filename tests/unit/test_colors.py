"""Test color utilities."""

from resource_monitor.utils import get_usage_color, get_temp_color


def test_get_usage_color():
    """Test usage color calculation."""
    assert get_usage_color(30.0) == "green"  # Below warning
    assert get_usage_color(70.0) == "yellow"  # Above warning, below critical
    assert get_usage_color(90.0) == "red"  # Above critical


def test_get_usage_color_custom_thresholds():
    """Test usage color with custom thresholds."""
    assert get_usage_color(50.0, warning=40.0, critical=80.0) == "yellow"
    assert get_usage_color(85.0, warning=40.0, critical=80.0) == "red"


def test_get_temp_color():
    """Test temperature color calculation."""
    assert get_temp_color(50.0) == "cyan"  # Below high
    assert get_temp_color(75.0) == "yellow"  # Above high, below critical
    assert get_temp_color(90.0) == "red"  # Above critical
