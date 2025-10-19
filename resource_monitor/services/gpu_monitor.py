"""GPU monitoring service with graceful degradation."""

from typing import Optional
from resource_monitor.models import GPUMetrics


class GPUMonitor:
    """GPU monitor with support for NVIDIA GPUs (gracefully degrades if unavailable)."""

    def __init__(self):
        """Initialize GPU monitor and detect GPU availability."""
        self.available = False
        self.pynvml = None
        self.handle = None

        try:
            # Try to import pynvml (nvidia-ml-py)
            import pynvml

            self.pynvml = pynvml

            # Initialize NVML
            pynvml.nvmlInit()

            # Get handle for first GPU
            self.handle = pynvml.nvmlDeviceGetHandleByIndex(0)

            self.available = True
        except ImportError:
            # Library not installed
            pass
        except Exception:
            # No GPU or other initialization error
            pass

    async def get_gpu_metrics(self) -> Optional[GPUMetrics]:
        """
        Get GPU metrics if available.

        Returns:
            GPUMetrics if GPU is available, None otherwise
        """
        if not self.available or self.pynvml is None or self.handle is None:
            return None

        try:
            # Get GPU utilization
            util = self.pynvml.nvmlDeviceGetUtilizationRates(self.handle)

            # Get GPU temperature
            temp = self.pynvml.nvmlDeviceGetTemperature(
                self.handle, self.pynvml.NVML_TEMPERATURE_GPU
            )

            # Get GPU memory info
            mem = self.pynvml.nvmlDeviceGetMemoryInfo(self.handle)

            # Get GPU name
            name = self.pynvml.nvmlDeviceGetName(self.handle)
            if isinstance(name, bytes):
                name = name.decode("utf-8")

            return GPUMetrics(
                name=name,
                percent=float(util.gpu),
                temperature=float(temp),
                mem_used=mem.used,
                mem_total=mem.total,
            )
        except Exception:
            # Return None if any error occurs
            return None

    def __del__(self):
        """Cleanup NVML on destruction."""
        if self.available and self.pynvml is not None:
            try:
                self.pynvml.nvmlShutdown()
            except Exception:
                pass
