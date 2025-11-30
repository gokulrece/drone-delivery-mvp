from fastapi import APIRouter
from services.agent_service import AgentService

router = APIRouter()
station = AgentService("http://127.0.0.1:8105")

@router.get("/availability")
async def availability():
    return await station.get("/availability")

@router.post("/reserve")
async def reserve(data: dict):
    return await station.post("/reserve", data)
