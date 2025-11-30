from pydantic import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    env: str = "development"
    station_id: str = "station-001"
    allow_all_origins: bool = True
    allowed_origins: List[str] = []
    masumi_base_url: str = "https://masumi.example.org/api"
    masumi_api_key: Optional[str] = None

    class Config:
        env_file = ".env"

settings = Settings()
