"""Test disk monitor."""

import pytest
from resource_monitor.services.disk_monitor import get_disk_metrics


@pytest.mark.asyncio
async def test_get_disk_metrics(mock_psutil):
    """Test disk metrics collection."""
    metrics = await get_disk_metrics()

    assert len(metrics) == 1
    assert metrics[0].device == "/dev/disk1"
    assert metrics[0].mountpoint == "/"
    assert metrics[0].percent == 50.0
    assert metrics[0].total == 500000000000
