from fastapi import APIRouter
from services.cardano_service import CardanoService

router = APIRouter()
cardano = CardanoService()

@router.post("/build")
async def build_tx(data: dict):
    return cardano.build_tx(
        from_addr=data["from"],
        to_addr=data["to"],
        amount=data["amount"],
    )

@router.post("/sign")
async def sign_tx(data: dict):
    return cardano.sign_tx(data["role"])

@router.post("/submit")
async def submit_tx():
    return cardano.submit_tx()
