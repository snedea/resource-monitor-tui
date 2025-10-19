"""Setup script for Resource Monitor TUI."""

from setuptools import setup, find_packages

setup(
    name="resource-monitor-tui",
    version="1.0.0",
    packages=find_packages(),
    python_requires=">=3.11",
    install_requires=[
        "textual>=0.47.0",
        "psutil>=5.9.0",
    ],
    extras_require={
        "gpu": ["nvidia-ml-py>=12.0.0"],
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-mock>=3.11.0",
            "pytest-cov>=4.1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "resource-monitor=resource_monitor.__main__:main",
        ],
    },
)
