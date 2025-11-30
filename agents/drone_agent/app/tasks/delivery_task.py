import asyncio
from services.hydra_client import hydra_client
from services.cardano_client import cardano_client
from services.masumi_client import masumi_client
from models.delivery import DeliveryRequest, DeliveryStatusResponse
from utils.drone_simulator import DroneSimulator
from config.settings import settings

class DeliveryTask:

    def __init__(self):
        self.sim = DroneSimulator()
        self.microtx_counter = 0
        self.active_delivery = None

    def get_status(self):
        return {
            "drone_id": settings.AGENT_ID,
            "battery_level": self.sim.battery,
            "current_location": self.sim.location,
            "status": self.sim.status,
            "active_delivery": self.active_delivery
        }

    async def start_delivery(self, req: DeliveryRequest):
        self.active_delivery = req.package_id
        self.sim.status = "DELIVERING"

        # Move to pickup
        await self.sim.travel_to(req.pickup_location)
        await hydra_client.send_microtx(0.1, "enter airspace")
        self.microtx_counter += 1

        # Move to drop
        await self.sim.travel_to(req.drop_location)
        await hydra_client.send_microtx(0.1, "delivery charge")
        self.microtx_counter += 1

        return DeliveryStatusResponse(
            status="DELIVERED",
            current_location=self.sim.location,
            message=f"Package {req.package_id} delivered",
            microtx_count=self.microtx_counter
        )

    async def confirm_delivery(self):
        digest = f"{self.active_delivery}-{self.sim.location}"
        await masumi_client.notarize_action({"delivery_digest": digest})
        await cardano_client.notarize_delivery(digest)

        self.sim.status = "IDLE"
        self.active_delivery = None
        self.microtx_counter = 0

        return DeliveryStatusResponse(
            status="CONFIRMED",
            current_location=self.sim.location,
            message="Delivery notarized on Cardano + Masumi",
            microtx_count=0
        )
