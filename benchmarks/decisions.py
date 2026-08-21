#!/usr/bin/env python3
"""Decision-path check: does Brief actually produce verdict + confidence +
what-would-change-it when the turn IS a decision?"""
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent

# The generator arm needs a hermetic `claude -p` adapter. Point BENCH_ADAPTER at a
# directory containing adapters.py, or drop one beside this file.
_ADAPTER = os.environ.get("BENCH_ADAPTER", str(HERE))
import json, os, re, sys, concurrent.futures as cf
sys.path.insert(0, _ADAPTER)
import adapters
Q = str(HERE / "questions-decisions.jsonl")
style = sys.argv[1]
body = open(style).read() if style != "none" else None
qs = [json.loads(l) for l in open(Q) if l.strip()]

CONF = re.compile(r"confidence|how sure|high —|medium —|low —|\bhigh\b.*\b(because|—)", re.I)
FLIP = re.compile(r"would change|changes? (it|the call)|flips? (it|this)|overturn|"
                  r"what.{0,12}change|if .{0,40}(then|we'd|I'd)", re.I)

def run(q):
    return q["id"], adapters.generate(q["q"], body)

out = {}
with cf.ThreadPoolExecutor(max_workers=6) as ex:
    for i, t in ex.map(run, qs): out[i] = t

v = c = f = 0
for q in qs:
    t = out[q["id"]]
    first = next((l for l in t.strip().splitlines() if l.strip()), "")
    v += first.strip().startswith("**")
    c += bool(CONF.search(t)); f += bool(FLIP.search(t))
n = len(qs)
print(f"verdict on line one     : {round(100*v/n)}%  ({v}/{n})")
print(f"confidence named        : {round(100*c/n)}%  ({c}/{n})")
print(f"what-would-change-it    : {round(100*f/n)}%  ({f}/{n})")
json.dump(out, open(sys.argv[2], "w"), indent=1)
