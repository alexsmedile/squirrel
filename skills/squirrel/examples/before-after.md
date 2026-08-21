# Worked examples

Use this when: you are unsure whether to transform at all, or the request is a
deliverable and you need to see where the formatting stops.

The three cases below are the ones that go wrong. Straight compression of a long
email or report you already do well — those aren't here.

---

## 1. Already clear — do nothing

**Before**

> The build is failing because Node 20 dropped support for the
> `--experimental-loader` flag. Switch to `--import` and it passes.

**After**

> Already clear — cause and fix are both there. Nothing to compress.

Restructuring three good sentences into a bulleted "TL;DR" is theater. It spends
attention and returns nothing. Say so and stop.

---

## 2. Deliverable — formatting off

**Request:** "tldr this thread, then write the reply email"

The TL;DR gets the treatment. **The email does not.**

> **They're asking for a discount you already refused twice.** Hold the line.
>
> **▶︎ Reply:** restate the price, offer the annual plan instead.
>
> ---
>
> Hi Marcus,
>
> Thanks for following up. Our pricing on the Pro tier is firm at $240/month.
>
> If budget is the constraint, the annual plan brings it to $200/month
> equivalent, billed once. Happy to send that over.
>
> Best,
> Alex

No bold anchors, no emoji, no ▶︎ inside the artifact. It has to be sendable as-is.

---

## 3. Where the number hides

**Before**

> The `retry` option takes `attempts`, `backoff`, and `jitter`. `attempts` sets
> the maximum retries before the operation fails definitively. Note this value
> excludes the initial attempt, so a value of 3 results in up to 4 total requests.

**After**

> **`attempts: 3` means 4 total requests.** The initial attempt doesn't count. ⚠️
>
> | Option | Values | Default |
> |---|---|---|
> | `attempts` | number, excludes first try | — |
> | `backoff` | `"linear"` / `"exponential"` | `"exponential"` |
> | `jitter` | boolean | — |

The off-by-one is the single thing most likely to cause a bug, so it leads. A
generic summarizer drops it as detail — that's the drift this skill exists to
correct.
