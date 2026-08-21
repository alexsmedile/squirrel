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
  mean_sentence_words  average sentence length in prose. LOWER is better.
  long_sentence_pct    share of sentences over 15 words. LOWER is better.
                       A block of three 25-word sentences is still a wall, and
                       every other metric here scores it as clean.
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
_SENT = re.compile(r"[^.!?\n]+[.!?]?")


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


def _sentences(text):
    """Prose sentences only.

    Filtering per BLOCK is not enough: a bold lead-in line followed by a prose
    line is one block, and a bold heading sitting above a code line reads as
    unstructured. Both inflate the average with things nobody reads as a
    sentence. So filter per LINE, then split what remains.
    """
    out = []
    in_fence = False
    for raw in text.splitlines():
        line = raw.strip()
        if _FENCE.match(raw):
            in_fence = not in_fence
            continue
        if in_fence or not line:
            continue
        if _TABLE_ROW.match(raw) or _ANCHOR_LINE.match(raw):
            continue                              # table row, list item, heading
        if line.startswith("**") and line.endswith("**"):
            continue                              # a bold line on its own is a heading
        if line.startswith(("`", "|", ">")):
            continue
        clean = re.sub(r"[*`_#>|]", "", line)
        for m in _SENT.finditer(clean):
            w = _words(m.group())
            if w >= 3:
                out.append(w)
    return out


def metrics(text):
    blocks = _blocks(text)
    prose = [b for b in blocks if not _is_structured(b) and not _BOLD.search(b)]
    structured_words = sum(_words(b) for b in blocks if _is_structured(b))
    total = _words(text)
    m = _BOLD.search(text)
    first = next((l for l in text.strip().splitlines() if l.strip()), "")
    sents = _sentences(text)
    return {
        "mean_sentence_words": round(statistics.mean(sents), 1) if sents else 0,
        "long_sentence_pct": round(100 * sum(1 for x in sents if x > 15) / len(sents)) if sents else 0,
        "words_to_point": _words(text[:m.start()]) if m else total,
        "answer_first": 1 if first.strip().startswith("**") else 0,
        "prose_wall_words": max((_words(b) for b in prose), default=0),
        "structured_fraction": round(structured_words / total, 3) if total else 0.0,
        "chars": len(text),
    }


def main():
    rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    keys = ("chars", "words_to_point", "answer_first", "prose_wall_words",
            "structured_fraction", "mean_sentence_words", "long_sentence_pct")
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
                           ("mean_sentence_words", "mean sentence (words)", "lower"),
                           ("long_sentence_pct", "sentences >15w (%)", "lower"),
                           ("structured_fraction", "structured fraction", "context")):
        print(f"{lab:<22}{out['default'][k]:>10}{out['styled'][k]:>10}   {better}")


if __name__ == "__main__":
    main()
