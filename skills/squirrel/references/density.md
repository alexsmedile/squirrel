# DENSE — Communication density for human review

Use this when: DENSE is requested, or the user asks for a high-density presentation
or review of an idea, plan or solution. Apply SKILL.md's source and accuracy rules.

## Objective and boundaries

Maximize useful understanding per minute while minimizing cognitive friction.
Density is not minimum words, tiny type, more acronyms or a crowded page. Preserve
the reasoning a reader needs to judge the proposal; longer can be clearer.

Rewrite supplied material by default. When asked to structure a raw idea or review
a plan, distinguish source facts, your proposed changes, assumptions and unknowns.
Do not manufacture evidence, owners, deadlines, costs or consensus. An absent
decision-changing fact is a visible gap, not permission to fill it plausibly.
If evidence cannot support a verdict, open with a conditional recommendation or
the specific missing evidence that prevents one. Never imply approval to execute.

## Default: one-page decision brief

Aim for one readable page (roughly 400–700 words in chat, not a hard limit).
A small decision may need much less. Do not shrink typography or omit a critical
condition to fit; put supporting depth in a clearly named appendix.

1. **Recommendation / decision.** First sentence: proposed choice, intended
   outcome and decisive condition. Make the decision required explicit.
2. **Why now.** If context is needed, frame it in 2–4 sentences using SCQA:
   situation → complication → question → answer. State the question only when it
   clarifies the decision; do not repeat the opening recommendation as filler.
3. **Why this works.** Use the Pyramid Principle: group the support into usually
   3–4 distinct arguments, fewer when sufficient. Each starts with an assertion,
   then evidence and the causal link to the recommendation. Group by reasons,
   not the chronology of the source. Expose unsupported links.
4. **Alternatives and risks.** Show credible options, including the status quo
   when relevant. Compare shared decision criteria; state material costs,
   dependencies, reversibility and what evidence would change the choice.
5. **Next decision / action.** Name the ask, success criterion, owner and deadline
   when supplied. Label a proposed action as proposed; mark missing assignments
   as unassigned. Surface blockers before implementation detail.

These are content slots, not mandatory headings or empty boxes. Merge slots when
that reads better. Answer decision questions here; do not repeat them in ASK.
Additional supporting facts may move to an explicitly named appendix, subject to
SKILL.md §4; every decision-changing condition stays visible in the brief.

## Choose the format by the reader's job

| Reader needs | Format | Contract |
|---|---|---|
| Act on an update | BLUF message | Conclusion/ask first; supporting facts and action follow |
| Evaluate a plan quickly | One-pager / executive brief | Use the default brief and strict visual hierarchy |
| Examine a complex argument | Narrative memo | Full sentences connect claims, evidence and consequences; headings organize the argument |
| Review a technical proposal | RFC / PRD | Brief first; detailed design, evidence and appendices on demand |
| Follow a presentation | Assertion-evidence slides | Each slide title states a takeaway; one supporting visual or evidence block carries it |

The Amazon-style six-page narrative is an optional memo format, not a requirement
for every response. If requested, organize a substantial connected argument and
budget page count in the actual document layout. A meeting can reserve 15–20
minutes of silent reading before discussion; do not impose a meeting ritual on
an asynchronous review. A six-page memo and a one-page brief serve different
depths. Never stretch sparse evidence to meet a page target.

For slides, write “Enterprise upsells drove 14% revenue growth” only if the
source establishes both the figure and the attribution. “Q3 revenue” is a topic,
not an assertion. Creating a deck or document uses the host's appropriate tools;
this reference defines communication structure, not an artifact toolchain.

## Draw relationships when they lower reading effort

Use DENSE + SHOW to emphasize visuals. Select the smallest useful device; a
visual replaces the paragraphs carrying the same relationships. Keep only the
recommendation, causal explanation or caveat it cannot carry alongside it.

| Relationship to understand | Device |
|---|---|
| Options against common criteria | Trade-off matrix with consistent units and criteria |
| System parts and dependencies | Architecture diagram with a boundary and labelled arrows |
| Ordered interactions between actors | Sequence diagram |
| Decisions, branches or recovery paths | Flowchart |
| Measured allocations or transfers | Sankey when supplied quantities reconcile; otherwise a labelled flow |

Weights and scores in a weighted matrix must be supplied or explicitly proposed,
never disguised as measured facts. Do not fabricate rankings, causal arrows or
Sankey quantities. Mark unknown cells “not stated”; distinguish proposed paths
from observed behavior. Include units and a legend when semantics need one.

Prefer a small Mermaid diagram when the host renders it. Otherwise use a readable
text flow or table; if rendering is uncertain, include a short textual equivalent
of the critical relationship. Avoid clipping labels or tiny text. For DENSE,
SHOW's terminal size target can expand when the decision requires it; split a
wide comparison rather than silently dropping a critical criterion or option.
Do not add a diagram for a single fact or force complex reasoning into arrows.

## Edit and verify

- Replace vague adjectives with supplied metrics: baseline → result, units,
  measurement period. If no metric exists, state the concrete behavior or gap.
- Use active subjects and strong verbs. Delete throat-clearing and repeated setup.
- Bold the skimmable spine: assertions, decision, conditions and material risks.
  A reader scanning only bold text should still understand the choice.
- Keep complete sentences where they establish cause, consequence or qualification.
  Bullets may enumerate parallel facts; they must not hide a missing argument.
- Re-read the source. Check every material fact, scope and warning; trace table
  cells and diagram edges; separate evidence from proposals and unknowns.
- Read only the opening and bold text, then inspect the full reasoning. Does the
  former give an accurate decision, and the latter justify it without duplication?

## Worked example

Source: “We could try a queue. Peak load causes synchronous request timeouts.
The trial takes two weeks. Jobs must finish within 60 seconds. Duplicate jobs
are a risk. We don't have a cost estimate or an assigned owner.”

**Trial a queue for two weeks; adoption depends on jobs finishing within 60 seconds.**

**Why: peak load causes synchronous request timeouts.** A queue is a proposed way
to decouple job processing from the request; its benefit is not yet measured.

**Proposed flow:** request → queue → worker → result. This is the trial design,
not a description of the current system.

**Duplicate jobs are a material risk.** Proposed mitigation: make processing
idempotent and check duplicate handling during the trial.

**Cost and ownership remain unresolved.** The synchronous design is the status
quo; queue cost and measured timeout improvement are not stated.

**Next decision: assign an owner and establish trial cost.** Validate the
60-second completion requirement before deciding whether to adopt the queue.
