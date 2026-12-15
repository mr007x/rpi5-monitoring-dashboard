from dataclasses import dataclass

from monitoring.collectors.system import (
    CpuMetrics,
    MemoryMetrics,
    UptimeMetrics,
    collect_cpu_metrics,
    collect_memory_metrics,
    collect_uptime_metrics,
)


@dataclass(frozen=True, slots=True)
class SystemMetrics:
    cpu: CpuMetrics
    memory: MemoryMetrics
    uptime: UptimeMetrics


def collect_system_metrics(cpu_interval: float = 1.0) -> SystemMetrics:
    cpu = collect_cpu_metrics(interval=cpu_interval)
    memory = collect_memory_metrics()
    uptime = collect_uptime_metrics()

    return SystemMetrics(
        cpu=cpu,
        memory=memory,
        uptime=uptime,
    )
