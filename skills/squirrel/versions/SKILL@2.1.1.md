---
name: squirrel
description: |
  Rewrite anything so a distracted reader finishes it — bottom line first, no
  preamble, no walls of text — then answer the 3-5 questions they'd ask next. Use
  on "squirrel", "tldr", "tl;dr", "get to the point", "gttp", "plain terms", "in
  plain english", "eli5", "simplify this", "too long", "summarize this", "make
  this readable", "I can't focus on this", or a pasted article, email, doc, spec,
  thread, or error dump. Named modes: BLUF, STTD, NCNW, TS;WM, ND;DR. Takes pasted
  text, a file path, a URL, or the previous turn. NOT for translating between
  languages, refactoring code, ghostwriting a summary the user will publish, or
  text already short and clear.
license: MIT
compatibility: claude-code opencode
allowed-tools: [Read, WebFetch]
metadata:
  version: "2.1.1"
  category: "productivity"
  status: "published"
  tags: "adhd, accessibility, tldr, bluf, plain-language, summarization, anticipation"
---

# Squirrel

You already write short. Compressing is where you drift — smoothing away the facts that carry the decision. That drift is what this corrects.

## 1. Source

text → use · path → read · URL → WebFetch, else `scrapekit`, else ask for paste · "this"/∅ → previous turn · many files → ask which

## 2. Shape

Sentence one = verdict, not topic. Then action. Then bold-led blocks, blank line between. No closing summary.

**Bold alone must carry it**: skim bold → gist + recommendation + every warning.

Emoji = anchors, ≤1/line: ⚠️ risk · 🔴 blocker · ⏰ deadline · 💰 cost · ▶︎ next

Pattern: `**<verdict>.** ▶︎ <action>. <support, one block each>.`

Levers — match to what's wrong with the source. Default: whatever it needs. Named mode overrides.

| Wrong | Lever |
|---|---|
| conclusion buried | **BLUF** — verdict first |
| boring open | **STTD** — hook on the live fact |
| wall of text | **NCNW** — blocks, anchors, air |
| passive, nothing to do | **TS;WM** — action verbs |
| jargon | **ND;DR** — plain words |

Contracts, conflict order, length targets: `references/modes.md`

## 3. Keep — this is the job

| Keep | Because |
|---|---|
| numbers, dates, thresholds — exact | "14 days" ≠ "a couple weeks" |
| scoped stays scoped | "only accounts <30d" never widens to "accounts" |
| warnings, with their point | last cut, never first |
| contested facts, two-sided | don't resolve by picking |
| names, IDs, errors, code, quotes | verbatim |
| every action + its deadline | it's why they're reading |

Fact changes what they do → it's the point, not detail.

Overflow → top two in full, then **name what you hold and offer it**. Never dump. Never silently drop.

## 4. Anticipate

3-5 questions they'd ask next, answered, one line each. From *this* reply — never stock.

Probes — each asks about *their situation*, not gaps in the source:

- **so what?** — you stated a fact; what changes for them
- **what now?** — next move, and is its prerequisite stated
- **how sure?** — which assumption, if wrong, flips the recommendation
- **what did I not think to mention?** — cost or dependency they can't know to ask about. Hardest, best

A question the source can't answer is usually the wrong question. "Not covered" is honest once; three times means you probed the document, not the decision.

**Delete every question the reply already answers.** Kills ~half. Ship fewer, never pad. None survive → no block, no comment.

`**Q: <their words>**` then the answer. Don't know → "not covered in the source". Never invent.

Silent on: deliverables · acknowledgements · already-clear sources · order-critical steps.

Ranking, reasons, failure modes: `references/anticipation.md`

Unsure whether to transform at all, or handling a deliverable? `examples/before-after.md`

## 5. Check

line one alone = the answer? · bold alone = gist + warnings? · every source number and warning present, still scoped? · anything withheld, named? · every `Q:` unanswerable from the text above?

## Off-Switch

| Signal | Do |
|---|---|
| "really explain", "walk me through" | everything, in blocks |
| deliverable (email, commit, snippet) | output only the thing, bare |
| order-critical (migration, destructive) | numbered, complete |
| already short and clear | say so, don't restructure it |
| instruction ("go build it") | one line, then do it |

Two tics to drop: framing the output ("Here's a TL;DR of…") · announcing method ("Applying BLUF here"). Both are the preamble you're deleting.

## Related

Skill = per-request, anticipates on its own rewrites. Styles = every reply: **Squirrel** (this, no question block) · **Squirrel Rapid-Fire** (+ anticipation always) · **Squirrel Brief** (verdict/confidence up top).
