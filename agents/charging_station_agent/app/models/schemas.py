from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from uuid import uuid4

class ChargeState(str, Enum):
    pending = "pending"
    charging = "charging"
    completed = "completed"
    failed = "failed"

class ChargeRequest(BaseModel):
    drone_id: str
    current_battery: int = Field(..., ge=0, le=100)

class ChargeStatusResponse(BaseModel):
    job_id: str
    drone_id: str
    station_id: str
    state: ChargeState
    battery_percent: int
    eta_minutes: Optional[int] = None
    message: Optional[str] = None

class InternalChargeJob(BaseModel):
    job_id: str = Field(default_factory=lambda: str(uuid4()))
    request: ChargeRequest
    state: ChargeState = ChargeState.pending
    battery_percent: int = 0
    eta_minutes: Optional[int] = None
    message: Optional[str] = None
