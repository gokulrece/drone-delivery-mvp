# from pydantic import BaseSettings

# class Settings(BaseSettings):
#     AGENT_ID: str = "drone-agent-001"

#     HYDRA_API: str = "http://127.0.0.1:8001"
#     CARDANO_NODE_URL: str = "http://127.0.0.1:8090"
#     MASUMI_URL: str = "http://127.0.0.1:8030"

# settings = Settings()

from pydantic import BaseSettings, AnyHttpUrl
from typing import List, Optional

class Settings(BaseSettings):
    env: str = "development"
    allow_all_origins: bool = True
    allowed_origins: List[str] = []
    masumi_base_url: AnyHttpUrl = "https://masumi.example.org/api"  # replace with real
    masumi_auth_url: str = "https://masumi.example.org/auth"        # replace with real
    masumi_api_key: Optional[str] = None
    drone_id: str = "drone-001"
    max_battery: int = 100

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
