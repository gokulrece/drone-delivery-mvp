from pydantic import BaseModel, Field, condecimal
from typing import Optional, Literal
from uuid import uuid4
from enum import Enum

class Coordinates(BaseModel):
    lat: float
    lon: float

class DeliveryRequest(BaseModel):
    destination: Coordinates
    pickup: Coordinates
    package_weight_kg: float = Field(..., gt=0)
    priority: Literal["low", "normal", "high"] = "normal"
    requester_id: Optional[str] = None

class JobState(str, Enum):
    pending = "pending"
    enroute = "enroute"
    delivered = "delivered"
    failed = "failed"

class DeliveryStatusResponse(BaseModel):
    job_id: str
    drone_id: str
    state: JobState
    current_location: Optional[Coordinates]
    battery_percent: int
    eta_minutes: Optional[int] = None
    message: Optional[str] = None

class InternalJob(BaseModel):
    job_id: str = Field(default_factory=lambda: str(uuid4()))
    request: DeliveryRequest
    state: JobState = JobState.pending
    current_location: Optional[Coordinates] = None
    battery_percent: int = 100
    eta_minutes: Optional[int] = None
    message: Optional[str] = None
