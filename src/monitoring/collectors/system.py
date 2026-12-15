import time
from dataclasses import dataclass

import psutil


@dataclass(frozen=True, slots=True)
class CpuMetrics:
    logical_cores: int
    physical_cores: int | None
    usage_percent: float
    per_core_percent: list[float]


@dataclass(frozen=True, slots=True)
class MemoryMetrics:
    total_bytes: int
    available_bytes: int
    used_bytes: int
    usage_percent: float
    swap_total_bytes: int
    swap_used_bytes: int
    swap_percent: float


@dataclass(frozen=True, slots=True)
class UptimeMetrics:
    boot_time: float
    uptime_seconds: float


def collect_cpu_metrics(interval: float = 1.0) -> CpuMetrics:
    per_core = psutil.cpu_percent(interval=interval, percpu=True)

    total_usage = sum(per_core) / len(per_core) if per_core else 0.0

    return CpuMetrics(
        logical_cores=psutil.cpu_count(logical=True) or 0,
        physical_cores=psutil.cpu_count(logical=False),
        usage_percent=total_usage,
        per_core_percent=per_core,
    )


def collect_memory_metrics() -> MemoryMetrics:
    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    return MemoryMetrics(
        total_bytes=memory.total,
        available_bytes=memory.available,
        used_bytes=memory.used,
        usage_percent=memory.percent,
        swap_total_bytes=swap.total,
        swap_used_bytes=swap.used,
        swap_percent=swap.percent,
    )


def collect_uptime_metrics() -> UptimeMetrics:
    boot_time = psutil.boot_time()
    uptime_seconds = time.time() - boot_time

    return UptimeMetrics(
        boot_time=boot_time,
        uptime_seconds=uptime_seconds,
    )
