from ..config.settings import settings
import requests

class MasumiClient:
    def __init__(self):
        self.base = settings.masumi_base_url
        self.key = settings.masumi_api_key

    def choose_drone(self, metadata):
        """
        Minimal LLM-based drone selection (mock for PoC)
        """
        return {"drone_id": "drone-001", "reason": "closest & available"}
