import httpx

class HttpClient:
    async def get(self, url):
        async with httpx.AsyncClient() as client:
            resp = await client.get(url)
            return resp.json()

    async def post(self, url, data):
        async with httpx.AsyncClient() as client:
            resp = await client.post(url, json=data)
            return resp.json()
