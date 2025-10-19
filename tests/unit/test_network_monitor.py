"""Test network monitor."""

import pytest
from resource_monitor.services.network_monitor import NetworkMonitor


@pytest.mark.asyncio
async def test_network_speed_calculation(mock_psutil):
    """Test network speed calculation."""
    monitor = NetworkMonitor()

    # First call initializes baseline
    metrics1 = await monitor.get_network_metrics()
    assert metrics1.upload_speed == 0.0
    assert metrics1.download_speed == 0.0

    # Second call calculates speed
    mock_psutil.net_io_counters.return_value.bytes_sent = 2000000
    mock_psutil.net_io_counters.return_value.bytes_recv = 4000000

    metrics2 = await monitor.get_network_metrics()

    # Speed should be positive (exact value depends on timing)
    assert metrics2.upload_speed >= 0.0
    assert metrics2.download_speed >= 0.0
    assert metrics2.total_sent == 2000000
    assert metrics2.total_received == 4000000
