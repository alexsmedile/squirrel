# Benchmarks

`shape.py`, `facts.py` and `visual.py` are pure scorers — give them an answers file and they
run anywhere, no CLI and no network. The `gen_*.py` / `decisions.py` / `show_lever.py`
scripts generate answers through `adapters.py`, a hermetic `claude -p` wrapper that
strips settings, MCP servers and tools so an arm measures one style body and
nothing else. `BENCH_ADAPTER` points at a different one.

```bash
# n=30 per arm; first arm is the `default` column, each later one gets a file
BENCH_N=3 python3 gen_shape.py out.jsonl none ../output-styles/squirrel.md
python3 shape.py out.jsonl
```

`BENCH_MODEL` (default `claude-sonnet-5`) and `BENCH_N` (default 3) control the run.

Deterministic checks on what the styles do. No LLM judge: every metric is read
off the shape of the text, so a run is reproducible and a number can be argued
with.

## visual-fit

Does a reply reach for a table, tree, bar, checklist, or stage chain when the
content is shaped that way — and stay in prose when it is not? Two failures,
and a metric that catches only one is useless:

- **missed** — comparable content delivered as prose, so the reader holds four
  numbers in their head to compare them
- **gratuitous** — a device on content with nothing to compare or nest, costing
  attention and returning nothing

`questions-visual.jsonl` labels each question with `wants_visual`, five of each.

```bash
python3 visual.py <answers.jsonl>
```

Answers file: one JSON object per line with `wants_visual`, `default: [{text}]`
and `styled: [{text}]`.

### Result — the shared visual rule

Adding "Show it when showing beats telling" to the styles, measured on
`claude-sonnet-5`, one generation per arm:

| | before | after |
|---|---|---|
| visual when wanted | 0% | **100%** |
| gratuitous on plain | 0% | **0%** |

Scannability did not regress; it improved, because the devices replaced prose
instead of decorating it (chars vs unstyled −12% → −20%, longest wall 14.5 → 11.3).

**n=10 questions, 1 generation.** Directional. The effect is large and both
doors stayed shut, but these are not publication numbers.

## SHOW lever (skill)

The skill has the stronger case for visual work: it holds the whole source, so it
can see the comparison spread over six paragraphs that a reader skimming cannot.
`SHOW` rebuilds that shape.

Checked on four sources — two whose prose hides a shape, two that are genuinely
prose — with canary facts that must survive the transform:

| | result |
|---|---|
| visual when the source had a shape | 100% (2/2) |
| gratuitous on plain prose | 0% (0/2) |
| canary facts lost | none |

The guardrail held under pressure: asked to compare three databases on file
portability where the source only characterises one, it marked the cell "not
applicable" rather than inventing a value.

**n=4.** Small; the failure modes are visible, the rates are not precise.

## fact-retention

The claim the bundle rests on (SKILL.md §4), and the failure a compression style
causes silently: a dropped threshold reads as a clean answer.

Three sources carry labelled canaries — `keep` (numbers, dates), `scope` (a
qualifier that must survive *and* must not be widened), `warn` (a risk), and
`cut` (filler that should disappear, as a control).

```bash
python3 facts.py questions-facts.jsonl <answers.json>
```

Matching is literal plus a generic fold for units, dates and separators, so
`30d`, `30 days` and `30-day` compare equal while 30 and 14 never do. The fold is
generic on purpose: per-canary spellings would teach the checker the answers.

| style | facts kept | scope widened |
|---|---|---|
| Squirrel, Savage, Brief, Run, Learn | **12/12** | 0 |
| attention-span, built-in Concise, no style | 12/12 | 0 |
| caveman | 11/12 | 0 |

**This benchmark does not separate the styles, and the honest reading is that a
capable model keeps load-bearing facts with or without a style.**

An earlier version of this table reported caveman at 6/12 and attention-span at
4/12. Both were harness artifacts: the prompt was `"squirrel this: …"`, which is
this project's own trigger word. Other styles read it as an instruction to *save*
the text and refused on missing file tools, scoring near zero for a reason
unrelated to retention. The prompt is now neutral and style-agnostic. The lesson
generalises — a benchmark written in your own project's idiom measures your
idiom, not the thing you meant to test.

**n=3 sources, 12 canaries, 1 generation.** Directional.

## decision path (Brief)

Brief has two branches and the question sets above only exercise the fallback,
since they are all how-to and debug. Four decision-shaped questions check the
branch that gives the style its name.

```bash
python3 decisions.py <style.md> <out.json>
```

| | Squirrel Brief | Squirrel (control) |
|---|---|---|
| verdict on line one | 100% | 100% |
| confidence named | **100%** | 0% |
| what-would-change-it | **100%** | 25% |

The control matters: core Squirrel front-loads a verdict too, so only the
confidence and fragility lines show the style is doing something. **n=4.**

## shape

Time-to-point and block density, table-aware.

```bash
python3 shape.py <answers.jsonl>
```

**A markdown table is not a wall.** An earlier version of this metric counted any
anchor-free paragraph as an unbroken run of prose, so a well-built comparison
table scored as the worst wall in the corpus — punishing exactly the structure
the styles exist to produce. `prose_wall_words` excludes tables, fenced code and
lists; `structured_fraction` reports how much of the reply they carry.

**Sentence length was the blind spot.** Every metric above scored a block of
three 25-word sentences as clean: the point landed early, the bold anchors were
there, the block was short by sentence *count*. A reader reported it as a wall
anyway, and they were right. `mean_sentence_words` and `long_sentence_pct` (over
15 words) are the axis that was missing — added after the fact, which is the
honest order in which it happened.

The sentence parser filters **per line**, not per block. A bold lead-in above a
prose line is one block, and counting the heading as part of the sentence
inflated the average with text nobody reads as a sentence.

Current run, **n=30 per arm** (10 questions x 3 generations, `claude-sonnet-5`),
reproducible with `gen_shape.py`:

| arm | chars | words to point | answer first | prose wall | mean sentence | >15w |
|---|---|---|---|---|---|---|
| no style | 1814 | 67.7 | 0% | 41.4 | 18.9 | 48% |
| caveman | 767 | 50.0 | 13% | 17.2 | **6.9** | **3%** |
| **Squirrel** | 997 | **0** | **100%** | 15.2 | 9.4 | 21% |
| Squirrel Savage | **846** | **0** | **100%** | **13.2** | 8.6 | 12% |

attention-span is absent: its style body is not on this machine, and mixing a
single-generation figure into an n=30 table would misreport both.

**The sentence cap holds.** Squirrel before it: 13.6 mean, 33% over 15 words. A
one-generation confirming run read 12.5 / 25% and was published as unverified; at
n=30 the real figure is **9.4 / 21%**, so that 12.5 was noise. Against no style,
18.9 → 9.4 mean and 48% → 21% long.

### Squirrel Savage — two faults the run caught

Savage first measured at 1449 chars, 12.5 mean sentence, 21.3 wall: the *longest*
styled arm, beaten by core Squirrel on every metric it exists to win. Two separate
causes, and the second is the more useful finding.

**Its brevity-off table was too wide.** "Explain", "why" and "walk me through"
turned compression off. Those name the shape of an answer, not its length, and
they are the questions Savage exists for — one reply reached 3873 chars against
core Squirrel's 1588 on the same prompt. Only an explicit ask ("in detail", "long
version") now disengages it.

**Its sentence cap did not bind.** Savage said *under 10 words* and delivered
11.5; core said *under 15* and delivered 9.3. The looser rule produced the tighter
text, because in core the cap is the headline rule with a before/after example
under it, while in Savage it sat inside a later section. Same promotion, applied.

| | before | after |
|---|---|---|
| chars | 1449 | **846** |
| mean sentence | 12.5 | **8.6** |
| >15 words | 29% | **12%** |
| prose wall | 21.3 | **13.2** |

Savage is now the densest arm here, which is the whole point of it. **Where a rule
sits on the page changes whether it binds** — that is the transferable part, and it
has now been measured twice.
Open bug, not a finding about density.

Older figures, before the sentence metrics existed:

| arm | chars | words to point | answer first | prose wall | structured |
|---|---|---|---|---|---|
| **Squirrel** | 1067 | **0** | **100%** | **12.3** | 0.86 |
| Squirrel Savage | 1062 | 0 | 100% | 17.0 | 0.81 |
| Squirrel Brief | 1220 | 0 | 100% | 24.8 | 0.80 |
| Squirrel Run | 1011 | 0 | 100% | 30.2 | 0.55 |
| Squirrel Learn | 1355 | 15.3 | 83% | 30.0 | 0.60 |
| attention-span | 1155 | 0 | 100% | 29.3 | 0.70 |
| built-in Concise | 1186 | 44.2 | 0% | 48.3 | 0.40 |
| caveman | 884 | 31.7 | 0% | 28.0 | 0.40 |

Run is the loosest of the five: its fallback branch narrates where the others
structure. Fixed once (41.0 → 30.2) by giving the branch the block rules it was
only gesturing at; it is still the one to watch.
