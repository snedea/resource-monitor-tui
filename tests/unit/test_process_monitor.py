"""Test process monitor."""

import pytest
from resource_monitor.services.process_monitor import get_top_processes


@pytest.mark.asyncio
async def test_get_top_processes_cpu(mock_psutil):
    """Test getting top processes sorted by CPU."""
    processes = await get_top_processes(sort_by="cpu", limit=20)

    assert len(processes) == 2
    # Should be sorted by CPU descending
    assert processes[0].name == "python"
    assert processes[0].cpu_percent == 25.0
    assert processes[1].name == "chrome"
    assert processes[1].cpu_percent == 15.0


@pytest.mark.asyncio
async def test_get_top_processes_memory(mock_psutil):
    """Test getting top processes sorted by memory."""
    processes = await get_top_processes(sort_by="memory", limit=20)

    assert len(processes) == 2
    # Should be sorted by memory descending
    assert processes[0].memory_percent == 20.0
    assert processes[1].memory_percent == 10.5
