from ..config.settings import settings
import requests

class MasumiClient:
    def __init__(self):
        self.base = settings.masumi_base_url
        self.key = settings.masumi_api_key

    def ping(self):
        return {"status": "ok", "msg": "Masumi minimal client connected"}
