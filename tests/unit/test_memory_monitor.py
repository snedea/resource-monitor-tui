"""Test memory monitor."""

import pytest
from resource_monitor.services.memory_monitor import get_memory_metrics


@pytest.mark.asyncio
async def test_get_memory_metrics(mock_psutil):
    """Test memory metrics collection."""
    metrics = await get_memory_metrics()

    assert metrics.percent == 65.5
    assert metrics.used == 8589934592
    assert metrics.total == 17179869184
    assert metrics.available == 8589934592
    assert metrics.swap_percent == 10.5
