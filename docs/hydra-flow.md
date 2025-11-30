# ⚡ **Hydra Flow – Drone Delivery MVP (Masumi + Hydra + Cardano)**

This document explains **how Hydra micro-transactions** fit into the drone delivery workflow.
Hydra is used to enable **instant, low-cost, off-chain payments** between agents (Drone, Charging Station, Dispatcher).

---

# 🧩 **1. Purpose of Hydra in the System**

Hydra Nodes enable:

### ✔ Instant micro-transactions

Drone paying charging fee (0.1–0.2 ADA) instantly, no blockchain delay.

### ✔ Off-chain smart-contract collaboration

Agents settle balances off-chain in milliseconds.

### ✔ Scalable multi-agent economy

Supports multiple drones, stations, and dispatcher nodes.

Hydra is NOT replacing Cardano.
Hydra handles fast **operational payments**, while Cardano handles **final notarization**.

---

# 🛰 **2. High-Level Architecture**

```
DRONE AGENT   →   API Gateway   →   HYDRA NODE
     ↓                                   ↓
  charging fee                      microTX ledger
```

Your stack includes a **mock Hydra node** for PoC:

```
hydra/mock-microtx-api/
```

The API Gateway exposes:

```
/api/v1/hydra/pay
/api/v1/hydra/transactions
```

---

# 🔄 **3. Transaction Flow (Drone → Charging Station)**

This is the main use case.

---

## **Step 1 — Drone completes delivery**

Drone battery is low (<25%).
Dispatcher instructs drone to go to a charging station.

---

## **Step 2 — Drone requests charging**

```
POST /station/request-charge
```

Station agent either:

* assigns a slot
* places drone in queue

---

## **Step 3 — Drone charges**

Charging process simulated:

```
0% → 100% over time
```

---

## **Step 4 — Charging Station triggers payment request**

Station → API Gateway:

```
POST /hydra/pay
{
  "from": "drone",
  "to": "station",
  "amount": 0.2
}
```

---

## **Step 5 — Hydra processes instant micro-transaction**

Mock Hydra server performs:

* record in `db.json`
* generate txId
* update balances

Response:

```json
{
  "status": "OK",
  "txId": "hydra_tx_872361"
}
```

---

## **Step 6 — Dispatcher logs micro-transaction**

Dispatcher receives:

```
taskId
droneId
stationId
hydraTxId
cost
timestamp
```

---

## **Step 7 — Frontend displays in “Transaction Timeline”**

Real-time UI component:

* Charging started
* Micro-payment requested
* Hydra TX created
* Charging complete

---

# 🧮 **4. Hydra Wallet Model**

Each agent uses a small "off-chain wallet":

```
{
  "drone": {
    "balance": 5.0
  },
  "station": {
    "balance": 1.2
  },
  "dispatcher": {
    "balance": 10.0
  }
}
```

Update rules:

```
balance[from] -= amount
balance[to] += amount
```

All stored inside `hydra/mock-microtx-api/db.json`.

---

# ⚙ **5. Hydra Mock API Specification**

### **POST /pay**

```
{
  "from": "drone",
  "to": "station",
  "amount": 0.2
}
```

### Response:

```
{
  "status": "OK",
  "txId": "hydra_tx_123456"
}
```

---

### **GET /transactions**

Returns entire micro-tx log.

---

# 🧠 **6. Masumi + Hydra Decision Flow**

Masumi is used to reason whether a Hydra transaction is needed.

Example prompt:

> “Drone DRONE-001 battery is 8%. Should it go to station CS-01 and initiate a Hydra micro-payment after charging?”

Masumi output:

```
{
  "action": "GO_TO_STATION",
  "station": "CS-01",
  "shouldPay": true,
  "estimatedCost": 0.2
}
```

---

# 🧱 **7. State Machine Diagram**

```
DRONE (NEEDS_CHARGE)
      ↓
REQUEST_CHARGE
      ↓ station assigns slot
CHARGING
      ↓
CHARGE_COMPLETE
      ↓
HYDRA_PAYMENT
      ↓ instant tx
DRONE_READY
```

---

# 🔗 **8. Hydra-to-Cardano Settlement (Future)**

Not implemented in PoC, but planned.

Hydra head can be closed → settlement to Cardano L1 blockchain.

This will allow:

* audit trail
* reconciliation
* cheaper L2 payment processing

---

# 🏁 **9. Summary**

| Layer           | Purpose                                        |
| --------------- | ---------------------------------------------- |
| **Hydra**       | Fast micro-transaction payments between agents |
| **Cardano**     | Final notarization of deliveries               |
| **Masumi**      | AI reasoning for agent decisions               |
| **API Gateway** | Unified interface & routing                    |
| **Agents**      | Autonomous drone ecosystem                     |

Hydra enables **real-time economic coordination** between drones, charging stations, and dispatchers.

---

# ✔ End of Document
