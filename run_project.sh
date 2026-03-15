#!/usr/bin/env bash
set -euo pipefail

HOST="0.0.0.0"
PORT="8000"
URL="http://127.0.0.1:${PORT}"

if command -v xdg-open >/dev/null 2>&1; then
  (sleep 1 && xdg-open "$URL" >/dev/null 2>&1 || true) &
elif command -v open >/dev/null 2>&1; then
  (sleep 1 && open "$URL" >/dev/null 2>&1 || true) &
fi

exec python -m uvicorn main:app --reload --host "$HOST" --port "$PORT"
