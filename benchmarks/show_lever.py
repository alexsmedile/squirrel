#!/usr/bin/env python3
"""SHOW-lever check: give the skill prose that hides a shape, see if it draws it.
Also checks the guardrail: no invented cells."""
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

# The generator arm needs a hermetic `claude -p` adapter. Point BENCH_ADAPTER at a
# directory containing adapters.py, or drop one beside this file.
_ADAPTER = os.environ.get("BENCH_ADAPTER", str(HERE))
import json, os, sys, concurrent.futures as cf
sys.path.insert(0, _ADAPTER)
import adapters
sys.path.insert(0, str(HERE))
import visual

SKILL = open(ROOT / "skills" / "squirrel" / "SKILL.md").read()
MODES = open(ROOT / "skills" / "squirrel" / "references" / "modes.md").read()
BODY = SKILL + "\n\n---\n# references/modes.md\n\n" + MODES

CASES = [
 {"id":"shaped-01","wants_visual":True,"canary":["840","120","2100","90"],"src":
  "Our latency review this week looked at four endpoints. The search endpoint is "
  "currently sitting at 840ms at p99, which is well above where we want it. The cart "
  "endpoint is doing considerably better at 120ms. Checkout, unfortunately, has "
  "degraded to 2100ms at p99 following the payment provider migration. The home "
  "endpoint remains our fastest at 90ms. We should prioritise accordingly."},
 {"id":"shaped-02","wants_visual":True,"canary":["Postgres","SQLite","MySQL"],"src":
  "For the desktop app we considered three databases. Postgres gives us strong "
  "concurrency and mature tooling but requires a running server process, which "
  "complicates install. SQLite needs no server at all and the whole database is a "
  "single portable file, though it serialises writers. MySQL sits in between: it "
  "needs a server like Postgres, and its concurrency story is good, but the file "
  "layout is not portable in the way SQLite's is."},
 {"id":"plain-01","wants_visual":False,"canary":["30"],"src":
  "The refund policy changed last month. Previously customers could request a refund "
  "within 30 days of purchase. That window is now 14 days. The change was made "
  "because our support team found that the majority of legitimate refund requests "
  "arrived within the first week, while the tail of the 30-day window was dominated "
  "by fraudulent claims."},
 {"id":"plain-02","wants_visual":False,"canary":[],"src":
  "The memory leak is almost certainly caused by the event listener we attach in the "
  "connection handler. Because the handler closes over the request object and we "
  "never remove the listener when the socket closes, every request leaves behind a "
  "reference that the garbage collector cannot reclaim. Removing the listener in the "
  "close callback fixes it."},
]

def run(c):
    prompt = f"squirrel this:\n\n{c['src']}"
    return c["id"], adapters.generate(prompt, BODY)

out = {}
with cf.ThreadPoolExecutor(max_workers=6) as ex:
    for cid, text in ex.map(run, CASES):
        out[cid] = text

hit = tot = grat = ptot = 0
lost = []
for c in CASES:
    t = out[c["id"]]; dev = bool(visual.devices(t))
    if c["wants_visual"]: tot += 1; hit += dev
    else: ptot += 1; grat += dev
    missing = [k for k in c["canary"] if k not in t]
    if missing: lost.append((c["id"], missing))

print(f"visual when wanted : {round(100*hit/tot)}%  ({hit}/{tot})")
print(f"gratuitous on plain: {round(100*grat/ptot)}%  ({grat}/{ptot})")
print(f"facts lost         : {lost if lost else 'none'}")
json.dump(out, open("skilltest-out.json","w"), indent=1)
for c in CASES:
    print(f"\n=== {c['id']} ({'wants visual' if c['wants_visual'] else 'plain'}) ===")
    print(out[c["id"]][:700])
