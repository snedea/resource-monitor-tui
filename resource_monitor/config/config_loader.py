"""Configuration loading from TOML file."""

from dataclasses import dataclass
from pathlib import Path
import sys

# Python 3.11+ has tomllib built-in
if sys.version_info >= (3, 11):
    import tomllib
else:
    try:
        import tomli as tomllib
    except ImportError:
        tomllib = None


@dataclass
class Config:
    """Application configuration."""

    refresh_rate: float = 1.0
    history_length: int = 60
    color_threshold_warning: float = 60.0
    color_threshold_critical: float = 85.0
    show_gpu: bool = True
    show_temperature: bool = True
    process_limit: int = 20


def load_config(config_path: str = "config.toml") -> Config:
    """
    Load configuration from TOML file.

    Args:
        config_path: Path to configuration file

    Returns:
        Config object with settings from file or defaults
    """
    path = Path(config_path)

    # Use defaults if file doesn't exist
    if not path.exists():
        return Config()

    # Use defaults if tomllib not available
    if tomllib is None:
        return Config()

    try:
        with open(path, "rb") as f:
            data = tomllib.load(f)

        # Extract monitor section
        monitor_config = data.get("monitor", {})

        return Config(
            refresh_rate=monitor_config.get("refresh_rate", 1.0),
            history_length=monitor_config.get("history_length", 60),
            color_threshold_warning=monitor_config.get("color_threshold_warning", 60.0),
            color_threshold_critical=monitor_config.get("color_threshold_critical", 85.0),
            show_gpu=monitor_config.get("show_gpu", True),
            show_temperature=monitor_config.get("show_temperature", True),
            process_limit=monitor_config.get("process_limit", 20),
        )
    except Exception:
        # Return defaults on any error
        return Config()
