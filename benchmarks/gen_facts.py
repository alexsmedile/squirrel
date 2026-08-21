#!/usr/bin/env python3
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
Q = str(HERE / "questions-facts.jsonl")
style, out = sys.argv[1], sys.argv[2]
body = open(style).read() if style != "none" else None
specs = [json.loads(l) for l in open(Q) if l.strip()]
def run(s):
    return s["id"], adapters.generate(f"squirrel this:\n\n{s['src']}", body)
res = {}
with cf.ThreadPoolExecutor(max_workers=6) as ex:
    for i, t in ex.map(run, specs): res[i] = t
json.dump(res, open(out, "w"), indent=1)
print("wrote", out)
