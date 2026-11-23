#!/usr/bin/env bash
# capreg-guard — eventd interval watch for capreg-serve (GAP-BOOT-001 supervision).
# Exit 0 = serve healthy (no event). Exit 2 = serve was dead and serve-restart.sh
# recovered it (eventd emits capreg.recovered). Exit 3 = recovery failed.
# Never restarts a healthy serve: health is a live /health query over the socket,
# not just the socket file existing (a stale socket file from Oct 26 fooled curl).
set -u
SOCK="$HOME/workspace/capability-registry/capreg.sock"
if [ -S "$SOCK" ] && curl -s --unix-socket "$SOCK" http://localhost/health 2>/dev/null | grep -q '"ok":true'; then
  exit 0
fi
echo "capreg-guard: serve unhealthy, running serve-restart.sh" >&2
if bash "$HOME/workspace/capability-registry/serve-restart.sh" >/dev/null 2>&1; then
  echo "capreg-guard: recovered" >&2
  exit 2
fi
echo "capreg-guard: recovery FAILED" >&2
exit 3
