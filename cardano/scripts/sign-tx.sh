#!/bin/bash
set -e

TX=unsigned-tx.json
OUT=signed-tx.json

if [ ! -f "$TX" ]; then
  echo "Unsigned transaction not found!"
  exit 1
fi

echo "{
  \"type\": \"TxSignedMock\",
  \"signed_by\": \"$(basename $PWD)\",
  \"payload\": $(cat $TX)
}" > $OUT

echo "[MOCK] Signed → $OUT"
