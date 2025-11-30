#!/bin/bash
set -e

FROM=$1
TO=$2
AMOUNT=$3
OUT=unsigned-tx.json

if [[ -z "$FROM" || -z "$TO" || -z "$AMOUNT" ]]; then
  echo "Usage: ./build-tx.sh <from-addr> <to-addr> <amount>"
  exit 1
fi

echo "{
  \"type\": \"TxUnsignedMock\",
  \"from\": \"$FROM\",
  \"to\": \"$TO\",
  \"amount_lovelace\": $AMOUNT,
  \"timestamp\": \"$(date -Iseconds)\"
}" > $OUT

echo "[MOCK] Transaction built → $OUT"
