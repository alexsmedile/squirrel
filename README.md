# Squirrel

Rewrite anything so a distracted reader actually finishes it — bottom line first,
no preamble, no walls of text, nothing important dropped — then answer the 3-5
questions they would have asked next.

Named for the thing that interrupts you mid-sentence.

## Surfaces

| Surface | Scope | Use when |
|---|---|---|
| **Skill** `squirrel` | Per-request | "tldr this", "get to the point", pasted article, long email |
| **Command** `/squirrel` | Per-request, explicit | You want a mode override: `/squirrel sttd <text>` |
| **Output styles** ×3 | Persistent | You want *every* reply to behave this way |

## Contents

```
squirrel/
├── .claude-plugin/plugin.json
├── commands/           squirrel.md
├── output-styles/
│   ├── squirrel.md              # core — the default
│   ├── squirrel-rapid-fire.md   # core + anticipation block
│   └── squirrel-brief.md        # executive — verdict/confidence up top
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

/output-style Squirrel              # core
/output-style Squirrel Rapid-Fire   # + anticipation on every reply
/output-style Squirrel Brief        # executive shape
```

Off: `/output-style default`, or "stop squirrel".

## Which style

**Squirrel** — the default. Explaining, exploring, working through something.

**Squirrel Rapid-Fire** — when you're moving fast and want the follow-ups
pre-empted. Costs more tokens per reply, saves whole turns.

**Squirrel Brief** — when you're deciding, reviewing, or reporting. Leads with
verdict, confidence, and what would change it. Skip it for exploratory work;
there's no verdict to lead with.

## Not deployed

Source-of-truth only. Nothing symlinked or installed. To activate, choose your
install method (`apm`, `skizl sym`, manual `ln -s`, plugin marketplace).

## Credits

Independent work. Two projects were inspirations along the way:
[attention-span](https://github.com/alexgreensh/attention-span) for taking
attention seriously as a design constraint, and `caveman` for showing how far
instruction prose can compress. Squirrel shares neither their text nor their
architecture — the skill layer, the mode system, and the anticipation block are
its own. The five acronym modes are community shorthand.

MIT.
