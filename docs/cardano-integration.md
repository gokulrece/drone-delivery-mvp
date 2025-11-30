# 🧾 **Cardano Integration – Drone Delivery MVP**

This document explains how **Cardano blockchain** is integrated into the Drone Delivery MVP for **final delivery notarization** and **proof-of-task settlement**.

The integration works alongside **Hydra (L2 micro-transactions)** and **Masumi AI**.

---

# 🧩 **1. Purpose of Cardano Integration**

Cardano is used for:

1. **Notarization of completed deliveries** – immutably record `taskId`, `droneId`, `deliveredAt`.
2. **Auditable transaction history** – blockchain acts as a permanent ledger.
3. **Future settlements / L2 reconciliation** – Hydra micro-transactions can be settled on-chain.

Hydra handles fast, operational payments; Cardano handles **official on-chain proof**.

---

# 🛰 **2. Architecture Overview**

```
DRONE / DISPATCHER
      ↓
API GATEWAY
      ↓
CARDANO CLIENT (CLI / SDK)
      ↓
CARDANO TESTNET / PREPROD
```

Components:

| Component      | Role                                             |
| -------------- | ------------------------------------------------ |
| `cardano-node` | Local node / testnet node                        |
| `cardano-cli`  | Build, sign, submit transactions                 |
| `wallets/`     | Drone, Dispatcher, Station wallets               |
| `metadata/`    | JSON metadata for notarization                   |
| `scripts/`     | Bash scripts for building/signing/submitting TXs |

---

# 🔥 **3. Workflow: Delivery Notarization**

### **Step 1 — Task Completion**

* Drone completes delivery.
* Dispatcher receives event:

```json
{
  "taskId": "TASK-1001",
  "drone": "DRONE-001",
  "deliveredAt": "2025-11-30T14:12:10Z"
}
```

---

### **Step 2 — Generate Metadata**

* Gateway creates metadata JSON:

```json
{
  "taskId": "TASK-1001",
  "drone": "DRONE-001",
  "deliveredAt": "2025-11-30T14:12:10Z",
  "status": "COMPLETED"
}
```

* Saved as `metadata/delivery_digest.json`

---

### **Step 3 — Build Transaction**

```bash
cardano-cli transaction build \
 --tx-in <TX_IN> \
 --tx-out <receiver_address>+2000000 \
 --metadata-json-file metadata/delivery_digest.json \
 --out-file scripts/delivery_tx.body \
 --testnet-magic 42
```

* `<TX_IN>` = UTxO from drone or dispatcher wallet
* Amount includes minimum ADA + optional fee

---

### **Step 4 — Sign Transaction**

```bash
cardano-cli transaction sign \
 --tx-body-file scripts/delivery_tx.body \
 --signing-key-file wallets/dispatcher.skey \
 --testnet-magic 42 \
 --out-file scripts/delivery_tx.signed
```

---

### **Step 5 — Submit Transaction**

```bash
cardano-cli transaction submit \
 --tx-file scripts/delivery_tx.signed \
 --testnet-magic 42
```

* Returns `txHash`
* Store `txHash` in Dispatcher DB / frontend dashboard

---

### **Step 6 — Confirm On-chain**

Query transaction:

```bash
cardano-cli query tx --tx-id <txHash> --testnet-magic 42
```

Once confirmed, delivery is **immortalized on Cardano**.

---

# ⚡ **4. Wallet Setup**

* **Drone Wallet** → Sends small amounts / L2 deposits
* **Dispatcher Wallet** → Signs notarization transactions
* **Station Wallet** → For future fees / settlement

Wallet files:

```
wallets/drone.addr
wallets/drone.skey
wallets/dispatcher.addr
wallets/dispatcher.skey
wallets/station.addr
wallets/station.skey
```

---

# 🔗 **5. Scripts Overview**

| Script         | Purpose                                   |
| -------------- | ----------------------------------------- |
| `build-tx.sh`  | Build a transaction with metadata         |
| `sign-tx.sh`   | Sign the transaction                      |
| `submit-tx.sh` | Submit the transaction to Cardano testnet |

---

# 🔄 **6. Integration with API Gateway**

* Dispatcher → API Gateway → Cardano Client → Submit TX
* Returns:

```json
{
  "status": "SUBMITTED",
  "txHash": "abc123..."
}
```

* Frontend can poll for **confirmation** → update delivery status

---

# 🏁 **7. E2E Example Flow**

```
1. Drone completes task → triggers event
2. Dispatcher creates JSON metadata
3. API Gateway builds Cardano TX
4. Sign TX using dispatcher wallet
5. Submit TX → receive txHash
6. Update dashboard / frontend
```

---

# ✔ End of Document