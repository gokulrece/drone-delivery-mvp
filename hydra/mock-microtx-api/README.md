# Hydra Mock Microtransaction Server

Small FastAPI service that simulates Hydra-style microtransactions for local development and testing.

## Endpoints

- `GET /health` — health check
- `POST /microtx` — create a microtransaction  
  Body: `{ "sender": "addr1", "receiver": "addr2", "amount": 100, "currency": "ADA", "metadata": { ... } }`
- `GET /microtx` — list microtransactions (optional query: `?status=pending`)
- `GET /microtx/{tx_id}` — get details for one microtx
- `POST /microtx/{tx_id}/confirm` — manually confirm (settle) microtx
- `POST /microtx/{tx_id}/fail` — mark microtx as failed

## Usage

1. Create virtualenv and install:
   ```bash
   cd hydra/mock-microtx
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
   pip install -r requirements.txt
