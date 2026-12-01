<div align="center">

<img src="docs/assets/squirrel-icon.svg" width="110" alt="">

# Squirrel

**Agent replies you actually finish reading.**

Bottom line first. No preamble, no walls of text — and nothing important dropped
on the way to short.

[![version](https://img.shields.io/badge/version-3.3.0-8B5E34)](CHANGELOG.md)
[![license](https://img.shields.io/badge/license-MIT-8B5E34)](LICENSE)
[![Agent Plugins](https://img.shields.io/badge/Agent_Plugins-1.0.0-8B5E34)](https://agent-plugins.org)
[![runtimes](https://img.shields.io/badge/Claude_Code_·_Codex_·_Antigravity-8B5E34)](#install)

</div>

---

## It is measured, which is the unusual part

Same model, same questions, style off vs on. No LLM judge — every figure is read
off the shape of the text, and reproducible from this repo.

| | no style | caveman | built-in Concise | attention-span | **Squirrel** |
|---|---|---|---|---|---|
| words before the point | 67.7 | 50.0 | 44.2 | 0 | **0** |
| answer in the first line | 0% | 13% | 0% | 100% | **100%** |
| longest prose wall | 41.4 | 17.2 | 48.3 | 29.3 | **15.2** |
| mean sentence (words) | 18.9 | **6.9** | — | 17.2 | 9.4 |
| sentences over 15 words | 48% | **3%** | — | 66% | 21% |
| chars vs unstyled | — | **−58%** | −6% | −8% | −45% |
| load-bearing facts kept | 12/12 | 11/12 | 12/12 | 12/12 | **12/12** |

The no-style, caveman and Squirrel columns are one run at **n=30** (10 questions ×
3 generations, `claude-sonnet-5`). Concise and attention-span are older
single-generation runs and are not directly comparable on the rows where the
larger run moved — they are kept for the shape claim, which is a 0%/100% split
no plausible n closes.

**caveman wins on raw compression and loses the reader anyway.** 58% shorter, but
50 words before the point and the answer reaches the first line 13% of the time.
It compresses words; it does not reorder for whoever has to act on them.

**Claude Code's built-in Concise style removes narration, not burial.** 44 words
to the point and 0% answer-first — on shape, statistically indistinguishable from
no style at all. It says less. It does not say the important part first.

**attention-span front-loads as well as Squirrel does** — same 0 words to the
point, same 100% answer-first. Squirrel's margin is density: a 15.2-word longest
prose wall against 29.3.

**caveman still writes the shortest sentences** — 6.9 words against Squirrel's
9.4, and 3% over fifteen against 21%. That gap is the one live piece of the
comparison, and it came from a reader saying the replies still read as walls. The
sentence cap closed most of it: 18.9 → 9.4 mean, 48% → 21% long. caveman buys its
remaining margin by not front-loading.

> [!NOTE]
> **Fact retention barely separates these.** Every style here keeps 12 of 12
> load-bearing facts; caveman drops one. An earlier draft of this table reported
> a much wider gap — that was a harness bug, not a finding: the prompt used this
> project's own trigger word, which other styles read as an instruction to *save*
> the text rather than rewrite it. Fixed, re-run, and reported as measured.
>
> Small n throughout (3–24 questions, one generation each). Directional, not
> publication numbers. Method and raw data in [`benchmarks/`](benchmarks/).

## The problem it is actually solving

Attention is a budget and it runs out mid-reply. Whatever pulls you away — the
squirrel — arrives without warning, and **everything below where you stopped was
never delivered**, however carefully it was typed.

That failure has two doors, and most tools only shut one:

| | What happens | Who fails at it |
|---|---|---|
| **Dropped** | A number, a deadline, a scope, a warning is gone. You act on the summary and act wrong | compressors that optimise for shorter |
| **Buried** | It was written, but four paragraphs below where your attention gave out | everything that "answers thoroughly" |

Squirrel's rule: **order by what it costs you not to know**, and let numbers,
scoped conditions and warnings survive every compression at every length.

---

## Right for you if

- You have **ADHD**, or anything else that makes a wall of text a wall you bounce off
- You have read the same paragraph three times and retained none of it
- Your agent answers correctly and you still cannot find the answer
- You paste long threads, specs, or error dumps and want the part that matters
- You want the caveat **before** you run the migration, not in the last line

**Not for you if** you want maximum token compression regardless of what gets
lost (use `caveman`), or you are reading for pleasure rather than to act.

---

## Before / after

```text
User:  we shortened the refund window. customers used to have 30 days from
       purchase; that is now 14. applies only to orders placed after 1 March —
       earlier ones keep the old window. support has been briefed. one caveat:
       the automated refund tool has not been updated, so any refund requested
       between day 14 and day 30 on a pre-March order must be processed
       manually or it will be rejected in error.

Squirrel:
       **Refund window cut from 30 days to 14, but only for orders placed after 1 March.**

       **Pre-March orders keep 30 days.** Post-March orders get 14.

       ⚠️ **Automated tool isn't updated** — a pre-March refund requested on day 14–30 will be auto-rejected wrongly. Process those manually.

       Support already briefed.
```

Every number, both scopes, and the warning survive. The warning is *above* the
detail, not below it.

---

## Install

**Claude Code**
```
/plugin marketplace add alexsmedile/squirrel
/plugin install squirrel@squirrel
```

**Codex**
```
npx codex-marketplace add alexsmedile/squirrel --plugin
```

**Antigravity** — no marketplace; clone or symlink into a scan directory.
```
git clone https://github.com/alexsmedile/squirrel .agents/plugins/squirrel
```

**Skills only** (Vercel CLI — installs `skills/`, not the command or the styles)
```
npx skills add alexsmedile/squirrel
```

> [!IMPORTANT]
> **Output styles are a Claude Code surface** and do not travel with the plugin
> standard. After installing, link them yourself:
> ```
> ln -s "$PWD/output-styles"/squirrel*.md ~/.claude/output-styles/
> ```

---

## Two surfaces

**The styles change every reply.** Set one and forget it — this is the daily
driver.

**The skill changes one thing on demand.** Point it at a paste, a file, or a URL.

```
/output-style Squirrel          # every reply, from now on
squirrel this                   # just this thread
/squirrel https://…/long-post   # just that page
```

### Five styles, one per thing you are doing

| Style | For | What changes |
|---|---|---|
| **Squirrel** | answering | Bottom line first, bold-led blocks. The default |
| **Squirrel Brief** | deciding, reviewing | Verdict · confidence · what would change it |
| **Squirrel Savage** | maximum density | Telegraphic, whole topics cut — over a floor that numbers, scopes and warnings never cross |
| **Squirrel Run** | multi-step work | One step at a time, state re-anchored, order never clipped |
| **Squirrel Learn** | understanding something | Model first, detail hung on it. The one style where longer can be right |

Each falls back to a plain answer when the turn is not its kind of turn — Brief
does not manufacture a verdict for a how-to question, Learn does not teach a
lookup.

| style | chars | words to point | answer first | prose wall | n |
|---|---|---|---|---|---|
| Squirrel | 997 | 0 | 100% | 15.2 | 30 |
| Squirrel Savage | **846** | 0 | 100% | **13.2** | 30 |
| Squirrel Brief | 1220 | 0 | 100% | 24.8 | 4 |
| Squirrel Run | 1011 | 0 | 100% | 30.2 | 4 |
| Squirrel Learn | 1355 | 15.3 | 83% | 30.0 | 4 |

Savage measured worse than core Squirrel on every row until v3.2.0 — its
brevity-off table fired on "why" and "explain", and its sentence cap sat too low
on the page to bind. Both fixed; the workings are in
[`benchmarks/`](benchmarks/). The bottom three rows are older single-generation
runs and have not been re-measured at n=30.

### The skill diagnoses, or you name the mode

| Mode | Fixes | Lever |
|---|---|---|
| **BLUF** | Conclusion buried at the bottom | Verdict in line one |
| **STTD** | Boring warm-up | Open on the most consequential fact |
| **NCNW** | Visual overwhelm | Short blocks, bold anchors, white space |
| **TS;WM** | Passive, nothing to do | Action verbs, concrete steps |
| **ND;DR** | Jargon, nested clauses | Plain words, one idea per sentence |
| **SHOW** | A shape flattened into prose | Table, tree, bars, checklist |
| **DENSE** | Ideas, plans or solutions hard to evaluate | Decision brief, evidence, trade-offs, diagrams |
| **ASK** | The obvious next question unanswered | Up to 3 follow-ups, answered |
| **ALL** | Default | Every lever the source actually needs |

```
/squirrel bluf <paste>      # force verdict-first
/squirrel show <paste>      # force the table
```

### Review a plan at higher density

`/squirrel dense <plan, file, or previous turn>` produces a one-page decision
brief: recommendation, grouped reasons and evidence, trade-offs, risks, and the
next decision. Use `/squirrel dense show <plan>` to emphasize useful diagrams.
Natural requests such as “densify this plan” or “high-density review” also work.

Density means useful understanding per minute. Complete reasoning stays intact;
missing evidence stays visible. Formats include an executive brief, a narrative
memo, an RFC with appendices, or assertion-evidence slides when requested.
Diagrams and comparison tables replace explanations where they help. DENSE is
opt-in; ordinary summaries and the five output styles keep their existing roles.

---

## What always survives

The compression has a floor. This is the part `caveman` fails and the reason the
fact-retention benchmark exists:

| Always kept | Because |
|---|---|
| numbers, dates, thresholds, durations | "14 days" ≠ "a couple of weeks" |
| the scope on a rule — "only X", "after Y" | a scoped fact stripped of its scope is a *wrong* fact, not a short one |
| warnings, risks, preconditions | last thing cut, never the first |
| order, when order is load-bearing | "then" is one word and carries the migration |
| names, IDs, error strings, code | verbatim, never paraphrased |
| contested facts | reported two-sided, not resolved by picking |

Too much to fit? The top two go in full, then it **names what it is holding and
offers it**. Never dumped, never silently dropped.

---

## Anticipation

When the reply is a compression or a decision, `ASK` answers up to three
questions you were about to type. **Off by default** — silent on ordinary
conversation, on deliverables, and on anything the reply already answered.

Derived from *that* reply, never a stock list. Four probes: **so what?** ·
**what now?** · **how sure are you?** · **what did I not think to mention?**

Then one hard filter: **delete every question the reply already answered.** It
kills about half, which is correct — ship one rather than padding to three.

---

## Benchmarks

Four deterministic suites, no LLM judge, all reproducible:

| Suite | Asks |
|---|---|
| [`shape.py`](benchmarks/shape.py) | How far do you read before the point lands? |
| [`facts.py`](benchmarks/facts.py) | Did every number, scope and warning survive? |
| [`visual.py`](benchmarks/visual.py) | Does it draw a table when the content has a shape — and *not* when it doesn't? |
| [`decisions.py`](benchmarks/decisions.py) | Does Brief actually produce a verdict and a confidence? |

**A markdown table is not a wall.** `prose_wall_words` excludes tables, fenced
code and lists — an earlier version of the metric counted them as unbroken
prose, and so punished exactly the structure these styles exist to produce.

Full method, per-suite results and the commands: [`benchmarks/README.md`](benchmarks/README.md).

---

## Credits

Independent work. Two projects were inspirations along the way:
[attention-span](https://github.com/alexgreensh/attention-span) for taking
attention seriously as a design constraint, and `caveman` for showing how far
instruction prose can compress. Squirrel shares neither their text nor their
architecture — the skill layer, the mode system and the anticipation block are
its own. The five acronym modes are community shorthand.

Named for the thing that interrupts you mid-sentence.

MIT.
