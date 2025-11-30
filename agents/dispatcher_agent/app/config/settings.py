from pydantic import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    env: str = "development"
    allow_all_origins: bool = True
    allowed_origins: List[str] = []

    masumi_base_url: str = "https://masumi.example.org/api"
    masumi_api_key: Optional[str] = None

    drone_agent_url: str = "http://127.0.0.1:8103"
    station_agent_url: str = "http://127.0.0.1:8104"

    class Config:
        env_file = ".env"

settings = Settings()
