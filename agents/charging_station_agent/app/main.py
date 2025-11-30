from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from .models.schemas import ChargeRequest, ChargeStatusResponse
from .tasks.charging import ChargingManager
from .config.settings import settings

app = FastAPI(title="Charging Station Agent", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.allow_all_origins else settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = ChargingManager()

@app.get("/health")
async def health():
    return {"status": "ok", "agent": "charging-station"}

@app.post("/charge", response_model=ChargeStatusResponse, status_code=202)
async def start_charging(req: ChargeRequest, background_tasks: BackgroundTasks):
    job = manager.create_job(req)
    background_tasks.add_task(manager.run_job, job.job_id)
    return manager.get_status(job.job_id)

@app.get("/status/{job_id}", response_model=ChargeStatusResponse)
async def get_status(job_id: str):
    status = manager.get_status(job_id)
    if not status:
        raise HTTPException(status_code=404, detail="job not found")
    return status
