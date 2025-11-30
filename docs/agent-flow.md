# 🚁 **Agent Flow – Drone Delivery MVP (Masumi + Hydra + Cardano)**

This document describes the flow of intelligence and interactions between:

* **Dispatcher Agent**
* **Drone Agent**
* **Charging Station Agent**
* **Hydra Micro-transactions Layer**
* **Cardano Blockchain Layer**
* **Masumi LLM Reasoning**

Every agent is autonomous, event-driven, and connected through the **API Gateway**.

---

# 🧩 **1. High-Level Overview**

```
USER / FRONTEND
      ↓
DISPATCHER AGENT → assigns → DRONE AGENT → interacts → CHARGING STATION
      ↓                                ↓
   CARDANO (receipt)              HYDRA (micro-payments)
```

---

# 🔥 **2. Dispatcher Agent Flow**

The **Dispatcher Agent** is the orchestrator.

### **Step 1 — Receive Delivery Request**

1. Frontend sends:

   ```
   pickup → dispatcher
   drop → dispatcher
   ```
2. Dispatcher creates a **Task ID**.

---

### **Step 2 — Query Drone Availability (Masumi)**

Dispatcher calls Masumi:

```
“Which drone can complete this task fastest based on location, battery, and load?”
```

Masumi responds with:

```json
{
  "bestDrone": "DRONE-001",
  "reasoning": "Nearby, sufficient battery"
}
```

---

### **Step 3 — Assign Task to Drone**

Dispatcher → API Gateway → Drone Agent:

```
POST /drone/assign-task
```

Drone accepts → changes state `EN_ROUTE_PICKUP`.

---

### **Step 4 — Track Task Progress**

Dispatcher listens to drone events:

* `PICKED_UP`
* `IN_TRANSIT`
* `DELIVERED`

When final event is received → dispatch marks task `COMPLETED`.

---

### **Step 5 — Notify Cardano**

Dispatcher submits final proof → Cardano Notarization:

```
taskId, drone, deliveredAt
```

Blockchain stores delivery metadata immutably.

---

# 🚁 **3. Drone Agent Flow**

The **Drone Agent** simulates movement, battery consumption, and actions.

---

### **Step 1 — Receive Task**

Drone receives:

```json
{
  "taskId": "TASK-1001",
  "pickup": {...},
  "drop": {...}
}
```

It transitions:

```
IDLE → EN_ROUTE_PICKUP
```

---

### **Step 2 — Execute Movement Logic**

Drone periodically updates its location:

1. Move toward pickup
2. Update API Gateway
3. Emit WebSocket updates

---

### **Step 3 — Pickup Event**

Upon reaching pickup:

```
state = PICKED_UP
```

Drone sends event to Dispatcher.

---

### **Step 4 — Deliver Package**

Moves to drop location → triggers:

```
state = DELIVERED
```

Dispatcher marks task completed.

---

### **Step 5 — Battery Check**

After delivery:

* If **battery < 25%** → Drone requests charging:

  ```
  POST /station/request-charge
  ```
* If **charging station assigns slot** → Drone travels to station.

---

### **Step 6 — Charge & Pay Station (Hydra MicroTX)**

Drone pays via Hydra:

```
POST /hydra/pay
amount = 0.2 ADA
```

Charging station acknowledges charge completion.

---

# 🔋 **4. Charging Station Agent Flow**

The **Charging Station Agent** manages battery top-ups and charging queues.

---

### **Step 1 — Receive Charging Request**

Drone → Station:

```
droneId=DRONE-001
```

If free slot available:

```
status = ACCEPTED
```

Else:

```
status = QUEUED
queuePosition = 1
```

---

### **Step 2 — Charge Process**

Simulates slow battery fill:

```
0% → 100%
```

Periodically sends updates.

---

### **Step 3 — Complete Charge**

When done:

```
POST /drone/charge-complete
```

---

### **Step 4 — Request Micro-Payment (Hydra)**

Station asks for fee settlement:

```
from: drone
to: station
amount: 0.2
```

Hydra responds with instant tx.

---

# ⚡ **5. Hydra Micro-Transaction Flow**

Hydra speeds up agent-to-agent payments.

Flow:

```
Drone → API Gateway → Hydra Node
        Body: {from, to, amount}
```

Hydra returns:

```
txId: hydra_tx_932810
```

Dispatcher logs micro-transaction.

---

# 🧾 **6. Cardano Delivery Notarization Flow**

After task completion:

Dispatcher → Cardano:

```
{
  taskId: TASK-1001,
  drone: DRONE-001,
  deliveredAt: timestamp
}
```

Cardano returns:

```
txHash: a1b9c2...
```

Proof of delivery stored permanently.

---

# 🤖 **7. Masumi AI Reasoning Flow**

Masumi is used in three places:

---

### **1. Task Assignment**

“Which drone is optimal?”

---

### **2. Charging Decision**

“Battery is low; route drone to nearest charging station?”

---

### **3. Anomaly Detection**

Masumi analyses telemetry:

* sudden battery drop
* drone idle too long
* long transit paths

Dispatcher alerts frontend via WS or REST.

---

# 🛰 **8. Real-Time Communication Flow**

### **WebSockets:**

* `/ws/drone-stream` → Live GPS
* `/ws/task-events` → Pickup, delivery
* `/ws/charging-stream` → Battery updates

### **REST:**

* All commands
* Payments
* Blockchain submissions

---

# 🏁 **9. Complete Sequence Diagram**

```
User
 ↓ create task
Dispatcher
 ↓ choose drone (Masumi)
Drone Agent
 ↓ pickup → deliver
Charging Station (if needed)
 ↓ hydra payment
Hydra Node
 ↓ submit delivery metadata
Cardano
 ↑ proof (txHash)
Dispatcher → User (Task Completed)
```

---

# ✔ End of Document

