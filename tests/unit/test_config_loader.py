"""Test configuration loading."""

from resource_monitor.config import Config, load_config
import tempfile
import os


def test_config_defaults():
    """Test that Config has correct defaults."""
    config = Config()
    assert config.refresh_rate == 1.0
    assert config.history_length == 60
    assert config.color_threshold_warning == 60.0
    assert config.color_threshold_critical == 85.0
    assert config.show_gpu is True
    assert config.show_temperature is True
    assert config.process_limit == 20


def test_load_config_missing_file():
    """Test loading config when file doesn't exist."""
    config = load_config("nonexistent.toml")
    # Should return defaults
    assert config.refresh_rate == 1.0
    assert config.history_length == 60


def test_load_config_valid_toml():
    """Test loading valid TOML config."""
    toml_content = """
[monitor]
refresh_rate = 2.0
history_length = 120
color_threshold_warning = 70.0
color_threshold_critical = 90.0
show_gpu = false
show_temperature = false
process_limit = 30
"""

    with tempfile.NamedTemporaryFile(mode="w", suffix=".toml", delete=False) as f:
        f.write(toml_content)
        temp_path = f.name

    try:
        config = load_config(temp_path)
        assert config.refresh_rate == 2.0
        assert config.history_length == 120
        assert config.color_threshold_warning == 70.0
        assert config.color_threshold_critical == 90.0
        assert config.show_gpu is False
        assert config.show_temperature is False
        assert config.process_limit == 30
    finally:
        os.unlink(temp_path)
