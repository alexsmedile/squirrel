---
name: tldr-adhd
version: 1.0.0
description: |
  Rewrite any text into ADHD-readable form — bottom line first, no boring preamble,
  no walls of text, nothing important dropped. Use when the user says "tldr",
  "tldr for adhd", "plain terms", "eli5", "simplify this", "too long", "summarize
  this for me", "make this readable", "I can't focus on this", or pastes a long
  article, email, doc, spec, thread, or error dump and wants it usable. Also
  handles named modes: BLUF, STTD, NCNW, TS;WM, ND;DR. Works on pasted text, a
  file path, a URL, or the previous assistant turn.
when_to_use: |
  Any request to compress, simplify, de-jargon, or restructure text for a human
  with limited attention. Not for code refactoring and not for translating between
  human languages.
category: productivity
status: published
tags: [adhd, accessibility, tldr, bluf, plain-language, summarization]
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Glob
  - Grep
  - WebFetch
  - Write
  - AskUserQuestion
---

# TL;DR for ADHD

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
| A URL | WebFetch it; if blocked or thin, invoke the `scrapekit` skill |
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

If the user names a mode (`bluf`, `sttd`, `nc nw`, `ts;wm`, `nd;dr`, `all`),
that overrides the diagnosis. See `references/modes.md` for the exact contract
of each one.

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
- Emoji only as functional anchors — one per line at most, marking structure, not
  decorating. ⚠️ for a risk, 💰 for cost, ⏰ for a deadline. If it does not help
  someone find the line again, drop it.
- Tables only when the data is genuinely tabular. Under 5 rows.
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

## Step 6 — Verify before you hand it over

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

- ❌ Opening with "Here's a TL;DR of the article you shared:" — that is preamble,
  the exact thing this skill deletes. Start with the bottom line.
- ❌ Ending with "In summary..." — they already read it.
- ❌ Emoji as decoration. 🎯✨🚀 on every line is visual noise, which is the
  problem you were hired to fix.
- ❌ Rounding a number to keep a line short.
- ❌ Replacing a precise term with a vague one and calling it plain language.
  Plain means *clear*, not *approximate*.
- ❌ "It's not just X, it's Y." Em-dash padding. Rhetorical questions.
- ❌ Announcing which mode you diagnosed. Just deliver the rewrite.

## Bundled files

- `references/modes.md` — exact contract for BLUF, STTD, NCNW, TS;WM, ND;DR,
  and the stacked ALL mode.
- `references/format-guide.md` — visual grammar: blocks, bold, emoji anchors,
  when a table earns its place.
- `examples/before-after.md` — worked transformations across text types.

## Related

Persistent version of this behavior: the **ADHD Mode** output style shipped in
this plugin (`/output-style ADHD Mode`). The skill is per-request; the output
style makes every reply behave this way.
