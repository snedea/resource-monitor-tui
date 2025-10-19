"""Pytest configuration and fixtures."""

import pytest
from unittest.mock import MagicMock, Mock


@pytest.fixture
def mock_psutil(monkeypatch):
    """Mock psutil for testing."""
    mock = MagicMock()

    # Mock CPU functions
    mock.cpu_percent = Mock(return_value=45.2)

    # Mock memory functions
    mock.virtual_memory = Mock(
        return_value=Mock(
            percent=65.5, used=8589934592, total=17179869184, available=8589934592
        )
    )
    mock.swap_memory = Mock(return_value=Mock(percent=10.5))

    # Mock network functions
    mock.net_io_counters = Mock(
        return_value=Mock(
            bytes_sent=1000000, bytes_recv=2000000, packets_sent=100, packets_recv=200
        )
    )

    # Mock disk functions
    mock.disk_partitions = Mock(
        return_value=[
            Mock(device="/dev/disk1", mountpoint="/", fstype="apfs", opts="rw")
        ]
    )
    mock.disk_usage = Mock(
        return_value=Mock(total=500000000000, used=250000000000, percent=50.0)
    )

    # Mock process functions
    mock.process_iter = Mock(
        return_value=[
            Mock(
                info={
                    "pid": 1234,
                    "name": "python",
                    "cpu_percent": 25.0,
                    "memory_percent": 10.5,
                }
            ),
            Mock(
                info={
                    "pid": 5678,
                    "name": "chrome",
                    "cpu_percent": 15.0,
                    "memory_percent": 20.0,
                }
            ),
        ]
    )

    monkeypatch.setattr("psutil.cpu_percent", mock.cpu_percent)
    monkeypatch.setattr("psutil.virtual_memory", mock.virtual_memory)
    monkeypatch.setattr("psutil.swap_memory", mock.swap_memory)
    monkeypatch.setattr("psutil.net_io_counters", mock.net_io_counters)
    monkeypatch.setattr("psutil.disk_partitions", mock.disk_partitions)
    monkeypatch.setattr("psutil.disk_usage", mock.disk_usage)
    monkeypatch.setattr("psutil.process_iter", mock.process_iter)

    return mock
