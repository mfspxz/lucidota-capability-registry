#!/bin/bash
# capreg-serve restart — TESTED manual recovery path for GAP-BOOT-001.
# Usage: ./serve-restart.sh
# Stops any running serve, starts a fresh detached instance with the
# registry store + socket env, waits for the socket, and verifies /health.
# Exit 0 = server live and answering; nonzero = recovery FAILED, see output.
# This is the manual path. Automatic supervision (an eventd watch that
# wakes an agent to run this script when the socket goes dead) is NOT
# yet wired — that activation is the remaining GAP-BOOT-001 piece.
set -u
cd "$(dirname "$0")"
export CAPREG_STORE="$PWD/registry.jsonl"
export CAPREG_SOCK="$PWD/capreg.sock"
pkill -x serve 2>/dev/null
sleep 1
setsid nohup ./target/debug/serve > serve.log 2>&1 < /dev/null &
for i in $(seq 1 15); do
  if [ -S "$CAPREG_SOCK" ] && curl -s --unix-socket "$CAPREG_SOCK" http://localhost/health | grep -q '"ok":true'; then
    echo "capreg-serve LIVE sock=$CAPREG_SOCK"
    exit 0
  fi
  sleep 1
done
echo "capreg-serve RECOVERY FAILED — see serve.log"
exit 1
