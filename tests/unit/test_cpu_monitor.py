"""Test CPU monitor."""

import pytest
from resource_monitor.services.cpu_monitor import get_cpu_metrics


@pytest.mark.asyncio
async def test_get_cpu_metrics(mock_psutil):
    """Test CPU metrics collection."""
    mock_psutil.cpu_percent.side_effect = [45.2, [30.0, 50.0, 60.0, 40.0]]

    metrics = await get_cpu_metrics()

    assert metrics.overall == 45.2
    assert len(metrics.cores) == 4
    assert metrics.cores[0] == 30.0
    assert metrics.cores[1] == 50.0
