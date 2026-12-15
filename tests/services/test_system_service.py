from unittest.mock import patch

from monitoring.collectors.system import (
    CpuMetrics,
    MemoryMetrics,
    UptimeMetrics,
)
from monitoring.services.system_service import collect_system_metrics


def test_collect_system_metrics():
    cpu_metrics = CpuMetrics(
        logical_cores=8,
        physical_cores=4,
        usage_percent=25.0,
        per_core_percent=[10.0, 20.0, 30.0, 40.0],
    )

    memory_metrics = MemoryMetrics(
        total_bytes=16_000_000_000,
        available_bytes=8_000_000_000,
        used_bytes=8_000_000_000,
        usage_percent=50.0,
        swap_total_bytes=2_000_000_000,
        swap_used_bytes=500_000_000,
        swap_percent=25.0,
    )

    uptime_metrics = UptimeMetrics(
        boot_time=1_700_000_000.0,
        uptime_seconds=86_400.0,
    )

    with (
        patch(
            "monitoring.services.system_service.collect_cpu_metrics",
            return_value=cpu_metrics,
        ) as mock_cpu,
        patch(
            "monitoring.services.system_service.collect_memory_metrics",
            return_value=memory_metrics,
        ) as mock_memory,
        patch(
            "monitoring.services.system_service.collect_uptime_metrics",
            return_value=uptime_metrics,
        ) as mock_uptime,
    ):
        result = collect_system_metrics(cpu_interval=0.5)

    mock_cpu.assert_called_once_with(interval=0.5)
    mock_memory.assert_called_once_with()
    mock_uptime.assert_called_once_with()

    assert result.cpu is cpu_metrics
    assert result.memory is memory_metrics
    assert result.uptime is uptime_metrics
