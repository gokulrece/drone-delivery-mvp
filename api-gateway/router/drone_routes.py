from fastapi import APIRouter
from services.agent_service import AgentService

router = APIRouter()
drone = AgentService("http://127.0.0.1:8103")

@router.get("/status")
async def get_status():
    return await drone.get("/status")

@router.post("/assign-delivery")
async def assign_delivery(data: dict):
    return await drone.post("/assign-delivery", data)
