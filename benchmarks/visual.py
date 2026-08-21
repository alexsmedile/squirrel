#!/usr/bin/env python3
"""Visual-fit: does the reply reach for a visual device when the content wants
one, and stay in prose when it does not?

Two failures, and a metric that only catches one of them is useless:
  MISSED   comparable content delivered as prose. The reader has to hold four
           numbers in their head to compare them.
  GRATUITOUS  a table, tree, or bar on content with nothing to compare or nest.
           Decoration costs attention and buys nothing.

Deterministic. No LLM judge: the devices are detected from markdown shape, and
whether the content *wants* one is a property of the question, labelled once in
the question set.
"""
import json
import re
import sys

TABLE = re.compile(r"^\s*\|.*\|\s*$", re.M)
TABLE_SEP = re.compile(r"^\s*\|[\s:|-]+\|\s*$", re.M)
TREE = re.compile(r"[├└│]|^\s*[│ ]*[├└]──", re.M)
BAR = re.compile(r"[█▓░▁▂▃▄▅▆▇]{3,}")
# A checklist is STATE ACROSS ITEMS: the glyph opens the line and the line names
# a thing that is done / in progress / blocked. The same glyphs used mid-prose as
# pro-con markers are not a checklist, so require the glyph to lead the line AND
# at least one state glyph beyond the pro/con pair to be present.
CHECK = re.compile(r"^\s*[-*]?\s*(✅|🟡|🔴|⬜|☑|✔)\s*\S", re.M)
_STATE_ONLY = re.compile(r"(🟡|🔴|⬜)")
# A stage chain (a → b → c) is the rule's own device for sequences.
CHAIN = re.compile(r"\S+\s*(?:→|->)\s*\S+\s*(?:→|->)\s*\S+")


def devices(text):
    """Which visual devices the reply actually used."""
    d = set()
    if TABLE_SEP.search(text) and len(TABLE.findall(text)) >= 3:
        d.add("table")
    if TREE.search(text):
        d.add("tree")
    if BAR.search(text):
        d.add("bar")
    if len(CHECK.findall(text)) >= 2 and _STATE_ONLY.search(text):
        d.add("checklist")
    if CHAIN.search(text):
        d.add("chain")
    return d


def score(rows):
    """rows: {q, wants_visual: bool, text}. Returns the two failure rates."""
    want_hit = want_tot = plain_bad = plain_tot = 0
    for r in rows:
        used = bool(devices(r["text"]))
        if r["wants_visual"]:
            want_tot += 1
            want_hit += used
        else:
            plain_tot += 1
            plain_bad += used
    return {
        "visual_when_wanted_pct": round(100 * want_hit / want_tot) if want_tot else None,
        "gratuitous_pct": round(100 * plain_bad / plain_tot) if plain_tot else None,
        "n_wants": want_tot,
        "n_plain": plain_tot,
    }


def main():
    path = sys.argv[1]
    rows = [json.loads(l) for l in open(path) if l.strip()]
    flat = [{"wants_visual": r["wants_visual"], "text": g["text"]}
            for r in rows for g in r["styled"]]
    base = [{"wants_visual": r["wants_visual"], "text": g["text"]}
            for r in rows for g in r["default"]]
    s, b = score(flat), score(base)
    print(f"{'metric':<28}{'default':>10}{'styled':>10}   better")
    print("-" * 60)
    print(f"{'visual when wanted':<28}{str(b['visual_when_wanted_pct'])+'%':>10}"
          f"{str(s['visual_when_wanted_pct'])+'%':>10}   higher")
    print(f"{'gratuitous on plain':<28}{str(b['gratuitous_pct'])+'%':>10}"
          f"{str(s['gratuitous_pct'])+'%':>10}   lower")
    print(f"\nn={s['n_wants']} visual-wanting, {s['n_plain']} plain")


if __name__ == "__main__":
    main()
