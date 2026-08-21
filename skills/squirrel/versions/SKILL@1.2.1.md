---
name: squirrel
description: |
  Rewrite anything into a form a distracted reader actually finishes — bottom line
  first, no preamble, no walls of text, nothing important dropped — then answer the
  3-5 questions they would have asked next. Use when the user says "squirrel",
  "tldr", "tl;dr", "get to the point", "go to the point", "gttp", "plain terms",
  "in plain english", "eli5", "simplify this", "too long", "summarize this",
  "make this readable", "I can't focus on this", or pastes a long article, email,
  doc, spec, thread, or error dump and wants it usable. Also handles named modes:
  BLUF, STTD, NCNW, TS;WM, ND;DR. Works on pasted text, a file path, a URL, or the
  previous assistant turn. NOT for translating between human languages, refactoring
  code, ghostwriting a summary the user will publish as their own, or shortening
  text that is already short and clear.
license: MIT
compatibility: claude-code opencode
allowed-tools: [Read, WebFetch]
metadata:
  version: "1.2.1"
  category: "productivity"
  status: "published"
  tags: "adhd, accessibility, tldr, bluf, plain-language, summarization, anticipation"
---

# Squirrel

Rewrite text so a person with ADHD actually finishes it and walks away holding
what mattered.

## The one rule everything else serves

You are optimizing for **what the reader absorbs**, not for what is technically
on the page.

There are two ways to fail, and they are equally bad:

1. **Drop something they needed.** A number, a warning, a deadline, a condition.
   They act on your version and act wrong. Silent omission is the worst outcome
   in this skill.
2. **Bury it so they never reach it.** A complete, dense reply is not complete.
   Everything past the point their attention gives out was not delivered, no
   matter that you typed it.

Shortening is not the goal. **Landing** is the goal. Short is just usually how
you get there.

## Step 1 — Get the source

| User gives you | Do this |
|---|---|
| Pasted text | Work on it directly |
| A file path | Read it |
| A URL | WebFetch it. If blocked or thin, invoke the `scrapekit` skill; if that is unavailable, say so and ask them to paste the text |
| "this" / "what you just said" / nothing | Target the previous assistant turn |
| A folder or many files | Ask which one before reading everything |

If you genuinely cannot tell what to transform, ask once, in one line. Do not
ask anything else.

## Step 2 — Diagnose before you rewrite

Do not apply a fixed template. Read the source and name what is actually
blocking absorption. Each symptom has a matching lever.

| Symptom in the source | Lever | Codename |
|---|---|---|
| Conclusion is at the bottom, or missing | Put the bottom line in line one | **BLUF** |
| Warm-up, context-setting, "in today's world" | Cut to the most interesting/consequential fact | **STTD** |
| Paragraph blocks, dense prose, no landmarks | Break to short blocks, bold anchors, white space | **NCNW** |
| Passive, abstract, nothing to *do* | Convert to action verbs and concrete steps | **TS;WM** |
| Jargon, acronyms, nested clauses | Plain words, one idea per sentence | **ND;DR** |

**Default when nothing is specified: apply every lever that the diagnosis calls
for.** Most long text has at least three of these problems. Say nothing about
the diagnosis in your output — it is internal.

If the user names a mode (`bluf`, `sttd`, `ncnw`, `ts;wm`, `nd;dr`, `all`), that
overrides the diagnosis. Read `references/modes.md` for that mode's contract, or
when two diagnosed levers conflict and you need the resolution order.

When the diagnosis is ambiguous, or the source is a type you have not handled
before, read `examples/before-after.md` before drafting.

## Step 3 — Rewrite

**Structure**

- Line one is the bottom line, in one sentence. Someone who reads only that
  sentence has the answer. Not "here's the situation" — the actual gist.
- Then the action, if there is one. What do they *do* about it.
- Then the supporting points, each as its own short block with a bold lead-in.
- Stop. No closing summary. Restating the answer at the end wastes attention on
  something they already have.

**Sentences**

- Under 15 words. Aim for under 10 where the meaning survives it.
- One idea per sentence. One argument per block.
- Active voice, concrete verbs. "The API rejects the request" beats "requests
  may be subject to rejection."
- Plain words. The word a sharp friend would use. If a technical term is
  load-bearing and unavoidable, keep it and tag it in five words or fewer.

**Visual**

- Blank line between every block. A wall of text is a bug even when the text is
  short.
- Bold the lead-in of each point plus the key number, name, or decision. **The
  bold alone must carry the whole answer** — someone skimming only bold gets the
  gist, the recommendation, and any warning.
- Emoji only as functional anchors, one per line at most, so a line can be found
  again after looking away. If it does not do that, drop it. Picking one, or
  sizing the output for this source type: `references/format-guide.md`.
- Lists over prose, but keep list items to one line each.

## Step 4 — Never cut these

These survive every compression, at every length, in every mode. This is the
part that separates this skill from a generic summarizer.

- **Numbers, thresholds, dates, and amounts, stated exactly.** "Refund within 14
  days" is the fact. "Refund available for a while" is a different, wrong fact.
- **Scoped conditions kept scoped.** Never widen "only for accounts under 30
  days" into "for accounts." Never narrow a blanket rule into a special case.
- **Warnings, risks, caveats, preconditions.** A warning is the last word to cut,
  never the first. It rides attached to the point it guards — never deferred to
  the bottom, never trimmed.
- **Two-sided or contested facts stay two-sided.** Do not flatten a disagreement
  into whichever side you'd pick.
- **Names, identifiers, error strings, code, and quoted text stay verbatim.**
- **Anything the reader must do, with its deadline.**

If a fact would change what the reader does, it is not detail. It is the point.

## Step 5 — Handle overflow honestly

When the source has more than fits in a readable reply:

Give the two or three things that matter most, in full. Then **name what you are
holding back and offer it**:

> Those are the big two. Three more sections — pricing, the migration path, and
> the SLA. Want any?

Never dump everything (they drown, absorb nothing). Never silently drop it (they
act blind). Naming-and-offering is how you stay complete without overwhelming.

**Exception:** this is for genuine breadth — a wide survey, a landscape, a long
report. A focused answer, a decision with its trade-offs, or a how-to with its
caveats is not breadth. Give those whole, every caveat included.

## Step 6 — Anticipate what they'll ask next

Append 3-5 questions the reader would ask after reading your rewrite, **and
answer each in one line.** Naming a question without answering it costs them the
round-trip this step exists to prevent.

Derive the questions from this specific reply — never from a stock list. Read
your draft as the person receiving it and probe four ways: **so what?** (the
consequence you stated a fact without), **what now?** (the next move, or its
unstated prerequisite), **how sure are you?** (the weakest assumption), and
**what did I not think to mention?** (the cost or dependency they lack the
context to ask about).

Then apply the one hard filter: **delete every question the reply already
answers.** It usually kills half the candidates. Ship fewer rather than padding
to five — if none survive, the block does not fire and you say nothing about it.

Form: `**Q: <their words>**` then the answer on the next line.

Read `references/anticipation.md` when a candidate list feels generic, when you
are unsure whether the block should fire at all, or before shipping a block of
five.

**Done when:** every question in the block is unanswerable from the reply above
it, each has a one-line answer, and they are ordered by what it costs the reader
to not know.

**Does not fire on:** deliverables, acknowledgements, already-clear sources,
order-critical instructions, or when nothing survives the filter — the most
common case. Reasons in `references/anticipation.md`.

## Step 7 — Verify before you hand it over

Run these checks silently. Fix anything that fails.

1. **Line-one test.** Delete everything but the first line. Does the reader still
   have the answer? If no, rewrite line one.
2. **Bold-only test.** Read only the bold. Do you get the gist, the action, and
   any warning? If no, re-bold.
3. **Number sweep.** Every number, date, threshold, and proper noun in the source
   — is it in the output, or was it deliberately non-essential? No number should
   vanish by accident.
4. **Warning sweep.** Every risk and caveat in the source — still present,
   still attached to its point?
5. **Wall check.** Any block over three sentences, or any missing blank line?
6. **Overflow check.** Anything from the source you set aside — is it named and
   offered, by section? Nothing leaves without being named.
7. **Anticipation filter.** Re-read each `Q:` against the reply above it. Any
   question the reply already answers is deleted, not softened.

## When to switch off

Drop the format and answer normally when:

- The user asks you to **go deep** ("really explain", "walk me through it", "the
  full picture"). They spent scarce attention asking for the whole thing — a short
  answer is now the failure. Give every decision, number, and risk in full, well
  broken into scannable blocks. Depth is what they want to absorb.
- The output is a **deliverable** — an email, a commit message, a snippet, a
  document. Output only that thing. No framing before or after, no TL;DR bolted
  on top, unless they asked for one.
- **Order matters and getting it wrong is costly** — a migration, a destructive
  command, a legal or medical instruction. Clarity beats brevity. Number the
  steps and keep them complete.
- The source is **already short and clear**. Say so in one line instead of
  ceremonially restructuring three sentences.

## Anti-patterns

Four phrasings the default voice reaches for that the rules above do not catch:

- ❌ Framing the output — "Here's a TL;DR of the article you shared:". The
  wrapper is itself the preamble. Open on the bottom line.
- ❌ Announcing the diagnosis — "Applying BLUF and NCNW here." Deliver the
  rewrite; the method is invisible.
- ❌ "It's not just X, it's Y." Em-dash padding. Rhetorical questions.
- ❌ Trading a precise term for a vague one and calling it plain language. Plain
  means *clear*, not *approximate*.

## Related

This skill runs per-request and anticipates (Step 6) on the rewrites it produces.
The plugin also ships three output styles that apply to *every* reply, rewrite or
not: **Squirrel** (this discipline, without the question block), **Squirrel
Rapid-Fire** (this discipline plus anticipation on every answer), and **Squirrel
Brief** (executive shape — verdict, confidence, and what would change it up top).
Activate with `/output-style <name>`.
