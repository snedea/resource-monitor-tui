"""Test metrics collector integration."""

import pytest
from resource_monitor.services.metrics_collector import MetricsCollector
from resource_monitor.config import Config


@pytest.mark.asyncio
async def test_metrics_collector_full_cycle(mock_psutil):
    """Test full metrics collection cycle."""
    config = Config()
    collector = MetricsCollector(config)

    metrics = await collector.collect_all()

    # Verify all expected keys present
    assert "cpu" in metrics
    assert "memory" in metrics
    assert "network" in metrics
    assert "disks" in metrics
    assert "processes" in metrics
    assert "gpu" in metrics

    # Verify data types
    assert isinstance(metrics["cpu"]["overall"], float)
    assert isinstance(metrics["memory"]["percent"], float)
    assert isinstance(metrics["network"]["upload_speed"], float)
    assert isinstance(metrics["disks"], list)
    assert isinstance(metrics["processes"], list)


@pytest.mark.asyncio
async def test_metrics_collector_historical_data(mock_psutil):
    """Test that historical data is collected."""
    config = Config()
    collector = MetricsCollector(config)

    # Collect metrics multiple times
    await collector.collect_all()
    await collector.collect_all()
    metrics = await collector.collect_all()

    # Historical data should be present
    assert "history" in metrics["cpu"]
    assert len(metrics["cpu"]["history"]) > 0
    assert "history" in metrics["memory"]
    assert len(metrics["memory"]["history"]) > 0
