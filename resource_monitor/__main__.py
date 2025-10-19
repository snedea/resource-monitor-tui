"""Entry point for Resource Monitor TUI application."""

import sys
import argparse
from pathlib import Path

from resource_monitor.app import ResourceMonitorApp


def main() -> None:
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(
        description="Resource Monitor TUI - Comprehensive system resource monitoring"
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config.toml",
        help="Path to configuration file (default: config.toml)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="Resource Monitor TUI 1.0.0",
    )

    args = parser.parse_args()

    try:
        # Create and run the app
        app = ResourceMonitorApp()
        app.run()
    except KeyboardInterrupt:
        # Clean exit on Ctrl+C
        sys.exit(0)
    except Exception as e:
        print(f"Error starting application: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
