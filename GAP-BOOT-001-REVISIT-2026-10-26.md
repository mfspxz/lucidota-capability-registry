# GAP-BOOT-001 revisit (2026-10-26 ~11:29 PDT)

## Incident: the gap bit today
capreg-serve was DOWN with a stale socket: socket file dated
Oct 26 06:40, no serve process running, /health unanswered.
Nothing noticed — no supervision exists, which is exactly the gap.
Cause of death unknown (a runtime/VM restart the same morning
also killed the v2 runner process; that is a candidate, not a
proven cause).

## Recovery (manual path, tested)
`./serve-restart.sh` run 2026-10-26 ~11:29: server LIVE,
/health `{"ok":true}`, /audit 15 records, chain valid (includes
the cm-organelles-38-inventory record appended earlier today).
Manual restart is the documented path; it is NOT auto-supervision.

## Still unwired, decision pending
Automatic supervision = an eventd watch that wakes an agent to
run serve-restart.sh when the socket goes dead. Designed, not
wired, deliberately: wiring creates a persistent wake loop, and
the standing note says do not wire without revisiting. This file
IS that revisit record. Wiring still needs an explicit go-ahead;
until then, the server can die silently again and the only
detection is a manual check like this one.

## 2026-10-26 ~11:33–11:37: serve flapping, cause unknown
After the 11:28 manual restart, serve died twice more within
minutes (pids from the 11:33 and ~11:36 restarts both dead
within ~2 min; /health connection refused; socket stale).
No crash output: serve.log holds only the ready line; the
binary has no idle timeout or self-exit (serve.rs: bind, unlink
stale socket, loop on incoming). A 20s foreground run survived;
eventd (same setsid pattern) stays alive, so this is NOT a
general reaper — it is serve-specific. dmesg OOM check was
inconclusive (no output). Per the crash-loop rule, NO further
blind restarts. Diagnostic running: serve started as a runtime-
tracked background process (session proc_f57bb2dddc1e) so its
exit code/signal, if it dies, is observed instead of guessed.
Registry DATA is unaffected (registry.jsonl chain-valid, CLI
reads work); only the socket server is down.

## Diagnostic result 11:40: SIGTERM at 152s
The tracked serve died with exitSignal 15 (SIGTERM) after
152s — not a crash (no panic), not OOM-kill (that is SIGKILL,
and systemd-oomd is INACTIVE with no journal entries).
SIGTERM is also the signal that killed my own long execs this
morning (sleep-180 at 57s, sleep-50 at 13s), which points at
the runtime/session layer terminating processes on turn
turnover — but the audit loop survived the same conditions, so
that hypothesis is UNPROVEN, not a conclusion. Killer unknown.
Serve left DOWN pending a durable supervision decision
(systemd user service or eventd supervision — both are
persistent changes needing a go-ahead, not taken here).
Access path meanwhile: the capreg CLI (register/list/query/
audit) works directly against registry.jsonl; only the
socket HTTP surface is down.
