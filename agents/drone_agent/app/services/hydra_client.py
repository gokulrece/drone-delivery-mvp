import requests

class HydraClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def create_transaction(self, tx_type: str, payload: dict):
        res = requests.post(f"{self.base_url}/tx", json={"type": tx_type, "payload": payload})
        if res.ok:
            return res.json().get("tx_id")
        return None
