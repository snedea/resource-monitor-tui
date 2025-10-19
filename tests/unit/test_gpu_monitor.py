"""Test GPU monitor."""

import pytest
from resource_monitor.services.gpu_monitor import GPUMonitor


def test_gpu_graceful_degradation():
    """Test GPU monitor when library not available."""
    # GPU monitor should handle missing library gracefully
    monitor = GPUMonitor()
    # On most systems without GPU, this will be False
    assert isinstance(monitor.available, bool)


@pytest.mark.asyncio
async def test_gpu_metrics_when_unavailable():
    """Test GPU metrics return None when unavailable."""
    monitor = GPUMonitor()
    monitor.available = False

    metrics = await monitor.get_gpu_metrics()
    assert metrics is None
