"""Test historical data management."""

from resource_monitor.services.historical_data import HistoricalDataManager


def test_historical_buffer_fifo():
    """Test that historical buffer evicts old data (FIFO)."""
    manager = HistoricalDataManager(maxlen=3)

    manager.add_cpu(10.0)
    manager.add_cpu(20.0)
    manager.add_cpu(30.0)
    manager.add_cpu(40.0)  # Should evict 10.0

    history = manager.get_cpu_history()
    assert history == [20.0, 30.0, 40.0]
    assert len(history) == 3


def test_historical_buffer_memory():
    """Test memory history buffer."""
    manager = HistoricalDataManager(maxlen=5)

    for i in range(5):
        manager.add_memory(float(i * 10))

    history = manager.get_memory_history()
    assert history == [0.0, 10.0, 20.0, 30.0, 40.0]


def test_historical_buffer_network():
    """Test network history buffers."""
    manager = HistoricalDataManager(maxlen=3)

    manager.add_network(100.0, 200.0)
    manager.add_network(110.0, 210.0)

    upload = manager.get_network_upload_history()
    download = manager.get_network_download_history()

    assert upload == [100.0, 110.0]
    assert download == [200.0, 210.0]


def test_empty_history():
    """Test empty history returns empty list."""
    manager = HistoricalDataManager()
    assert manager.get_cpu_history() == []
    assert manager.get_memory_history() == []
