from fastapi import APIRouter
from services.agent_service import AgentService

router = APIRouter()
dispatcher = AgentService("http://127.0.0.1:8104")

@router.post("/create-delivery")
async def create_delivery(data: dict):
    return await dispatcher.post("/create-delivery", data)

@router.get("/pending")
async def pending_deliveries():
    return await dispatcher.get("/pending")
