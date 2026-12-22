from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parents[3] / '.env'
CERTS_DIR = Path(__file__).resolve().parents[2] / 'certs'
class Settings(BaseSettings):
    app_name: str = 'Gulag'
    DB_URL: str
    JWT_PRIVATE_KEY: Path = CERTS_DIR / 'jwt-private.pem'
    JWT_PUBLIC_KEY: Path = CERTS_DIR / 'jwt-public.pem'

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        extra="ignore"
    )


settings = Settings()

