# ADR-0001: Python and FastAPI

- **Status:** Accepted
- **Date:** 2026-12-15
- **Decision makers:** Project owner

## Context

The RPi5 Monitoring Dashboard requires a lightweight backend suitable for collecting Linux system information, processing measurements and providing a web-based interface.

Python is a natural candidate because of its extensive ecosystem, Linux integration and relevance to hardware monitoring, automation and embedded development.

The project also serves as an opportunity to develop practical Python skills and explore modern asynchronous web development.

The project owner has previous experience with Flask and has explored FastAPI as a potential alternative. Further interest in FastAPI has developed through exposure to other modern application frameworks, including Quarkus.

However, FastAPI is intended as an independent learning and development path. The project should follow Python conventions and make use of the framework's own capabilities rather than reproduce Quarkus architecture or programming patterns.

The application will initially run directly on Raspberry Pi OS using a Python virtual environment. Containerization is not part of the initial deployment model.

## Decision

Python is selected as the programming language, with FastAPI as the backend framework.

The initial development and deployment target is Python 3.13 to maintain compatibility between the T470 development environment and the Raspberry Pi 5 deployment environment.

The application will use:

- Python 3.13.
- FastAPI for HTTP endpoints and application functionality.
- Uvicorn as the ASGI server.
- Python virtual environments (`venv`) for dependency isolation.
- `pyproject.toml` for project metadata and dependency configuration.
- pytest for automated testing.

The application will follow a modular Python project structure, separating collectors, services, database access, routes and presentation.

## Implementation

Development will primarily take place on the T470 using VS Code.

The GitHub repository will be the common source of the project. Changes will be developed and tested locally before being deployed to the Raspberry Pi 5.

The Raspberry Pi 5 will provide the primary ARM64 integration and deployment environment.

The application will run as a native Linux application using its own Python virtual environment and will eventually be managed through systemd.

The initial implementation should establish:

1. A working Python project structure.
2. Dependency management through `pyproject.toml`.
3. A minimal FastAPI application.
4. A basic Uvicorn development workflow.
5. Automated tests using pytest.

Asynchronous programming will be introduced where it provides practical benefits. Blocking operations, filesystem access, external commands and network requests must be evaluated according to their execution characteristics.

The project should provide opportunities to understand Python's asynchronous execution model through practical implementation and testing.

## Alternatives Considered

### Flask

Flask was previously explored and remains a viable Python web framework.

However, FastAPI is selected because its type-hint-based interfaces, request validation, automatic API documentation and ASGI foundation are particularly interesting for this project.

The decision is also motivated by the desire to explore a modern Python framework rather than continue with an earlier Flask-based approach.

### Django

Django provides a comprehensive web application framework with an integrated ORM, administration interface and many built-in features.

Its broader functionality is not required for the initial monitoring application.

FastAPI offers a smaller and more focused starting point.

### Other programming languages and frameworks

Other technologies could provide similar functionality.

However, Python is particularly relevant to the project's system-monitoring and hardware-oriented interests, while FastAPI provides an opportunity to explore modern asynchronous Python development.

## Consequences

### Positive consequences

- Python provides direct access to a broad Linux and hardware-related ecosystem.
- FastAPI offers modern request handling, validation and API documentation.
- The project becomes an opportunity to explore ASGI and asynchronous programming.
- Python virtual environments provide isolated dependencies without containerization.
- The framework allows a modular application structure without requiring a large frontend framework.
- The project can potentially be adapted to other Linux systems.

### Trade-offs and limitations

- Python is generally slower than compiled languages for CPU-intensive operations.
- Async programming requires an understanding of blocking operations and event-loop behaviour.
- Python dependency compatibility must be considered across development and deployment environments.
- Some Python packages may have different availability or performance characteristics on ARM64.
- FastAPI does not provide a complete application architecture; responsibilities and module boundaries must be designed by the project.

### Future considerations

- Reassess the Python target version when the deployment environment changes.
- Evaluate additional Python libraries based on actual monitoring requirements.
- Consider other ASGI capabilities if the application requires them.
- Evaluate alternative deployment models only if operational requirements justify the additional complexity.

## References

- [Python Documentation](https://docs.python.org/3/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [pytest Documentation](https://docs.pytest.org/)