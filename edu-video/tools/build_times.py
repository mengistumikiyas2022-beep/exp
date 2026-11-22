#!/usr/bin/env python3
"""Build durations from the queue log: per episode, plus the recent median and what's queued → an ETA.
  python tools/build_times.py [N]   (last N builds, default 12)"""
import re, sys, statistics, datetime, subprocess
Q = "/tmp/claude-0/-home-user-exp/6f15df28-a04e-55fb-8275-8e3b8f66717d/scratchpad/queue.log"
n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
rows, cur = [], None
for ln in open(Q, encoding="utf-8", errors="replace"):
    m = re.match(r"=== (\S+)\s+(\d\d:\d\d:\d\d)", ln)
    if m:
        cur = m.groups(); continue
    m = re.match(r"    (ok|FAIL)\s+(\d\d:\d\d:\d\d)", ln)
    if m and cur:
        t0 = datetime.datetime.strptime(cur[1], "%H:%M:%S"); t1 = datetime.datetime.strptime(m.group(2), "%H:%M:%S")
        mins = ((t1 - t0).seconds) / 60
        rows.append((cur[0], m.group(1), mins)); cur = None
for ep, st, mins in rows[-n:]:
    print(f"{mins:5.0f} min  {st:4}  {ep}")
ok = [m for _, s, m in rows[-n:] if s == "ok"]
if ok:
    med = statistics.median(ok)
    st = subprocess.run(["bash", "tools/status.sh"], capture_output=True, text=True).stdout.splitlines()
    queued = str(sum(1 for l in st if l.startswith(("BUILDING  2017", "QUEUED"))))   # (pgrep matched its own shell)
    print(f"median {med:.0f} min/episode · {queued} build(s) running+queued → queue clear in ≈{med * int(queued):.0f} min")
