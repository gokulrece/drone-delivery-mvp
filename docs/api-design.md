# 📘 **API Design — Drone Delivery MVP (Masumi + Hydra + Cardano)**

This document defines the REST API endpoints exposed by the **API Gateway**.
All agents (Drone, Dispatcher, Charging Station) interact only through this gateway, creating a clean and unified interface for the frontend and external clients.

---

# 🧩 **1. Overview**

The API Gateway aggregates:

* 🚁 Drone Agent
* 📦 Dispatcher Agent
* 🔋 Charging Station Agent
* ⚡ Hydra Micro-transactions
* 🧾 Cardano On-chain Operations

Every endpoint begins with `/api/v1`.

---

# 🔐 **2. Authentication**

For PoC:
**No authentication** (can be extended with JWT or API Key headers).

---

# 🚀 **3. Endpoints**

---

## **3.1 Drone Agent API**

### **▶ GET /api/v1/drone/status**

Returns current drone telemetry.

**Response**

```json
{
  "id": "DRONE-001",
  "location": { "lat": 12.91, "lng": 77.64 },
  "battery": 87,
  "state": "IDLE"
}
```

---

### **▶ POST /api/v1/drone/assign-task**

Assign a delivery task to the drone.

**Request**

```json
{
  "taskId": "TASK-1001",
  "pickup": { "lat": 12.91, "lng": 77.64 },
  "drop": { "lat": 12.96, "lng": 77.60 }
}
```

**Response**

```json
{ "status": "ACCEPTED", "taskId": "TASK-1001" }
```

---

### **▶ POST /api/v1/drone/update-state**

Drone posts events during task execution.

**Request**

```json
{
  "taskId": "TASK-1001",
  "event": "PICKED_UP"
}
```

**Response**

```json
{ "status": "OK" }
```

---

## **3.2 Dispatcher Agent API**

### **▶ POST /api/v1/dispatcher/create-task**

Creates a new delivery task.

**Request**

```json
{
  "pickup": { "lat": 12.91, "lng": 77.64 },
  "drop": { "lat": 12.96, "lng": 77.60 }
}
```

**Response**

```json
{
  "taskId": "TASK-1001",
  "assignedTo": "DRONE-001",
  "status": "ASSIGNED"
}
```

---

### **▶ GET /api/v1/dispatcher/tasks**

List all tasks.

**Response**

```json
[
  {
    "taskId": "TASK-1001",
    "status": "COMPLETED",
    "drone": "DRONE-001"
  }
]
```

---

## **3.3 Charging Station Agent API**

### **▶ GET /api/v1/station/status**

Shows charging capacity and queue.

**Response**

```json
{
  "stationId": "CS-01",
  "availablePorts": 2,
  "queue": ["DRONE-001"]
}
```

---

### **▶ POST /api/v1/station/request-charge**

Drone requests charging.

**Request**

```json
{ "droneId": "DRONE-001" }
```

**Response**

```json
{ "status": "QUEUED", "queuePosition": 1 }
```

---

# ⚡ **3.4 Hydra Micro-TX API**

Hydra accelerates payments between agents.

### **▶ POST /api/v1/hydra/pay**

Sends a microtransaction between wallets.

**Request**

```json
{
  "from": "drone",
  "to": "station",
  "amount": 0.2
}
```

**Response**

```json
{
  "status": "OK",
  "txId": "hydra_tx_98212"
}
```

---

### **▶ GET /api/v1/hydra/transactions**

List micro-transactions (mock).

---

# 🧾 **3.5 Cardano Blockchain API**

### **▶ POST /api/v1/cardano/notarize-delivery**

Records delivery metadata on chain.

**Request**

```json
{
  "taskId": "TASK-1001",
  "drone": "DRONE-001",
  "deliveredAt": "2025-01-22T14:12:10Z"
}
```

**Response**

```json
{
  "status": "SUBMITTED",
  "txHash": "abc123..."
}
```

---

### **▶ GET /api/v1/cardano/wallet-balance/:walletId**

**Response**

```json
{
  "walletId": "drone",
  "balance": 18.27
}
```

---

# 🛰 **4. WebSocket Streams**

Ideal for the **frontend dashboard**.

### **▶ ws://localhost:8080/ws/drone-stream**

Live drone movement.

### **▶ ws://localhost:8080/ws/task-events**

Task lifecycle updates.

---

# 🧱 **5. Response Format**

Every response is wrapped:

```json
{
  "success": true,
  "data": { ... },
  "error": null
}
```

Errors:

```json
{
  "success": false,
  "data": null,
  "error": {
    "message": "Drone not found",
    "code": 404
  }
}
```

---

# 🔚 End of API Document

