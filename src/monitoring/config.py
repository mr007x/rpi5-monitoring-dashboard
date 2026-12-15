from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="MONITORING_",
        case_sensitive=False,
    )

    app_name: str = "RPi5 Monitoring Dashboard"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = True


settings = Settings()
