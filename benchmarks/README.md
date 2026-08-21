# Benchmarks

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
