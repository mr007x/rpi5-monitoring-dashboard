from monitoring.config import Settings


def test_default_settings():
    config = Settings()

    assert config.app_name == "RPi5 Monitoring Dashboard"
    assert config.app_version == "0.1.0"
    assert config.environment == "development"
    assert config.debug is True


def test_debug_can_be_disabled_with_environment_variable(monkeypatch):
    monkeypatch.setenv("MONITORING_DEBUG", "false")

    config = Settings()

    assert config.debug is False
