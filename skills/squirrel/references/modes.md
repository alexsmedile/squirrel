# Modes

Use this when: choosing or stacking levers on any run, the user named a mode by acronym, or you are sizing output for this kind of source.

Each mode is a **contract**, not a vibe. Contract conflicts with "never drop a warning or a number" → safety wins.

---

## BLUF — Bottom Line Up Front

**Fixes:** conclusion buried; reader must finish to learn whether they care.

- Line one = conclusion + required action. Stands alone
- Everything after is support, most-decision-relevant first
- No lead-up, no "to understand X we first need Y"

```
**Bottom line:** <conclusion, one sentence>
**Do:** <action — omit if none>

**→ <Support 1.>** ...
```

**Fails as:** a line-one describing the topic instead of delivering the verdict. "This document covers the new refund policy" is not a bottom line. "Refunds now stop at 14 days, down from 30" is.

---

## STTD — Skip To The Dopamine

**Fixes:** boring warm-up; reader bounces before the good part.

- Open on the most surprising, consequential, or live fact. The "wait, what?"
- Context comes *after*, only enough to make the opener land
- Never open with background, definitions, history, or "in today's landscape"

```
<hook — the most interesting fact, flat and hard>

**Why it matters:** <one line>
**The rest:** <supporting detail, briefly>
```

**Guardrail:** hook must be **true and proportionate**. Never manufacture drama or cherry-pick a shocking detail that misrepresents the source. Source's most interesting fact is mild → the hook is mild. Clickbait is a lie, and a lie fails the absorption test.

---

## NCNW — No Chaos; No Words

**Fixes:** visual overwhelm. Walls of text, no landmarks.

- ≤3 sentences per block. Blank line between every block
- Bold anchors on every point
- Prose → bullets wherever meaning survives
- Sentences under 10 words where meaning survives

**Shape only, not content.** NCNW alone authorizes no cuts — it reformats. Also need it shorter → stack another mode.

---

## TS;WM — Too Slow; Want Movement

**Fixes:** passive, abstract, nothing to do.

- Every point → action verb or concrete step
- Passive → active. "Approval is required" → "Get sign-off from Dana"
- Abstractions → grounded. "Improve performance" → "Cut the query from 4s to under 1s"
- Numbered steps when sequence matters, and the numbers mean order
- Cut anything that is not a fact, a step, or a consequence

**Guardrail:** never invent an action the source doesn't support. No actionable step in the source → "**No action needed** — this is FYI".

---

## ND;DR — NeuroDivergent; Didn't Read

*Also TL;DR-ADHD. The general-purpose one.*

**Fixes:** jargon, nested clauses, assumed knowledge, corporate or academic register.

- Plain words. What a sharp friend would say out loud
- One idea per sentence. No nested subordinate clauses
- Expand or tag every acronym on first use, ≤5 words
- Precision matters → keep the precise term, then tag it. Never swap specific for vague and call it plain
- Explain in the reader's frame, not the author's

---

## DENSE — High-Density Human Review

**Fixes:** an idea, plan or solution takes too long to evaluate, or brevity hides
its reasoning. Explicit mode; also accepts `density` and `densify`.

Read `density.md` for the decision-brief contract, format selection, diagram
rules and worked example. DENSE selects review depth; BLUF owns the opening and
SHOW selects useful visuals. Connected reasoning overrides NCNW's short-sentence
targets. Fact and scope preservation always wins. ALL does not activate DENSE.

---

## ASK — Answer What They Ask Next

**Fixes:** the reply is correct and complete, and still costs a round-trip because
the obvious next question went unanswered.

Ends the reply with **3-5 questions they'd ask next, answered, one line each**.
SKILL.md §5 carries the probes, the filter, and the form; `references/anticipation.md`
carries ranking and failure modes.

Fires by default on transforms of a source. Suppressed on deliverables,
acknowledgements, already-clear sources, and order-critical steps — see §5.

**As an override:** `show`-style naming makes it explicit — `/squirrel ask <text>`
forces the block on a reply that would otherwise skip it. Never pads: none survive
the filter → no block, no comment about its absence.

---

## SHOW — Draw The Shape

**Fixes:** the source had a structure — a comparison, a hierarchy, a sequence — and
wrote it as prose. The reader has to rebuild it in their head to use it.

- Comparison across shared axes → table, items as rows, axes as columns
- Proportion between numbers → bars, sorted longest first
- Nesting or layout → tree, annotate only the load-bearing lines
- States across items → ✅ 🟡 🔴 ⬜
- Stages → numbered steps, or `a → b → c` inline

The device replaces the prose it came from. After it, only what it cannot carry:
recommendation, caveat, action.

**Terminal-safe:** under 5 rows and 4 columns, no colour, no ASCII art. Too wide →
drop the least decision-relevant column, never a row.

**Guardrail:** every cell comes from the source. Cannot fill one → "not stated", or
drop the column. Never invent a value to complete a row — that is the §4 failure
wearing a table. And a device with nothing to compare or nest is decoration: a
one-row table, a bar of a single number, a tree of a flat list all cost attention
and return nothing. Prose is the default.

**Stacks with everything.** SHOW settles *form*; BLUF still owns line one, and the
verdict goes above the table, never inside it.

---

## ALL — the stacked default

Fires on "tldr", "/squirrel", "plain terms", or no named mode.

Applies BLUF + STTD + NCNW + TS;WM + ND;DR + SHOW + ASK — but **only the levers the source needs**. Already-plain wording doesn't get ND;DR applied performatively.

Conflict order:

1. **Safety** (numbers, warnings, scoped conditions) — always wins
2. **BLUF** — line one is the conclusion, even if STTD wants a hook there
3. **NCNW** — structure, once content is settled
4. **ND;DR / TS;WM** — word-level, applied last

**BLUF vs STTD:** best output makes them one sentence — the most consequential fact usually *is* the bottom line. Genuinely different → BLUF first, hook becomes line two.

---

## Length targets

Targets, not limits. A safety-critical detail overrides them.

| Source | Target |
|---|---|
| Email or message | 3-5 lines |
| Article or blog post | Bottom line + 3-5 points |
| Long report or spec | Bottom line + top 3 + named offer of the rest |
| Error dump or log | Cause, fix, exact error string |
| Meeting notes | Decisions + actions + owner + deadline. Discussion is cuttable |
