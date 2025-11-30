from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models.schemas import DispatchRequest, DispatchResponse
from .tasks.dispatcher import DispatcherManager
from .config.settings import settings

app = FastAPI(title="Dispatcher Agent", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.allow_all_origins else settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = DispatcherManager()

@app.get("/health")
async def health():
    return {"status": "ok", "agent": "dispatcher"}

@app.post("/dispatch", response_model=DispatchResponse)
async def dispatch(req: DispatchRequest):
    try:
        return await manager.dispatch(req)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
