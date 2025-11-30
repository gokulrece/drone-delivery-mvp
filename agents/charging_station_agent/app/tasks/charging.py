import time
import threading
import logging
from typing import Dict, Optional
from ..models.schemas import InternalChargeJob, ChargeRequest, ChargeStatusResponse, ChargeState
from ..config.settings import settings

logger = logging.getLogger("charging")

class ChargingManager:
    def __init__(self):
        self.jobs: Dict[str, InternalChargeJob] = {}
        self._lock = threading.Lock()

    def create_job(self, req: ChargeRequest) -> InternalChargeJob:
        job = InternalChargeJob(
            request=req,
            battery_percent=req.current_battery,
        )
        with self._lock:
            self.jobs[job.job_id] = job
        return job

    def get_status(self, job_id: str) -> Optional[ChargeStatusResponse]:
        job = self.jobs.get(job_id)
        if not job:
            return None
        
        return ChargeStatusResponse(
            job_id=job.job_id,
            drone_id=job.request.drone_id,
            station_id=settings.station_id,
            state=job.state,
            battery_percent=job.battery_percent,
            eta_minutes=job.eta_minutes,
            message=job.message
        )

    def run_job(self, job_id: str):
        job = self.jobs.get(job_id)
        if not job:
            return
        
        job.state = ChargeState.charging
        job.message = "charging started"
        job.eta_minutes = max(1, (100 - job.battery_percent) // 10)

        for _ in range(job.eta_minutes):
            time.sleep(1)
            job.battery_percent = min(100, job.battery_percent + 10)
            job.message = f"charging... {job.battery_percent}%"

            with self._lock:
                self.jobs[job.job_id] = job

        job.state = ChargeState.completed
        job.message = "charging completed"

        with self._lock:
            self.jobs[job.job_id] = job
