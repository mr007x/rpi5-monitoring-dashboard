# RPi5 Monitoring Dashboard

A lightweight, self-hosted Linux system monitoring dashboard built with Python and FastAPI.

The project starts as a monitoring solution for a Raspberry Pi 5 running Linux, while also serving as a practical learning project for modern Python development, FastAPI, and asynchronous programming.

## Project Goals

- Monitor the health and resource usage of a Linux host.
- Provide a local web dashboard with current metrics and historical data.
- Keep resource consumption and storage writes low.
- Use a modular architecture with independent monitoring collectors.
- Build a reusable foundation that can be extended to other Linux systems.
- Explore modern Python development through a practical, real-world application.

## Planned Features

Initial monitoring scope:

- CPU usage, per-core load, and system load.
- Memory and swap usage.
- CPU temperature and system uptime.
- Filesystem usage and mount status.
- Network interfaces and traffic.
- Selected systemd services.
- Podman containers and application availability.
- Historical measurements stored in SQLite.

The feature set will evolve as the project develops.

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python 3.13+ |
| Web framework | FastAPI |
| ASGI server | Uvicorn |
| Database | SQLite |
| Frontend | HTMX, PicoCSS, Chart.js |
| Testing | pytest |
| Python tooling | uv |
| Deployment | Linux, systemd |
| Reverse proxy | Caddy |

## Project Structure

```text
rpi5-monitoring-dashboard/
├── docs/
│   ├── adr/
│   ├── architecture/
│   └── guides/
├── src/
│   └── monitoring/
│       ├── collectors/
│       ├── database/
│       ├── routes/
│       ├── services/
│       ├── static/
│       │   ├── css/
│       │   └── js/
│       └── templates/
├── tests/
│   ├── collectors/
│   ├── database/
│   ├── routes/
│   └── services/
├── .gitignore
├── LICENSE
├── PROJECT_FOUNDATION.md
├── README.md
├── pyproject.toml
└── uv.lock
```

## Development Status

**Early development – project foundation established.**

The project structure, technology choices, development environment, and initial architecture decisions are being established before application implementation begins.

The initial development environment uses Python 3.13 and uv. Development takes place on a Linux workstation, with integration testing and deployment verification performed on the Raspberry Pi 5.

## Documentation

- [Project Foundation](PROJECT_FOUNDATION.md) – project scope, goals, architecture principles, security, and operational model.
- [Architecture Decision Records](docs/adr/) – documented technology and architecture decisions.
- [Architecture Documentation](docs/architecture/) – architectural descriptions and diagrams.
- [Guides](docs/guid
