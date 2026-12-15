from types import SimpleNamespace
from unittest.mock import patch

from monitoring.collectors.system import (
    collect_cpu_metrics,
    collect_memory_metrics,
    collect_uptime_metrics,
)


def test_collect_cpu_metrics():
    with (
        patch(
            "monitoring.collectors.system.psutil.cpu_percent",
            return_value=[10.0, 20.0, 30.0, 40.0],
        ),
        patch(
            "monitoring.collectors.system.psutil.cpu_count",
            side_effect=[8, 4],
        ),
    ):
        result = collect_cpu_metrics(interval=0.5)

    assert result.logical_cores == 8
    assert result.physical_cores == 4
    assert result.usage_percent == 25.0
    assert result.per_core_percent == [10.0, 20.0, 30.0, 40.0]


def test_collect_memory_metrics():
    memory_data = SimpleNamespace(
        total=16_000_000_000,
        available=8_000_000_000,
        used=8_000_000_000,
        percent=50.0,
    )

    swap_data = SimpleNamespace(
        total=2_000_000_000,
        used=500_000_000,
        percent=25.0,
    )

    with (
        patch(
            "monitoring.collectors.system.psutil.virtual_memory",
            return_value=memory_data,
        ),
        patch(
            "monitoring.collectors.system.psutil.swap_memory",
            return_value=swap_data,
        ),
    ):
        result = collect_memory_metrics()

    assert result.total_bytes == 16_000_000_000
    assert result.available_bytes == 8_000_000_000
    assert result.used_bytes == 8_000_000_000
    assert result.usage_percent == 50.0
    assert result.swap_total_bytes == 2_000_000_000
    assert result.swap_used_bytes == 500_000_000
    assert result.swap_percent == 25.0


def test_collect_uptime_metrics():
    with (
        patch(
            "monitoring.collectors.system.psutil.boot_time",
            return_value=1_700_000_000.0,
        ),
        patch(
            "monitoring.collectors.system.time.time",
            return_value=1_700_086_400.0,
        ),
    ):
        result = collect_uptime_metrics()

    assert result.boot_time == 1_700_000_000.0
    assert result.uptime_seconds == 86_400.0
