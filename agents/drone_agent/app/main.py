from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from .models.schemas import DeliveryRequest, DeliveryStatusResponse
from .tasks.delivery import DeliveryManager
from .config.settings import settings

app = FastAPI(title="Drone Agent - PoC", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.allow_all_origins else settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = DeliveryManager()

@app.get("/health")
async def health():
    return {"status": "ok", "agent": "drone", "env": settings.env}

@app.post("/deliver", response_model=DeliveryStatusResponse, status_code=202)
async def start_delivery(req: DeliveryRequest, background_tasks: BackgroundTasks):
    """
    Start a delivery job. This schedules delivery in background and returns the initial status.
    """
    try:
        job = manager.create_job(req)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # run delivery in background
    background_tasks.add_task(manager.run_job, job.job_id)
    return manager.get_status(job.job_id)

@app.get("/status/{job_id}", response_model=DeliveryStatusResponse)
async def get_status(job_id: str):
    status = manager.get_status(job_id)
    if not status:
        raise HTTPException(status_code=404, detail="job not found")
    return status
