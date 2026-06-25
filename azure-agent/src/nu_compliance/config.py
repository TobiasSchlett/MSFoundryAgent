from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    azure_ai_project_connection_string: str
    azure_openai_deployment: str = "gpt-4o"
    azure_openai_api_version: str = "2025-05-01-preview"

    bing_connection_name: str = "bing-nucompliance-dev"

    azure_document_intelligence_endpoint: str = ""
    azure_document_intelligence_key: str = ""

    applicationinsights_connection_string: str = ""

    log_level: str = "INFO"
    environment: str = "development"

    mindestlohn_db_path: str = "data/mindestlohn.db"


def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
