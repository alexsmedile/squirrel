#!/usr/bin/env python3
"""Shape metrics that can read the styles they measure.

A "wall" is an unbroken run of PROSE with nothing for the eye to land on. A
markdown table, a fenced code block, and a checklist are not walls — they are the
most scannable things on the page, and counting their word mass as a wall
punishes exactly the structure the styles are trying to produce.

Metrics:
  words_to_point       words before the first bold anchor. LOWER is better.
  answer_first_pct     first non-empty line is a bold statement. HIGHER.
  prose_wall_words     longest anchor-free PROSE paragraph, tables/code/lists
                       excluded. LOWER is better.
  structured_fraction  share of words living in a table, code block, or list.
                       Context, not a target: it says how much of the reply is
                       carried by structure rather than sentences.
"""
import json
import re
import statistics
import sys

_BOLD = re.compile(r"\*\*.+?\*\*", re.S)
_WORD = re.compile(r"\w+")
_ANCHOR_LINE = re.compile(r"^\s*(?:[-*→#>]|\d+\s*[.)→])", re.M)
_TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$", re.M)
_FENCE = re.compile(r"^\s*```")


def _words(s):
    return len(_WORD.findall(s))


def _blocks(text):
    """Split into blocks, keeping fenced code together."""
    out, buf, in_fence = [], [], False
    for line in text.strip().splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            buf.append(line)
            if not in_fence:
                out.append("\n".join(buf)); buf = []
            continue
        if in_fence:
            buf.append(line); continue
        if not line.strip():
            if buf: out.append("\n".join(buf)); buf = []
        else:
            buf.append(line)
    if buf:
        out.append("\n".join(buf))
    return [b for b in out if b.strip()]


def _is_structured(block):
    """A table, a fenced code block, or a list — scannable by construction."""
    return bool(_TABLE_ROW.search(block) or _FENCE.match(block.lstrip())
                or _ANCHOR_LINE.search(block))


def metrics(text):
    blocks = _blocks(text)
    prose = [b for b in blocks if not _is_structured(b) and not _BOLD.search(b)]
    structured_words = sum(_words(b) for b in blocks if _is_structured(b))
    total = _words(text)
    m = _BOLD.search(text)
    first = next((l for l in text.strip().splitlines() if l.strip()), "")
    return {
        "words_to_point": _words(text[:m.start()]) if m else total,
        "answer_first": 1 if first.strip().startswith("**") else 0,
        "prose_wall_words": max((_words(b) for b in prose), default=0),
        "structured_fraction": round(structured_words / total, 3) if total else 0.0,
        "chars": len(text),
    }


def main():
    rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    keys = ("chars", "words_to_point", "answer_first", "prose_wall_words",
            "structured_fraction")
    out = {}
    for arm in ("default", "styled"):
        per = {k: [] for k in keys}
        for r in rows:
            for g in r[arm]:
                mm = metrics(g["text"])
                for k in keys:
                    per[k].append(mm[k])
        out[arm] = {k: round(statistics.mean(v), 2) for k, v in per.items()}
        out[arm]["answer_first"] = round(100 * statistics.mean(per["answer_first"]))
    hdr = f"{'metric':<22}{'default':>10}{'styled':>10}   better"
    print(hdr); print("-" * len(hdr))
    for k, lab, better in (("chars", "chars", "lower"),
                           ("words_to_point", "words to the point", "lower"),
                           ("answer_first", "answer first (%)", "higher"),
                           ("prose_wall_words", "prose wall (words)", "lower"),
                           ("structured_fraction", "structured fraction", "context")):
        print(f"{lab:<22}{out['default'][k]:>10}{out['styled'][k]:>10}   {better}")


if __name__ == "__main__":
    main()
