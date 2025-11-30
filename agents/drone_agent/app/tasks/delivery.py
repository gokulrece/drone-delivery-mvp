"""
Simple DeliveryManager:
- stores jobs in memory (dict)
- calls LLM service to get plan (simulated)
- simulates movement by updating job state & battery
This is intentionally simple for PoC/demo.
"""

import time
import threading
import logging
from typing import Dict, Optional
from ..models.schemas import InternalJob, DeliveryRequest, DeliveryStatusResponse, JobState, Coordinates
from ..services.llm_service import prompt_for_route
from ..config.settings import settings

logger = logging.getLogger("delivery")
logger.setLevel(logging.INFO)

class DeliveryManager:
    def __init__(self):
        self.jobs: Dict[str, InternalJob] = {}
        self._lock = threading.Lock()

    def create_job(self, req: DeliveryRequest) -> InternalJob:
        job = InternalJob(request=req, current_location=req.pickup, battery_percent=settings.max_battery)
        with self._lock:
            self.jobs[job.job_id] = job
        logger.info("created job %s", job.job_id)
        return job

    def get_status(self, job_id: str) -> Optional[DeliveryStatusResponse]:
        job = self.jobs.get(job_id)
        if not job:
            return None
        return DeliveryStatusResponse(
            job_id=job.job_id,
            drone_id=settings.drone_id,
            state=job.state,
            current_location=job.current_location,
            battery_percent=job.battery_percent,
            eta_minutes=job.eta_minutes,
            message=job.message
        )

    def run_job(self, job_id: str):
        """
        Background runner: call LLM for a plan, then simulate progress.
        """
        job = self.jobs.get(job_id)
        if not job:
            logger.error("job not found: %s", job_id)
            return

        logger.info("running job %s", job_id)
        job.state = JobState.enroute
        job.message = "planning route"

        try:
            plan = prompt_for_route(
                pickup={"lat": job.request.pickup.lat, "lon": job.request.pickup.lon},
                destination={"lat": job.request.destination.lat, "lon": job.request.destination.lon},
                metadata={"package_weight_kg": job.request.package_weight_kg, "priority": job.request.priority}
            )
            # For PoC: interpret plan loosely
            eta = None
            if isinstance(plan, dict):
                eta = plan.get("eta_minutes")
                job.message = plan.get("plan") or plan.get("message") or "Plan received"
            else:
                job.message = "Plan received"
            job.eta_minutes = int(eta) if eta else None
        except Exception as e:
            job.state = JobState.failed
            job.message = f"planning failed: {e}"
            logger.exception("planning failed")
            return

        # Simulate flight: do N steps, drain battery
        steps = 5
        lat_step = (job.request.destination.lat - job.request.pickup.lat) / steps
        lon_step = (job.request.destination.lon - job.request.pickup.lon) / steps

        for i in range(1, steps + 1):
            time.sleep(1)  # simulate time passing (for PoC each step = 1s)
            # update location & battery
            new_loc = Coordinates(
                lat=job.request.pickup.lat + lat_step * i,
                lon=job.request.pickup.lon + lon_step * i
            )
            job.current_location = new_loc
            job.battery_percent = max(0, job.battery_percent - int(settings.max_battery / (steps * 2)))
            job.message = f"in flight step {i}/{steps}"

            with self._lock:
                self.jobs[job.job_id] = job

            logger.debug("job %s step %d battery %d", job.job_id, i, job.battery_percent)

            if job.battery_percent <= 5:
                job.state = JobState.failed
                job.message = "battery too low, aborting"
                logger.warning("job %s aborted due to battery", job.job_id)
                return

        # mark delivered
        job.state = JobState.delivered
        job.message = "delivered successfully"
        job.current_location = job.request.destination
        job.battery_percent = max(0, job.battery_percent - 2)
        job.eta_minutes = 0

        with self._lock:
            self.jobs[job.job_id] = job

        logger.info("job %s delivered", job.job_id)
