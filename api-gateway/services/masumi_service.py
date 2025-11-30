import httpx

class MasumiService:
    def __init__(self, api_url, api_key=None):
        self.api_url = api_url
        self.api_key = api_key

    async def infer(self, prompt: str):
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{self.api_url}/infer",
                json={"prompt": prompt},
                headers={"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
            )
            return resp.json()
