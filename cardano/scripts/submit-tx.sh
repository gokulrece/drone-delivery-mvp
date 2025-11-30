#!/bin/bash
set -e

TX=signed-tx.json

if [ ! -f "$TX" ]; then
  echo "Signed transaction not found!"
  exit 1
fi

echo "[MOCK] Submitting transaction to Cardano preprod..."
sleep 1
echo "[MOCK] Tx accepted (simulated TX hash):"
echo "mock_tx_$(date +%s)"
