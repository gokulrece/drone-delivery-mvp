from pydantic import BaseModel
from typing import Optional, Dict

class DispatchRequest(BaseModel):
    pickup: Dict[str, float]
    destination: Dict[str, float]
    package_weight_kg: float
    priority: str = "normal"

class DispatchResponse(BaseModel):
    assigned_drone: str
    job_id: str
    eta_minutes: Optional[int] = None
    status_url: str
    message: Optional[str] = None
