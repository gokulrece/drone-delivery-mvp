import requests
from ..models.schemas import DispatchRequest, DispatchResponse
from ..config.settings import settings
from ..services.masumi_client import MasumiClient

masumi = MasumiClient()

class DispatcherManager:
    async def dispatch(self, req: DispatchRequest) -> DispatchResponse:
        # Step 1: LLM picks a drone
        decision = masumi.choose_drone({
            "pickup": req.pickup,
            "destination": req.destination,
            "weight": req.package_weight_kg,
            "priority": req.priority
        })

        drone_id = decision["drone_id"]

        # Step 2: Forward request to drone agent
        payload = {
            "pickup": req.pickup,
            "destination": req.destination,
            "package_weight_kg": req.package_weight_kg,
            "priority": req.priority,
            "requester_id": "dispatcher"
        }

        r = requests.post(f"{settings.drone_agent_url}/deliver", json=payload)
        r.raise_for_status()
        drone_resp = r.json()
        job_id = drone_resp["job_id"]

        return DispatchResponse(
            assigned_drone=drone_id,
            job_id=job_id,
            eta_minutes=drone_resp.get("eta_minutes"),
            status_url=f"{settings.drone_agent_url}/status/{job_id}",
            message="dispatch successful"
        )
