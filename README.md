# Drone Delivery MVP (Cardano + Masumi + Hydra - Simulated)

## Quickstart (local)
1. Start hydra mock:
   - `cd hydra/mock-microtx-api`
   - `pip install -r requirements.txt`
   - `uvicorn server:app --reload --port 8001`

2. Start charging station:
   - `cd agents/charging_station_agent/app`
   - `pip install -r requirements.txt`
   - `uvicorn main:app --reload --port 8101`

3. Start dispatcher:
   - `cd agents/dispatcher_agent/app`
   - `pip install -r requirements.txt`
   - `uvicorn main:app --reload --port 8102`

4. Start drone:
   - `cd agents/drone_agent/app`
   - `pip install -r requirements.txt`
   - `uvicorn main:app --reload --port 8103`

5. Start api gateway:
   - `cd api-gateway`
   - `pip install -r requirements.txt` (same reqs as other small apps)
   - `uvicorn main:app --reload --port 8080`

6. Start frontend:
   - `cd frontend/dashboard`
   - `npm install`
   - `npm run dev` and open http://localhost:3000

## Notes
- Cardano notarization is simulated in `api-gateway/metadata`. Use `cardano-cli` to integrate real tx builds.
- Masumi SDK integration points are replaceable in agent `services/` — these agents are structured to accept a Masumi client later.
