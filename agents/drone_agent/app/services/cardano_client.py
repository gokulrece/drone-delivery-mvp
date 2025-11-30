import json
from pathlib import Path

class CardanoClient:
    def __init__(self, wallet: str):
        self.wallet = wallet

    def submit_metadata(self, metadata: dict):
        path = Path(f"cardano/metadata/delivery_{int(time.time())}.json")
        path.write_text(json.dumps(metadata))
        return str(path)
