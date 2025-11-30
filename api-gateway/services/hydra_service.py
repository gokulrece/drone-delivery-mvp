from services.http_client import HttpClient

class HydraService:
    def __init__(self, base_url):
        self.base_url = base_url
        self.http = HttpClient()

    async def create_microtx(self, data):
        return await self.http.post(f"{self.base_url}/microtx", data)

    async def list_microtx(self):
        return await self.http.get(f"{self.base_url}/transactions")
