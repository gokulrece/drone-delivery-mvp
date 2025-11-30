import uvicorn
import json
import uuid
import time
from pathlib import Path
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any, List

ROOT = Path(__file__).parent
DB_PATH = ROOT / "db.json"

def load_db() -> Dict[str, Any]:
    if not DB_PATH.exists():
        DB_PATH.write_text(json.dumps({"microtx": {}}))
    return json.loads(DB_PATH.read_text())

def save_db(db: Dict[str, Any]):
    DB_PATH.write_text(json.dumps(db, indent=2))

# Pydantic models
class CreateMicrotxRequest(BaseModel):
    sender: str
    receiver: str
    amount: int
    currency: str = "ADA"
    metadata: Optional[Dict[str, Any]] = None

class MicrotxResponse(BaseModel):
    tx_id: str
    sender: str
    receiver: str
    amount: int
    currency: str
    status: str
    created_at: float
    metadata: Optional[Dict[str, Any]] = None
    ledger_tx_id: Optional[str] = None  # simulated on settlement

# Simple statuses: pending -> confirmed / failed
app = FastAPI(title="Hydra Mock Microtx API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

@app.on_event("startup")
def startup_event():
    # ensure db exists
    load_db()

@app.get("/health")
def health():
    return {"status": "ok", "service": "hydra-mock-microtx"}

@app.post("/microtx", response_model=MicrotxResponse, status_code=201)
def create_microtx(req: CreateMicrotxRequest, background_tasks: BackgroundTasks):
    """
    Create a microtransaction. It will be created with status 'pending'.
    The background task will simulate settlement and optionally confirm it.
    """
    db = load_db()
    microtx = db.get("microtx", {})

    tx_id = str(uuid.uuid4())
    now = time.time()
    record = {
        "tx_id": tx_id,
        "sender": req.sender,
        "receiver": req.receiver,
        "amount": req.amount,
        "currency": req.currency,
        "status": "pending",
        "created_at": now,
        "metadata": req.metadata or {},
        "ledger_tx_id": None
    }
    microtx[tx_id] = record
    db["microtx"] = microtx
    save_db(db)

    # schedule simulated settlement in background (non-blocking)
    background_tasks.add_task(_simulate_settlement, tx_id)

    return record

@app.get("/microtx/{tx_id}", response_model=MicrotxResponse)
def get_microtx(tx_id: str):
    db = load_db()
    record = db.get("microtx", {}).get(tx_id)
    if not record:
        raise HTTPException(status_code=404, detail="microtx not found")
    return record

@app.get("/microtx", response_model=List[MicrotxResponse])
def list_microtx(status: Optional[str] = None, limit: int = 100):
    db = load_db()
    all_tx = list(db.get("microtx", {}).values())
    if status:
        all_tx = [t for t in all_tx if t.get("status") == status]
    return all_tx[:limit]

@app.post("/microtx/{tx_id}/confirm", response_model=MicrotxResponse)
def confirm_microtx(tx_id: str):
    """
    Manually confirm a pending microtx (simulate successful settlement).
    """
    db = load_db()
    microtx = db.get("microtx", {})
    rec = microtx.get(tx_id)
    if not rec:
        raise HTTPException(status_code=404, detail="microtx not found")

    if rec["status"] != "pending":
        raise HTTPException(status_code=400, detail=f"cannot confirm, current status {rec['status']}")

    rec["status"] = "confirmed"
    rec["ledger_tx_id"] = f"ledger-{uuid.uuid4().hex[:12]}"
    rec["confirmed_at"] = time.time()
    microtx[tx_id] = rec
    db["microtx"] = microtx
    save_db(db)
    return rec

@app.post("/microtx/{tx_id}/fail", response_model=MicrotxResponse)
def fail_microtx(tx_id: str):
    """
    Mark a microtx as failed (simulate settlement failure).
    """
    db = load_db()
    microtx = db.get("microtx", {})
    rec = microtx.get(tx_id)
    if not rec:
        raise HTTPException(status_code=404, detail="microtx not found")
    if rec["status"] != "pending":
        raise HTTPException(status_code=400, detail=f"cannot fail, current status {rec['status']}")
    rec["status"] = "failed"
    rec["failed_at"] = time.time()
    microtx[tx_id] = rec
    db["microtx"] = microtx
    save_db(db)
    return rec

def _simulate_settlement(tx_id: str, delay_seconds: int = 3):
    """
    Background simulator: waits `delay_seconds` and randomly confirms or fails the transaction.
    You can customise this logic to call your Cardano scripts, or to integrate with Masumi.
    """
    try:
        time.sleep(delay_seconds)
        db = load_db()
        microtx = db.get("microtx", {})
        rec = microtx.get(tx_id)
        if not rec:
            return
        # For deterministic PoC: confirm all transactions.
        rec["status"] = "confirmed"
        rec["ledger_tx_id"] = f"ledger-{uuid.uuid4().hex[:12]}"
        rec["confirmed_at"] = time.time()
        microtx[tx_id] = rec
        db["microtx"] = microtx
        save_db(db)
    except Exception as e:
        # mark failed if anything goes wrong
        db = load_db()
        microtx = db.get("microtx", {})
        rec = microtx.get(tx_id)
        if rec:
            rec["status"] = "failed"
            rec["failed_at"] = time.time()
            microtx[tx_id] = rec
            db["microtx"] = microtx
            save_db(db)

if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8200, reload=True)
