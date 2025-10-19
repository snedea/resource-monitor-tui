"""Test application startup and integration."""

import pytest
from resource_monitor.app import ResourceMonitorApp


@pytest.mark.asyncio
async def test_app_creates_successfully():
    """Test that app can be instantiated."""
    app = ResourceMonitorApp()
    assert app is not None
    assert app.config is not None
    assert app.collector is not None


@pytest.mark.asyncio
async def test_app_has_widgets():
    """Test that app has all required widgets."""
    app = ResourceMonitorApp()

    assert app.cpu_widget is not None
    assert app.memory_widget is not None
    assert app.network_widget is not None
    assert app.disk_widget is not None
    assert app.gpu_widget is not None
    assert app.process_widget is not None


@pytest.mark.asyncio
async def test_update_metrics_doesnt_crash():
    """Test that update_metrics runs without crashing."""
    app = ResourceMonitorApp()

    # Should not raise exception
    await app.update_metrics()
