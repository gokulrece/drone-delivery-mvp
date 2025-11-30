from fastapi import APIRouter
from services.hydra_service import HydraService

router = APIRouter()
hydra = HydraService("http://127.0.0.1:9000")

@router.post("/microtx")
async def microtx(data: dict):
    return await hydra.create_microtx(data)

@router.get("/transactions")
async def list_tx():
    return await hydra.list_microtx()
