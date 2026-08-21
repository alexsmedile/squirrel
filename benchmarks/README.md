# Benchmarks

`facts.py` and `visual.py` are pure scorers — give them an answers file and they
run anywhere, no CLI and no network. The `gen_*.py` / `decisions.py` / `show_lever.py`
scripts generate answers and need a hermetic adapter exposing
`generate(question, style_body)`; point `BENCH_ADAPTER` at a directory containing
`adapters.py`, or drop one beside them.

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

| style | facts kept | scope widened | mean chars |
|---|---|---|---|
| Squirrel | **12/12** | 0 | 362 |
| Squirrel Savage | **12/12** | 0 | **288** |
| caveman | 6/12 | 0 | 536 |

Savage is the shortest of the three and still loses nothing. caveman's losses are
real — both latency numbers and a staleness warning — which is the difference
between compressing words and selecting content.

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
