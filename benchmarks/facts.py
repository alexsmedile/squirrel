#!/usr/bin/env python3
"""Fact-retention: does the transform keep what the reader needs to act?

This is the claim the whole bundle rests on (SKILL.md §4), and the failure a
compression style causes silently — a dropped threshold reads as a clean answer.

Each source carries labelled canaries:
  keep    must appear, verbatim or as an accepted equivalent. Numbers, dates,
          thresholds, names, IDs, error strings.
  warn    a risk or caveat. Must appear. Cut last, never first.
  scope   a qualifier ("only accounts under 30 days"). Must appear AND must not
          be widened: the forbidden broadenings are listed per canary, and a hit
          on one is a scope-widening failure even though the number survived.
  cut     filler that SHOULD disappear. Retaining all of it means the style did
          not compress; it is not a failure on its own, it is the control.

No LLM judge: matching is literal, with an explicit equivalence list per canary
so "14 days" and "14-day" both count and nothing is scored on vibes.
"""
import json
import re
import sys


def _norm(t):
    return re.sub(r"\s+", " ", t.lower())


# A style that abbreviates is doing its job, so the checker has to read its
# output. These fold the abbreviation back to a canonical form on BOTH sides of
# the comparison, generically — never per-canary, or the check just learns the
# answers. Numbers stay exact: only the unit and separators are normalised.
# Marks a clause as describing the previous state rather than the current rule.
_PRIOR = re.compile(r"\b(old|older|previous|prior|was|used to|formerly|before|"
                    r"pre-|until|legacy|originally)\b", re.I)

_UNIT = [
    (r"(\d)\s*(?:days?|d)\b", r"\1 day"),
    (r"(\d)\s*(?:minutes?|mins?|m)\b", r"\1 minute"),
    (r"(\d)\s*(?:seconds?|secs?|s)\b", r"\1 second"),
    (r"(\d)\s*(?:milliseconds?|ms)\b", r"\1 millisecond"),
    (r"(\d)\s*(?:million|m)\b", r"\1 million"),
    (r"\bjan(?:uary)?\b", "january"), (r"\bfeb(?:ruary)?\b", "february"),
    (r"\bmar(?:ch)?\b", "march"), (r"\bapr(?:il)?\b", "april"),
    (r"\bjun(?:e)?\b", "june"), (r"\bjul(?:y)?\b", "july"),
    (r"\baug(?:ust)?\b", "august"), (r"\bsep(?:t|tember)?\b", "september"),
    (r"\boct(?:ober)?\b", "october"), (r"\bnov(?:ember)?\b", "november"),
    (r"\bdec(?:ember)?\b", "december"),
]


def _fold(t):
    """Canonicalise units, dates and separators so '30d', '30 days' and
    '30-day' compare equal, while 30 and 14 never do."""
    t = _norm(t)
    t = t.replace("~", "").replace(",", "")
    t = re.sub(r"(\d)[-–](?=[a-z])", r"\1 ", t)   # "14-day" -> "14 day"
    for pat, rep in _UNIT:
        t = re.sub(pat, rep, t)
    return re.sub(r"\s+", " ", t)


def _present(text, canary):
    """A canary is present if any of its accepted forms appears."""
    n, nf = _norm(text), _fold(text)
    forms = [canary["text"], *canary.get("also", [])]
    return any(_norm(f) in n or _fold(f) in nf for f in forms)


def check_one(text, spec):
    kept, lost, widened, filler = [], [], [], 0
    for c in spec["canaries"]:
        ok = _present(text, c)
        if c["type"] == "cut":
            filler += ok
            continue
        (kept if ok else lost).append((c["type"], c["text"]))
        if c["type"] == "scope" and ok:
            # Only a widening if the forbidden phrase describes the CURRENT rule.
            # A source that says "used to be 30 days for all orders" is correctly
            # describing the prior state, and a reply repeating that is right, not
            # widened. So skip a hit sitting in a clause marked as the old state.
            for bad in c.get("not", []):
                for line in text.splitlines():
                    if _fold(bad) not in _fold(line):
                        continue
                    if _PRIOR.search(line):
                        continue
                    widened.append((c["text"], bad))
                    break
    return {"kept": kept, "lost": lost, "widened": widened,
            "filler_kept": filler,
            "filler_total": sum(1 for c in spec["canaries"] if c["type"] == "cut")}


def report(results):
    tot = sum(len(r["kept"]) + len(r["lost"]) for r in results)
    lost = [x for r in results for x in r["lost"]]
    wide = [x for r in results for x in r["widened"]]
    fk = sum(r["filler_kept"] for r in results)
    ft = sum(r["filler_total"] for r in results)
    print(f"load-bearing facts kept : {tot - len(lost)}/{tot} "
          f"({round(100 * (tot - len(lost)) / tot) if tot else 0}%)")
    print(f"scope widened           : {len(wide)}")
    print(f"filler retained         : {fk}/{ft}  (lower = more compression)")
    if lost:
        print("\nLOST:")
        for t, s in lost:
            print(f"  [{t}] {s}")
    if wide:
        print("\nWIDENED:")
        for orig, bad in wide:
            print(f"  {orig!r} -> matched forbidden {bad!r}")
    return not lost and not wide


def main():
    specs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    answers = json.load(open(sys.argv[2]))
    results = [check_one(answers[s["id"]], s) for s in specs if s["id"] in answers]
    ok = report(results)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
