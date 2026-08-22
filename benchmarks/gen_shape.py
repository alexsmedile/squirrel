#!/usr/bin/env python3
"""Generate the shape-metric answers file for one or more style arms.

Shape is the claim this project actually makes, so it is the one that most needs
to be reproducible. The earlier numbers came from an ad-hoc run that could not be
repeated; this script exists so a figure in the README can be re-derived.

  python3 gen_shape.py out.jsonl none ../output-styles/squirrel.md ...

Arm one is the `default` column, every later arm is written as its own file.
Multiple generations per question (BENCH_N, default 3) because a single
generation per cell is noise, not a measurement.
"""
import concurrent.futures as cf
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, os.environ.get("BENCH_ADAPTER", str(HERE)))
import adapters

N = int(os.environ.get("BENCH_N", "3"))
Q = HERE / "questions-visual.jsonl"   # general-purpose asks; nothing visual-specific


def main():
    out_path, arms = sys.argv[1], sys.argv[2:]
    qs = [json.loads(l) for l in open(Q) if l.strip()]
    bodies = {a: (open(a).read() if a != "none" else None) for a in arms}

    jobs = [(a, q["id"], q["q"], k) for a in arms for q in qs for k in range(N)]
    res = {}

    def run(j):
        a, qid, text, k = j
        return (a, qid), adapters.generate(text, bodies[a])

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for key, txt in ex.map(run, jobs):
            res.setdefault(key, []).append({"text": txt})

    base = arms[0]
    for a in arms[1:]:
        p = out_path if len(arms) == 2 else f"{out_path.rsplit('.',1)[0]}-{pathlib.Path(a).stem}.jsonl"
        with open(p, "w") as f:
            for q in qs:
                f.write(json.dumps({
                    "id": q["id"],
                    "default": res[(base, q["id"])],
                    "styled": res[(a, q["id"])],
                }) + "\n")
        print("wrote", p)


if __name__ == "__main__":
    main()
