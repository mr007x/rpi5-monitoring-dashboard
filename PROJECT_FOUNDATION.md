# Project Foundation – RPi5 Monitoring Dashboard

**Project name:** RPi5 Monitoring Dashboard  
**Repository:** `rpi5-monitoring-dashboard`  
**Status:** Planning  
**License:** GNU General Public License v3.0 (GPLv3)

## 1. Project Purpose

The RPi5 Monitoring Dashboard is a lightweight, self-hosted monitoring application initially developed and deployed on a Raspberry Pi 5.

Its primary purpose is to provide an overview of the host system, its hardware resources, storage, network activity and running services through a locally accessible web interface.

The application is intended to be useful in everyday operation while also serving as a practical learning project for Python, FastAPI, asynchronous programming and modern Python application development.

The project is developed independently of the Raspberry Pi server infrastructure documentation and other applications hosted on the server.

## 2. Project Goals

### Primary goals

- Monitor the Raspberry Pi 5 host system.
- Display current system metrics and historical measurements.
- Monitor storage devices and filesystem mount status.
- Observe network interfaces and traffic.
- Monitor selected system services and Podman containers.
- Provide a lightweight web-based dashboard.
- Store historical measurements locally.
- Minimize resource consumption and unnecessary storage writes.
- Run as a native Linux application without containerization.

### Learning goals

- Develop practical experience with Python application architecture.
- Explore FastAPI and its ecosystem.
- Understand asynchronous programming and where `async` is useful.
- Work with Python type hints, validation and dependency management.
- Learn testing strategies for system collectors and application services.
- Explore background tasks and scheduled data collection.
- Build a maintainable application using Python conventions and practices.
- Understand the operational aspects of a long-running Linux application.

The application should follow Python and FastAPI conventions rather than reproduce architectural patterns from Quarkus.

## 3. Scope

### Initial scope

The first version focuses on monitoring a single Linux host.

Expected monitoring areas:

**System**

- CPU utilization.
- Per-core CPU utilization where available.
- Memory and swap usage.
- CPU temperature where supported.
- System uptime and load average.

**Storage**

- Filesystem capacity and usage.
- Mount status.
- Monitoring of external storage devices.
- Basic disk activity where available.

**Network**

- Network interface status.
- Received and transmitted traffic.
- Traffic rates over time.

**Services**

- Selected systemd services.
- Caddy service status.
- Podman container status.
- Selected application availability checks.

**History**

- Persistent storage of selected metrics.
- Historical charts.
- Configurable retention and cleanup.

### Out of scope for the initial version

- Distributed monitoring.
- Remote monitoring agents.
- Robot and embedded-system dashboards.
- Advanced alerting and notification systems.
- External monitoring services.
- Prometheus or Grafana integration.
- Multi-user accounts and role management.
- Public internet access.

These areas may be reconsidered as the project evolves.

## 4. Technology Stack

|Area|Technology|
|---|---|
|Language|Python|
|Initial Python target|Python 3.13|
|Backend|FastAPI|
|ASGI server|Uvicorn|
|Python environment|venv|
|Dependency management|pyproject.toml|
|Testing|pytest|
|Database|SQLite|
|Frontend interaction|HTMX|
|CSS|PicoCSS|
|Charts|Chart.js|
|Application execution|systemd|
|Reverse proxy|Caddy|
|Version control|Git|
|Repository hosting|GitHub|
|Development environment|VS Code on T470|
|Initial hosting platform|Raspberry Pi OS Lite 64-bit|

The application will initially run directly on Linux using a dedicated Python virtual environment.

Containerization is not part of the initial deployment model.

The Python version used for development should match the initial deployment target. Python 3.13 is available on the Raspberry Pi 5 and will be used as the initial project target.

## 5. Architecture Principles

### Separation of responsibilities

The application should be divided into clearly defined components.

**Collectors**

Responsible for retrieving information from the host system.

Collectors should have limited responsibilities, predictable outputs and minimal dependencies.

**Services**

Responsible for coordinating collection, processing measurements and implementing application-level operations.

**Database**

Responsible for persistent storage and retrieval of historical measurements.

**Routes**

Responsible for HTTP endpoints, API responses and dashboard views.

**Presentation**

Responsible for HTML templates, static assets and browser-side interactions.

Collectors should not depend on the database or presentation layer.

### Portability

The Raspberry Pi 5 is the initial deployment target, not a permanent architectural limitation.

Where practical, collectors should support other Linux environments and handle unavailable hardware or system interfaces gracefully.

Platform-specific functionality should be isolated rather than spread throughout the application.

### Resource efficiency

The application must remain lightweight enough to run continuously on the Raspberry Pi 5.

Collection intervals, database writes, background tasks and application concurrency should be designed with limited hardware resources in mind.

The monitoring application should also measure its own resource consumption during development and operation.

### Asynchronous programming

Asynchronous programming should be used where it provides a practical benefit.

The application should not use `async` indiscriminately. Blocking operations, filesystem access, external commands and network requests must be considered according to their actual execution characteristics.

The project should provide opportunities to understand Python's asynchronous execution model through practical implementation and testing.

## 6. Operational and Deployment Model

The application will initially run as a native Linux service.

- A dedicated Linux service account will run the application.
- Python dependencies will be isolated in a virtual environment.
- systemd will manage application startup, shutdown and restart.
- Caddy will provide HTTPS and reverse proxy functionality.
- SQLite data will be stored on the external database storage device.

The application must not require root privileges for normal operation.

Additional permissions should only be introduced when a specific collector requires them and the need has been evaluated.

The application should be designed and operated as a small Linux system program, not merely as a web application.

Operational considerations include:

- Predictable startup and shutdown.
- Appropriate logging.
- Controlled filesystem access.
- Handling unavailable hardware and system interfaces.
- Graceful handling of missing external storage.
- Recovery after service or host restarts.
- Health and operational status checks.
- Controlled resource consumption.

The service should not silently assume that every monitored resource is available.

## 7. Development Workflow

Development will primarily take place on the T470 using VS Code.

The intended workflow is:

1. Develop and test locally.
2. Commit changes to Git.
3. Push changes to the GitHub repository.
4. Pull the selected revision onto the Raspberry Pi 5.
5. Create or update the target virtual environment.
6. Run tests and verify the application on ARM64.
7. Deploy through systemd.

The Raspberry Pi 5 is the primary integration and deployment target.

Remote SSH development may be evaluated separately, but is not required for the initial workflow.

Development, testing and deployment environments should remain separate. The application should not be developed directly inside its active production service directory.

## 8. Repository Structure

The project should use a Python `src/` layout.

```
rpi5-monitoring-dashboard/
├── README.md
├── PROJECT_FOUNDATION.md
├── LICENSE
├── pyproject.toml
├── .gitignore
│
├── docs/
│   ├── architecture/
│   ├── adr/
│   └── guides/
│
├── src/
│   └── monitoring/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       ├── collectors/
│       ├── services/
│       ├── database/
│       ├── routes/
│       ├── templates/
│       └── static/
│           ├── css/
│           └── js/
│
└── tests/
    ├── collectors/
    ├── services/
    ├── database/
    └── routes/
```

The structure may evolve as implementation progresses. Modules should be separated when they represent distinct responsibilities, not merely to increase the number of files.

## 9. Security Principles

- Run the application as a dedicated, unprivileged Linux user.
- Do not expose the application directly to the network.
- Use Caddy as the external HTTP entry point.
- Bind the application to localhost.
- Restrict access to the intended local network.
- Avoid unnecessary filesystem permissions.
- Never execute arbitrary user-supplied shell commands.
- Validate and constrain input to application endpoints.
- Keep configuration and secrets outside version control.
- Review additional system permissions individually.

Authentication and authorization are deliberately deferred for a future decision.

The initial deployment is intended for trusted local-network access. Network restrictions are not a substitute for user authentication. Any future access from other networks, including through Tailscale, must trigger a review of the application's security requirements.

## 10. Configuration and Data Management

Application configuration should be separated from application code.

The project will support environment variables and a local configuration file for deployment-specific settings.

Configuration should cover areas such as:

- Application settings.
- Collection intervals.
- Database location.
- Logging behaviour.
- Retention policies.
- Optional collector configuration.

Local configuration and sensitive values must not be committed to Git.

Historical measurements will initially be stored in SQLite on the Raspberry Pi's external database storage.

Data collection and database writes should be controlled to avoid unnecessary storage activity.

## 11. Development Milestones

1. **Project foundation:** Repository, Python environment, dependencies and application skeleton.
2. **Basic system monitoring:** CPU, memory, temperature, uptime and storage.
3. **Dashboard:** Initial HTML interface using HTMX and PicoCSS.
4. **Historical measurements:** SQLite persistence and Chart.js visualizations.
5. **Network and service monitoring:** Network interfaces, systemd and Podman.
6. **Deployment:** Dedicated service account, systemd unit and Caddy integration.
7. **Hardening and documentation:** Tests, permissions, retention, operational guides and performance evaluation.

Milestones are developmental stages rather than fixed release dates.

## 12. Long-term Direction

The project should remain useful as a standalone Linux monitoring application.

Possible future directions include:

- Support for additional Linux hosts.
- Reusable collectors.
- More detailed service monitoring.
- Additional dashboards and historical analysis.
- Optional monitoring of other systems and devices.

Future expansion should be based on actual requirements rather than speculative functionality.

---

**Project status:** Planning  
**Initial target:** Raspberry Pi 5  
**Primary objective:** A useful, lightweight monitoring application and a practical Python/FastAPI learning project.