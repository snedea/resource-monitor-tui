# Testing Guide

Complete guide to testing Resource Monitor TUI.

## Test Suite Overview

The test suite consists of:
- **26 total tests** (all passing)
- **21 unit tests** - Test individual components in isolation
- **5 integration tests** - Test component interactions
- **0.67 second execution time** - Fast feedback loop

## Running Tests

### Run All Tests

```bash
# Run all tests with default output
pytest

# Run with verbose output
pytest -v

# Run with short traceback
pytest --tb=short
```

### Run Specific Test Categories

```bash
# Unit tests only
pytest tests/unit/

# Integration tests only
pytest tests/integration/

# Specific test file
pytest tests/unit/test_formatters.py

# Specific test function
pytest tests/unit/test_formatters.py::test_format_bytes
```

### Run with Coverage

```bash
# Generate coverage report
pytest --cov=resource_monitor --cov-report=html

# View coverage in browser
open htmlcov/index.html
```

## Test Structure

### Unit Tests (tests/unit/)

Test individual functions and classes in isolation with mocked dependencies.

#### Utility Tests
- `test_formatters.py` - Data formatting functions
  - `test_format_bytes` - Byte to human-readable conversion
  - `test_format_speed` - Network speed formatting
  - `test_format_percent` - Percentage formatting

- `test_colors.py` - Color calculation
  - `test_get_usage_color` - Usage threshold colors
  - `test_get_usage_color_custom_thresholds` - Custom thresholds
  - `test_get_temp_color` - Temperature colors

#### Configuration Tests
- `test_config_loader.py` - Configuration management
  - `test_config_defaults` - Default values
  - `test_load_config_missing_file` - Missing file handling
  - `test_load_config_valid_toml` - TOML parsing

#### Data Collection Tests
- `test_cpu_monitor.py` - CPU metrics
  - `test_get_cpu_metrics` - CPU data collection with mocked psutil

- `test_memory_monitor.py` - Memory metrics
  - `test_get_memory_metrics` - Memory data collection

- `test_network_monitor.py` - Network metrics
  - `test_network_speed_calculation` - Speed calculation logic

- `test_disk_monitor.py` - Disk metrics
  - `test_get_disk_metrics` - Disk enumeration

- `test_process_monitor.py` - Process metrics
  - `test_get_top_processes_cpu` - CPU sorting
  - `test_get_top_processes_memory` - Memory sorting

- `test_gpu_monitor.py` - GPU metrics
  - `test_gpu_graceful_degradation` - Missing library handling
  - `test_gpu_metrics_when_unavailable` - Unavailable GPU

- `test_historical_data.py` - Historical data management
  - `test_historical_buffer_fifo` - FIFO eviction
  - `test_historical_buffer_memory` - Memory buffer
  - `test_historical_buffer_network` - Network buffers
  - `test_empty_history` - Empty buffer handling

### Integration Tests (tests/integration/)

Test interactions between components with mocked external dependencies.

- `test_metrics_collector.py` - Full pipeline
  - `test_metrics_collector_full_cycle` - Complete collection cycle
  - `test_metrics_collector_historical_data` - Historical accumulation

- `test_app_startup.py` - Application integration
  - `test_app_creates_successfully` - App instantiation
  - `test_app_has_widgets` - Widget creation
  - `test_update_metrics_doesnt_crash` - Update cycle

## Writing Tests

### Test Fixtures (conftest.py)

The `conftest.py` file provides reusable test fixtures:

```python
@pytest.fixture
def mock_psutil(monkeypatch):
    """Mock psutil for testing."""
    # Returns mock with preset values
```

Usage:
```python
def test_something(mock_psutil):
    # mock_psutil automatically injected
    # All psutil calls return mocked data
```

### Unit Test Example

```python
import pytest
from resource_monitor.services.cpu_monitor import get_cpu_metrics

@pytest.mark.asyncio
async def test_get_cpu_metrics(mock_psutil):
    """Test CPU metrics collection."""
    # Arrange
    mock_psutil.cpu_percent.side_effect = [45.2, [30.0, 50.0, 60.0, 40.0]]

    # Act
    metrics = await get_cpu_metrics()

    # Assert
    assert metrics.overall == 45.2
    assert len(metrics.cores) == 4
    assert metrics.cores[0] == 30.0
```

### Integration Test Example

```python
import pytest
from resource_monitor.services.metrics_collector import MetricsCollector
from resource_monitor.config import Config

@pytest.mark.asyncio
async def test_metrics_collector_full_cycle(mock_psutil):
    """Test full metrics collection cycle."""
    config = Config()
    collector = MetricsCollector(config)

    metrics = await collector.collect_all()

    assert "cpu" in metrics
    assert "memory" in metrics
    assert isinstance(metrics["cpu"]["overall"], float)
```

### Testing Async Functions

Use `@pytest.mark.asyncio` decorator:

```python
@pytest.mark.asyncio
async def test_async_function():
    result = await some_async_function()
    assert result is not None
```

### Mocking External Dependencies

Use `monkeypatch` or `unittest.mock`:

```python
def test_with_monkeypatch(monkeypatch):
    monkeypatch.setattr("psutil.cpu_percent", lambda: 50.0)
    # Test code here
```

## Test Coverage

### Current Coverage

- **Services Layer**: ~95% coverage
- **Utilities Layer**: 100% coverage
- **Models Layer**: Implicit coverage (used in tests)
- **Widgets Layer**: Basic coverage (instantiation tested)

### Coverage Goals

- Maintain >90% coverage for services
- 100% coverage for utilities
- Add UI rendering tests (requires Textual test harness)

### Viewing Coverage

```bash
# Generate HTML coverage report
pytest --cov=resource_monitor --cov-report=html

# Open in browser
open htmlcov/index.html

# Terminal coverage report
pytest --cov=resource_monitor --cov-report=term
```

## Continuous Integration

### GitHub Actions (Example)

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -e ".[dev]"
      - run: pytest --cov
```

## Test Best Practices

### Do's ✅

- **Mock External Dependencies**: Always mock psutil, network calls, etc.
- **Test Edge Cases**: Empty lists, None values, errors
- **Use Descriptive Names**: `test_cpu_metrics_handles_empty_core_list`
- **One Assertion Per Concept**: Test one thing at a time
- **Use Fixtures**: Reuse common setup with fixtures
- **Test Error Handling**: Verify graceful degradation

### Don'ts ❌

- **Don't Test Implementation**: Test behavior, not internals
- **Don't Use Real System Calls**: Always mock psutil
- **Don't Write Flaky Tests**: Tests should be deterministic
- **Don't Skip Error Cases**: Test failure paths too
- **Don't Ignore Warnings**: Fix deprecation warnings

## Debugging Tests

### Run with Debug Output

```bash
# Print all output
pytest -s

# Stop at first failure
pytest -x

# Debug with pdb
pytest --pdb
```

### Print in Tests

```python
def test_something():
    result = calculate()
    print(f"Result: {result}")  # Visible with -s flag
    assert result == expected
```

### Inspect Mocks

```python
def test_with_mock(mock_psutil):
    function_under_test()

    # Verify mock was called
    assert mock_psutil.cpu_percent.called
    assert mock_psutil.cpu_percent.call_count == 2
```

## Performance Testing

### Timing Tests

```python
import time

def test_performance():
    start = time.time()
    result = expensive_operation()
    duration = time.time() - start

    assert duration < 1.0  # Should complete in <1 second
```

### Memory Testing

```python
import tracemalloc

def test_memory_usage():
    tracemalloc.start()
    result = memory_intensive_operation()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    assert peak < 10 * 1024 * 1024  # Less than 10MB
```

## Adding New Tests

### Checklist for New Features

When adding a new feature:

1. ✅ Write unit tests for new functions
2. ✅ Write integration tests for component interactions
3. ✅ Update fixtures if new mocks needed
4. ✅ Run full test suite: `pytest`
5. ✅ Check coverage: `pytest --cov`
6. ✅ Update this guide if new patterns emerge

### Test File Naming

- Test files: `test_*.py`
- Test functions: `test_*`
- Test classes: `Test*`

### Test Organization

```
tests/
├── unit/
│   ├── test_feature_a.py
│   └── test_feature_b.py
└── integration/
    └── test_feature_integration.py
```

## Troubleshooting Tests

### Import Errors

**Problem**: `ModuleNotFoundError`

**Solution**:
```bash
# Install package in development mode
pip install -e .
```

### Async Test Errors

**Problem**: `RuntimeWarning: coroutine not awaited`

**Solution**: Add `@pytest.mark.asyncio` decorator

### Mock Not Working

**Problem**: Mock not being used

**Solution**: Check patch path:
```python
# Correct: patch where it's used
@patch('resource_monitor.services.cpu_monitor.psutil')

# Incorrect: patch where it's defined
@patch('psutil.cpu_percent')
```

### Fixture Not Found

**Problem**: `fixture not found`

**Solution**: Ensure `conftest.py` is in test directory

## Test Maintenance

### Regular Tasks

- Run tests before committing: `pytest`
- Update tests when changing behavior
- Remove obsolete tests
- Keep fixtures up to date
- Monitor test execution time

### Refactoring Tests

When tests become slow or complex:

1. Extract common setup to fixtures
2. Parametrize similar tests
3. Split large test files
4. Remove redundant tests

## Resources

- [pytest Documentation](https://docs.pytest.org/)
- [pytest-asyncio](https://pytest-asyncio.readthedocs.io/)
- [unittest.mock](https://docs.python.org/3/library/unittest.mock.html)
- [Testing Best Practices](https://docs.python-guide.org/writing/tests/)
