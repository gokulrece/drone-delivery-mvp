from services.http_client import HttpClient

class AgentService:
    def __init__(self, base_url):
        self.base_url = base_url
        self.http = HttpClient()

    async def get(self, path):
        return await self.http.get(self.base_url + path)

    async def post(self, path, data):
        return await self.http.post(self.base_url + path, data)
