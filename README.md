# Squirrel

Rewrite anything so a distracted reader actually finishes it — bottom line first,
no preamble, no walls of text, nothing important dropped — then answer the 3-5
questions they would have asked next.

Named for the thing that interrupts you mid-sentence.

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
Or with the native CLI: `codex plugin marketplace add alexsmedile/squirrel`, then
activate from `/plugins`.

**Antigravity** — no marketplace; clone into a scan directory.
```
git clone https://github.com/alexsmedile/squirrel .agents/plugins/squirrel
```

**Skills only** (Vercel CLI — installs `skills/`, not the command or styles)
```
npx skills add alexsmedile/squirrel
```

**Output styles** are a Claude Code surface and do not travel with the plugin
standard. Symlink them yourself:
```
ln -s "$PWD/output-styles"/squirrel*.md ~/.claude/output-styles/
```

## Surfaces

| Surface | Scope | Use when |
|---|---|---|
| **Skill** `squirrel` | Per-request | "tldr this", "get to the point", pasted article, long email |
| **Command** `/squirrel` | Per-request, explicit | You want a mode override: `/squirrel sttd <text>` |
| **Output styles** ×5 | Persistent | You want *every* reply to behave this way |

## Contents

```
squirrel/
├── .claude-plugin/plugin.json
├── commands/           squirrel.md
├── output-styles/
│   ├── squirrel.md              # answer — the default
│   ├── squirrel-brief.md        # decide — verdict, confidence, what flips it
│   ├── squirrel-savage.md       # maximum density — cuts topics, not just words
│   ├── squirrel-run.md          # execute — one step at a time, state anchored
│   └── squirrel-learn.md        # learn — model first, detail hung on it
└── skills/squirrel/
    ├── SKILL.md
    ├── references/
    │   ├── modes.md             # BLUF / STTD / NCNW / TS;WM / ND;DR / SHOW contracts
    │   ├── format-guide.md      # emoji anchors, tables, length targets
    │   └── anticipation.md      # deriving the questions, and the hard filter
    └── examples/before-after.md
```

## The idea

Most summarizers optimize for *shorter*. This one optimizes for **what the reader
absorbs**, which fails in two directions:

- **Dropping something they needed** — a number, a deadline, a warning. They act
  on your version and act wrong.
- **Burying it** — a dense, complete reply is not complete. Everything past the
  point their attention gives out was never delivered.

Numbers, scoped conditions, and warnings survive every compression at every
length. Short is how you usually get there, not the goal itself.

## Anticipation

The rapid-fire idea: after the rewrite, answer the 3-5 questions the reader was
about to ask — saving the round-trip.

The questions are **derived, never picked from a list.** Four probes: *so what?*
(the consequence), *what now?* (the next move), *how sure are you?* (the weakest
assumption), *what did I not think to mention?* (the blind spot).

Then one hard filter: **delete every question the reply already answers.** It
kills about half, which is correct. Ship fewer rather than padding to five.

## Modes

The skill **diagnoses** which lever the source needs. Override by name.

| Mode | Fixes | Lever |
|---|---|---|
| **BLUF** | Conclusion buried at the bottom | Verdict in line one |
| **STTD** | Boring warm-up | Open on the most consequential fact |
| **NCNW** | Visual overwhelm | Short blocks, bold anchors, white space |
| **TS;WM** | Passive, nothing to do | Action verbs, concrete steps |
| **ND;DR** | Jargon, nested clauses | Plain words, one idea per sentence |
| **ALL** | Default | Every lever the source actually needs |

## Usage

```
squirrel this
get to the point
/squirrel https://example.com/long-article
/squirrel bluf <paste>
tldr what you just said

/output-style Squirrel          # answer
/output-style Squirrel Brief    # decide
/output-style Squirrel Savage   # maximum density
/output-style Squirrel Run      # multi-step execution
/output-style Squirrel Learn    # understand something you'll need again
```

Off: `/output-style default`, or "stop squirrel".

## Which style

One per thing you are doing. They do not overlap, and each one falls back to a
plain answer when the turn is not its kind of turn.

| Style | For | Shape |
|---|---|---|
| **Squirrel** | answering | Bottom line first, bold-led blocks. The default |
| **Squirrel Brief** | deciding, reviewing | Verdict, confidence, what would change it |
| **Squirrel Savage** | maximum density | Telegraphic, and whole topics cut — over a floor that numbers, scopes and warnings never cross |
| **Squirrel Run** | multi-step work | One step at a time, state re-anchored, order never clipped |
| **Squirrel Learn** | understanding something | Model first, detail hung on it. The one style where longer can be right |

Anticipation — the 3-5 questions you were about to ask, answered — is a skill
mode now (`/squirrel ask`), not a style, so it works on top of any of these.

## Benchmarks

Deterministic, no LLM judge. Method and results in [`benchmarks/`](benchmarks/).

| | Squirrel | attention-kind | built-in Concise | caveman |
|---|---|---|---|---|
| chars vs unstyled | **−20%** | −13% | −11% | −33% |
| words to the point | **0** | 0 | 44.2 | 31.7 |
| answer in first line | **100%** | 100% | 0% | 0% |
| longest wall (words) | **11.3** | 29.3 | 47 | 28.3 |
| load-bearing facts kept | **12/12** | — | — | 6/12 |

Small n throughout (6-24 questions, one generation). Directional, not
publication numbers — every figure is reproducible from this repo.

## Credits

Independent work. Two projects were inspirations along the way:
[attention-span](https://github.com/alexgreensh/attention-span) for taking
attention seriously as a design constraint, and `caveman` for showing how far
instruction prose can compress. Squirrel shares neither their text nor their
architecture — the skill layer, the mode system, and the anticipation block are
its own. The five acronym modes are community shorthand.

MIT.
