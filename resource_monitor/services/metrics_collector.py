"""Main metrics collector orchestrator."""

from typing import Dict, Any, List, Optional
from resource_monitor.config import Config
from resource_monitor.models import ProcessInfo
from .cpu_monitor import get_cpu_metrics
from .memory_monitor import get_memory_metrics
from .network_monitor import NetworkMonitor
from .disk_monitor import get_disk_metrics
from .gpu_monitor import GPUMonitor
from .process_monitor import get_top_processes
from .temperature_monitor import get_temperature_metrics
from .historical_data import HistoricalDataManager


class MetricsCollector:
    """Orchestrate collection of all system metrics."""

    def __init__(self, config: Config):
        """
        Initialize metrics collector with all monitor services.

        Args:
            config: Application configuration
        """
        self.config = config

        # Initialize stateful monitors
        self.network_monitor = NetworkMonitor()
        self.gpu_monitor = GPUMonitor()
        self.historical = HistoricalDataManager(maxlen=config.history_length)

        # Track process sorting preference
        self.process_sort_by = "cpu"

    async def collect_all(self) -> Dict[str, Any]:
        """
        Collect all metrics from all monitors.

        Returns:
            Dictionary containing all collected metrics
        """
        metrics = {}

        # Collect CPU metrics
        try:
            cpu_metrics = await get_cpu_metrics()
            metrics["cpu"] = {
                "overall": cpu_metrics.overall,
                "cores": cpu_metrics.cores,
            }
            self.historical.add_cpu(cpu_metrics.overall)
            metrics["cpu"]["history"] = self.historical.get_cpu_history()
        except Exception:
            metrics["cpu"] = {"overall": 0.0, "cores": [], "history": []}

        # Collect memory metrics
        try:
            mem_metrics = await get_memory_metrics()
            metrics["memory"] = {
                "percent": mem_metrics.percent,
                "used": mem_metrics.used,
                "total": mem_metrics.total,
                "available": mem_metrics.available,
                "swap_percent": mem_metrics.swap_percent,
            }
            self.historical.add_memory(mem_metrics.percent)
            metrics["memory"]["history"] = self.historical.get_memory_history()
        except Exception:
            metrics["memory"] = {
                "percent": 0.0,
                "used": 0,
                "total": 0,
                "available": 0,
                "swap_percent": 0.0,
                "history": [],
            }

        # Collect network metrics
        try:
            net_metrics = await self.network_monitor.get_network_metrics()
            metrics["network"] = {
                "upload_speed": net_metrics.upload_speed,
                "download_speed": net_metrics.download_speed,
                "total_sent": net_metrics.total_sent,
                "total_received": net_metrics.total_received,
            }
            self.historical.add_network(
                net_metrics.upload_speed, net_metrics.download_speed
            )
            metrics["network"]["upload_history"] = (
                self.historical.get_network_upload_history()
            )
            metrics["network"]["download_history"] = (
                self.historical.get_network_download_history()
            )
        except Exception:
            metrics["network"] = {
                "upload_speed": 0.0,
                "download_speed": 0.0,
                "total_sent": 0,
                "total_received": 0,
                "upload_history": [],
                "download_history": [],
            }

        # Collect disk metrics
        try:
            disk_metrics = await get_disk_metrics()
            metrics["disks"] = [
                {
                    "device": disk.device,
                    "mountpoint": disk.mountpoint,
                    "percent": disk.percent,
                    "used": disk.used,
                    "total": disk.total,
                }
                for disk in disk_metrics
            ]
        except Exception:
            metrics["disks"] = []

        # Collect GPU metrics (if enabled and available)
        if self.config.show_gpu:
            try:
                gpu_metrics = await self.gpu_monitor.get_gpu_metrics()
                if gpu_metrics:
                    metrics["gpu"] = {
                        "available": True,
                        "name": gpu_metrics.name,
                        "percent": gpu_metrics.percent,
                        "temperature": gpu_metrics.temperature,
                        "mem_used": gpu_metrics.mem_used,
                        "mem_total": gpu_metrics.mem_total,
                    }
                else:
                    metrics["gpu"] = {"available": False}
            except Exception:
                metrics["gpu"] = {"available": False}
        else:
            metrics["gpu"] = {"available": False}

        # Collect temperature metrics (if enabled)
        if self.config.show_temperature:
            try:
                temp_metrics = await get_temperature_metrics()
                metrics["temperatures"] = [
                    {
                        "label": sensor.label,
                        "current": sensor.current,
                        "high": sensor.high,
                        "critical": sensor.critical,
                    }
                    for sensor in temp_metrics
                ]
            except Exception:
                metrics["temperatures"] = []
        else:
            metrics["temperatures"] = []

        # Collect process metrics
        try:
            process_metrics = await get_top_processes(
                sort_by=self.process_sort_by, limit=self.config.process_limit
            )
            metrics["processes"] = [
                {
                    "pid": proc.pid,
                    "name": proc.name,
                    "cpu_percent": proc.cpu_percent,
                    "memory_percent": proc.memory_percent,
                }
                for proc in process_metrics
            ]
        except Exception:
            metrics["processes"] = []

        return metrics

    def set_process_sort(self, sort_by: str) -> None:
        """
        Set process sorting criteria.

        Args:
            sort_by: Sort criteria ("cpu", "memory", "pid", "name")
        """
        if sort_by in ["cpu", "memory", "pid", "name"]:
            self.process_sort_by = sort_by
