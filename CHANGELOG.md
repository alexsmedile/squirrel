# Changelog

## [Unreleased]

### Added

- DENSE mode for high-density human review of ideas, plans and solutions:
  recommendation-first decision briefs, grouped evidence, trade-offs, risks,
  next actions, and diagrams where relationships benefit from a visual.
- On-demand communication-density reference covering pyramid structure, SCQA,
  one-pagers, narrative memos, assertion-evidence slides, progressive disclosure,
  metric precision and source-grounded visual review.
- Command aliases `dense`, `density`, and `densify`; skill/package version 3.3.0.

## [3.2.0] — 2026-08-22

Includes the 3.1.0 version bump, which was never tagged or released; its
changes are listed here.

### Fixed

- **Squirrel Savage was the loosest style, not the densest.** It measured 1449
  chars, 12.5 mean sentence and a 21.3 prose wall — beaten by core Squirrel on
  every metric it exists to win. Two independent causes. Its brevity-off table
  listed "explain", "why" and "walk me through", which name the shape of an
  answer rather than its length and are precisely the questions Savage is for;
  one reply reached 3873 chars against core Squirrel's 1588 on the same prompt.
  Only an explicit ask for depth now disengages it. Separately its sentence cap
  did not bind: Savage said *under 10 words* and delivered 11.5 while core said
  *under 15* and delivered 9.3, because in core the cap is the headline rule with
  an example under it and in Savage it sat inside a later section. Same
  promotion applied. Savage is now the densest arm: **846** chars, **8.6** mean
  sentence, **12%** over fifteen, **13.2** prose wall
- **The published shape numbers could not be reproduced.** `adapters.py` lived in
  a scratchpad that was wiped, and no shape generator had ever been written, so
  the headline table rested on an ad-hoc run. `benchmarks/adapters.py` and
  `benchmarks/gen_shape.py` are now in the repo, and every shape figure was
  re-derived at n=30 (10 questions x 3 generations) rather than one generation
- Untrack `__pycache__` and add it to `.gitignore`

### Changed

- **Anticipation is off by default.** It was written "3-5 questions" first with
  exceptions after, so it fired on nearly every turn and the filter had to argue
  it down. Now silent unless the reply compressed a source, requires an action,
  is a decision, or hides an expensive dependency — with an explicit silent list
  for conversation, deliverables, and simple factual answers. Max 3, under 12
  words each, separated by a horizontal rule
- Four rules borrowed from `caveman`, which does this job in 216 tokens: **act
  then report, never narrate the plan**; kill hedging; verbs over
  nominalisations; `→` for causality. Abbreviation deliberately not taken — it
  saves two words and costs clarity, and Savage already carries it where it fits
- The sentence cap is now the headline rule in core Squirrel rather than one
  bullet among many; adding the four rules above had diluted it

### Fixed

- **The styles constrained block length but never sentence length.** "Blocks are
  1-3 sentences" permits three 25-word sentences, which is still a wall — and
  every metric in the suite scored it as clean. Reported by a reader, not caught
  by the benchmarks. All five styles now cap sentences (15 words; 10 for Savage)
  with the split heuristic: two clauses joined by "and", "but", "which" or "so
  that" are two sentences. Core Squirrel 18.9 → **9.4** mean words per sentence
  against no style, and 48% → **21%** over 15 words, measured at n=30. An earlier
  single-generation run read 9.9 / 0% and then 12.5 / 25%; both were noise
- `benchmarks/shape.py` gains `mean_sentence_words` and `long_sentence_pct`, the
  axis that was missing. Its sentence parser filters per line rather than per
  block, since a bold lead-in above a prose line is one block and inflated the
  average with headings nobody reads as sentences
- **The fact-retention benchmark was measuring its own prompt.** It asked each
  style to `"squirrel this: …"` — this project's trigger word — which other
  styles read as an instruction to *save* the text. They refused on missing file
  tools and scored near zero for a reason unrelated to retention. caveman was
  reported at 6/12 and attention-span at 4/12; with a neutral, style-agnostic
  prompt both keep 11/12 and 12/12. The published comparison overstated
  Squirrel's advantage and has been corrected everywhere it appeared
- Squirrel Savage was reported as the least scannable style on a 34.5-word wall.
  It was a measurement artifact: the metric counted a markdown table as one
  unbroken anchor-free paragraph, penalising exactly the structure the visual
  rule produces. Savage's real prose wall is 17.0, second best of the five
- Squirrel Run narrated where the other styles structure. Its no-run fallback
  said "bold-led blocks" without carrying the block rules — the same gap Brief
  had. Prose wall 41.0 → 30.2, chars 1246 → 1011, facts still 12/12
- `benchmarks/facts.py` no longer reports a scope widening when the forbidden
  phrase sits in a clause describing the prior state; "used to be 30 days, all
  orders" correctly describes the old rule
- `.agents/plugins/` held a copy of the Claude manifest under the wrong
  filename. Codex reads `marketplace.json` with its own schema, so the entry
  would never have resolved
- `.claude-plugin/marketplace.json` was missing, leaving `/plugin marketplace
  add` nothing to read; the root `plugin.json` lacked `$schema`, so it did not
  identify as an Agent Plugins manifest; `.codex-plugin/plugin.json` lacked the
  required `skills` path

### Added

- `benchmarks/shape.py` — table-aware shape metrics. `prose_wall_words` excludes
  tables, fenced code and lists; `structured_fraction` reports what they carry
- `scripts/hooks/pre-commit` — git-guard, blocking a commit when the version
  strings in the manifests and `SKILL.md` disagree. Activate in a fresh clone
  with `git config core.hooksPath scripts/hooks`
- `hooks/hooks.json` and `hooks/hooks-codex.json` per the plugin spec
- README install section for Claude Code, Codex, Antigravity and `npx skills`,
  noting that the five output styles are a Claude Code surface and do not travel
  with the plugin standard

Install verified against real runtimes rather than by inspection: `agy plugin
validate` processes 1 skill and 1 command, `claude --plugin-dir .` sees the
skill, and `codex plugin marketplace add` registers it.

## 3.0.0 — 2026-08-21

Five styles, one per thing the reader is doing, and the first deterministic
benchmarks in the bundle. Everything below was found or verified by measuring;
three of the four bugs were invisible before there was a metric.

**Styles.** `Squirrel Savage` (maximum density — telegraphic phrasing *and*
ruthless topic selection, over a floor that numbers, scopes and warnings never
cross), `Squirrel Run` (multi-step execution), `Squirrel Learn` (understanding
something you will need again). `Squirrel Rapid-Fire` retired: it was core
Squirrel plus a block the skill already owned.

**Anticipation is a mode, not a style.** `ASK`, forced with `/squirrel ask`, so
it composes with any style instead of duplicating one.

**Visual output.** A shared "show it when showing beats telling" rule in every
style, and a `SHOW` lever in the skill — where it matters most, since the skill
holds the whole source and can see the comparison buried in six paragraphs.

**Benchmarks** (`benchmarks/`, no LLM judge): fact-retention with labelled
canaries, visual-fit scoring both missed and gratuitous devices, and Brief's
decision path.

Fixed by measurement:

- **Brief applied its frame to turns with no decision in them**, coming out 9%
  *longer* than no style at all. Gate promoted above the frame, fallback rules
  inlined rather than referenced. +9% → −8%, answer-first 50% → 100%
- **The styles suppressed tables**: 0% visual on content shaped for it, below
  vanilla Claude's 60%. Now 100%, with 0% gratuitous — and output got *shorter*,
  because devices replace prose instead of decorating it
- **Run buried its line-one outcome** under orientation prose. 0% → 100% answer-first
- **Learn taught how-to questions nobody asked to understand.** +48% → +2% chars

Squirrel leads on shape — 0 words to the point, 100% answer-first, and a 12.3-word
longest prose wall against attention-span's 29.3 — while caveman wins raw
compression at 30% shorter and never front-loads.

*Corrected after release:* this entry originally claimed caveman kept only 6 of
12 load-bearing facts. That was a harness artifact, not a finding — see the
Unreleased entry.

**Also:** `/tldr` and `/gttp` command aliases removed (both remain skill trigger
words); the bundle is a git repo; style openings rewritten in the project's own
framing, with attention-span and caveman credited as inspirations.

## 2.2.0 — 2026-08-18

Fresh review of the minified skill returned **revise** with four blockers — all
architectural, all from compression *moving* material without the pointers
following. None were about terseness.

- **Off-switch promoted to step 2.** It decides whether to transform at all, but
  sat after step 5 — an agent reading top-down would apply bold anchors and emoji
  to an email deliverable before reaching the row forbidding it
- **Conflict order inlined.** `safety > BLUF > NCNW > ND;DR/TS;WM` governs every
  run, but lived in `modes.md` behind a named-mode-only activation rule the
  default path never reached. Widened that rule to fire on any lever stacking
- **Verification now re-scans the source.** "Every number present" was satisfiable
  from memory of the draft — the exact drift the skill exists to catch
- `scrapekit` absence case stated explicitly; named modes folded into the trigger
  run with `ALL` added; duplicated drift sentence cut from `anticipation.md`

## 2.1.1 — 2026-08-18

Fixed the anticipation drift introduced in 2.1.0, and finished the caveman pass.

**The regression:** compressing the probes to bare labels (`so what?` · `what now?`)
dropped the framing anchoring them to the reader's situation. The block started
probing the *document* instead of the *decision* — 3 of 4 questions came back
"not covered in the source". Honest, but tokens spent saying nothing.

**Fix:** one consequence-anchoring clause per probe (~105 tok), plus an explicit
rule: "a question the source can't answer is usually the wrong question. Not
covered is honest once; three times means you probed the document, not the
decision." Verified: **3-of-4 → 1-of-4**, matching the 2.0.0 baseline.

Caveman pass finished on the remaining references:

- `modes.md` 1391 -> 1059 tok — dropped the repeated Fixes/Contract/Output-shape
  scaffolding across five modes; all contracts and both guardrails intact
- `anticipation.md` 642 -> 572 tok, and now documents the drift failure as its
  first failure mode

## 2.1.0 — 2026-08-18

**Caveman pass.** Applied the density method from the user's own `caveman` bundle,
which does the same job in 216 tokens.

What caveman does that this didn't: bare imperatives, zero justification prose. It
never explains *why* fragments are fine — it says "Fragments OK." Also borrowed its
one-line `Pattern:` template and its named exception block.

Styles were where the fat was — they load on **every reply**, permanently:

- core 1052 -> 643 tok (39% off)
- rapid-fire 1427 -> 920 tok
- brief 827 -> 625 tok
- styles total 3306 -> 2188 tok

SKILL.md held at ~1080 tok — already dense from 2.0.0, and the added `Pattern:`
line plus table formatting offset the prose removed. Kept for scannability.

## 2.0.0 — 2026-08-18

**Minified.** Same behavior, 62% less context.

Baseline test first: with no skill loaded at all, "tldr in plain terms for adhd
user" already preserved every load-bearing fact in a trap-laden email — dates,
thresholds, and a scoped "under $500 unaffected". So most of what the skill was
teaching, the model already did. What it *couldn't* do unprompted was fire on its
own and anticipate. Those stay; the tutoring goes.

- SKILL.md 238 -> 112 lines (~2811 -> ~1073 tok on every invocation)
- Package total ~6762 -> ~3629 tok
- Cut Step 3's sentence/visual tutoring — the model already writes short
- Kept the never-cut rules in full: that's the drift compression actually causes
- Prose -> tables for levers, keep-rules, and off-switches
- `format-guide.md` deleted; its one unique part (length targets per source type)
  folded into `modes.md`
- `examples/` cut 5 cases -> 3, keeping only the counterintuitive ones (do
  nothing / deliverable purity / where the number hides)
- All three output styles compressed: core 1496 -> 1052, rapid-fire 1987 -> 1427,
  brief 1069 -> 827 tok. These load on *every* reply, so the rent matters most.

Verified: the minified skill run against the trap email preserved 12th vs 14th,
3 business days, $500, and the scoped exemption — and its anticipation block said
"not covered in the source" rather than inventing an answer.

## 1.2.1 — 2026-08-18

Round-2 reviewer advisories (pass / right-sized, zero blockers).

- Fixed the `Related` section: it pointed readers at Rapid-Fire for a behavior the
  skill already performs. The real split is scope — the skill anticipates on its
  own rewrites, the style anticipates on every reply
- Added an overflow sweep to Step 7, so "name what you withhold" is verified
- Trimmed `anticipation.md` from 100 to 62 lines; it now carries only what
  SKILL.md does not (probe ordering, ranking, wording, non-firing reasons,
  failure modes)
- Cut three restating anti-patterns; kept the four that name specific default
  phrasings the positive rules do not block

## 1.2.0 — 2026-08-18

Renamed to **squirrel**. Added anticipation.

- Bundle, skill, and styles renamed `tldr-adhd` -> `squirrel`
- **New Step 6 — anticipate.** Answers the 3-5 questions the reader would ask
  next, derived from four probes (so what / what now / how sure / blind spot),
  then filtered: every question the reply already answers is deleted
- New `references/anticipation.md` — the derivation method and its failure modes
- Trigger surface widened: "squirrel", "get to the point", "go to the point",
  "gttp", "in plain english", "tl;dr"
- Commands `/squirrel` plus `/tldr` and `/gttp` aliases
- Output styles now three: `Squirrel` (core), `Squirrel Rapid-Fire`
  (+ anticipation), `Squirrel Brief` (executive — verdict/confidence up top)

## 1.1.1 — 2026-08-18

Reviewer advisories (fresh-context review returned pass / right-sized, zero blockers).

- Dropped `when_to_use`; the description is now the single trigger surface
- Narrowed `allowed-tools` to `[Read, WebFetch]` — Glob and Grep were never used
- Declared a fallback when `scrapekit` is unavailable on the URL branch
- De-duplicated the block-spacing rule; SKILL.md is its single source of truth

## 1.1.0 — 2026-08-18

Hardened through skill-forge (audit track).

- Frontmatter now parses under the `skizl` profile; version data under `metadata`
- Description names near-misses that should NOT trigger it
- All three disclosed files carry `Use this when:` activation rules
- Emoji anchor table de-duplicated to a single source of truth
- Bundled-files inventory replaced with activation-ruled pointers at the point of need

## 1.0.0 — 2026-08-18

Initial release.

- Skill `tldr-adhd` — diagnose-then-rewrite, with five named mode overrides
- Command `/tldr-adhd:tldr` — mode-prefix parsing, accepts text, file, URL, or prior turn
- Output style `ADHD Mode` — persistent version of the same behavior
- References: mode contracts, format guide
- Examples: five worked transformations including two negative cases
