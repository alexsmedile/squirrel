#!/usr/bin/env python3
import json, os, sys, concurrent.futures as cf
H = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "..", "attention-span", "benchmarks", "harness"))
sys.path.insert(0, H); import adapters
Q = "/Users/alex/vault/data/skills_db/squirrel/benchmarks/questions-facts.jsonl"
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
