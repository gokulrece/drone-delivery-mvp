from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from router.drone_routes import router as drone_router
from router.dispatcher_routes import router as dispatcher_router
from router.station_routes import router as station_router
from router.hydra_routes import router as hydra_router
from router.cardano_routes import router as cardano_router

app = FastAPI(title="Drone Delivery API Gateway")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(drone_router, prefix="/drone")
app.include_router(dispatcher_router, prefix="/dispatcher")
app.include_router(station_router, prefix="/station")
app.include_router(hydra_router, prefix="/hydra")
app.include_router(cardano_router, prefix="/cardano")

@app.get("/")
def root():
    return {"message": "API Gateway is running"}
