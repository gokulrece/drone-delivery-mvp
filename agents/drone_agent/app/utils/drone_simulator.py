import asyncio

class DroneSimulator:
    def __init__(self):
        self.location = (0, 0)
        self.battery = 100
        self.status = "IDLE"

    async def travel_to(self, new_location):
        print(f"Moving from {self.location} → {new_location}")
        await asyncio.sleep(1)  # simulate movement delay
        self.location = new_location
        self.battery -= 5
