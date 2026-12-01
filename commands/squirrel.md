---
description: Rewrite text so a distracted reader finishes it, then answer what they'd ask next. Invoked as /squirrel:squirrel.
argument-hint: "[mode] [text | file | url | nothing]"
allowed-tools: Read, WebFetch
---

# /squirrel

Apply the `squirrel` skill to whatever the user passed.

## Parsing $ARGUMENTS

**First token may be a mode.** If it matches one of `bluf`, `sttd`, `ncnw`,
`nc;nw`, `tswm`, `ts;wm`, `nddr`, `nd;dr`, `show`, `dense`, `density`, `densify`, `ask`, `all` (case-insensitive), treat it as
a mode override. Consume consecutive recognized mode tokens (e.g. `dense show`)
before resolving the remaining source. `density` and `densify` alias DENSE.
Otherwise the whole argument is the source and you auto-diagnose.

**The rest resolves as:**

| Looks like | Do |
|---|---|
| A URL | WebFetch it. If blocked or under ~200 tokens, invoke the `scrapekit` skill. |
| An existing file path | Read it. |
| Empty | Target the **previous assistant turn**. If there is none, ask what to transform, in one line. |
| Anything else | Treat as literal text to transform. |

## Then

Follow `skills/squirrel/SKILL.md` in full: diagnose, rewrite, anticipate, run the
verification sweeps.

**Output the rewrite and nothing else.** No "here's your TL;DR", no note about
which mode you picked, no closing summary.

$ARGUMENTS
