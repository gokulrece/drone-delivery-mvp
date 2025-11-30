import subprocess

class CardanoService:

    def build_tx(self, from_addr, to_addr, amount):
        subprocess.run(["bash", "scripts/build-tx.sh", from_addr, to_addr, str(amount)], check=False)
        return {"status": "built", "file": "unsigned-tx.json"}

    def sign_tx(self, role):
        path = f"wallets/{role}"
        subprocess.run(["bash", "scripts/sign-tx.sh"], cwd=path, check=False)
        return {"status": "signed", "file": f"{path}/signed-tx.json"}

    def submit_tx(self):
        subprocess.run(["bash", "scripts/submit-tx.sh"], check=False)
        return {"status": "submitted", "txHash": "mock_tx_hash"}
