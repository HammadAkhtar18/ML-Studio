from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "ML Studio"
    database_url: str = "sqlite:///./data/mlstudio.db"
    data_dir: Path = Path("data")
    max_upload_mb: int = 100
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
