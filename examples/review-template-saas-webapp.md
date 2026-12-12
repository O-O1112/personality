# Review Blueprint: Live SaaS / Web App / AI Product (Type B)

> **Purpose**: Reference structure for AI agents reviewing hosted web apps, SaaS landing pages, AI wrappers, or interactive portfolios via `recon.py` + `browser` subagent + external peer benchmarking.

---

# Forensic Review: <Product Name> (<URL>)

> **Verdict**: `<LOCALIZED_VERDICT_LABEL>` — **Overall: `<X.X> / 10`**
> **Central Thesis**: <1–2 blunt sentences separating surface marketing positioning from actual browser-verified product depth and defensibility against incumbents.>

- **Evidence Tags**: `[EVIDENCE]` (DOM, HTTP headers, network/console behavior, live browser flow, pricing text) · `[INFERENCE]` (chained deduction) · `[ASSUMPTION]` (unobservable backend/unit economics)
- **Severity Tiers**: `[P0]` Broken Core Flow / Security / Billing Trust Gap · `[P1]` Retention / Commodity Squeeze / Performance Ceiling · `[P2]` Copy / SEO / Responsive Polish Defect

## 1. Evidence-Backed Scorecard
| Dimension | Score | Positive Evidence (+) | Deduction Evidence (-) |
| :--- | :---: | :--- | :--- |
| Problem Reality | X/10 | `[EVIDENCE]` Clear job-to-be-done verified in live UI workflow. | `[INFERENCE]` Infrequent workflow or easily replaced by native OS/browser feature. |
| Intent Alignment | X/10 | `[EVIDENCE]` Above-the-fold CTA routes directly into core utility. | `[EVIDENCE]` Paywall/signup wall blocks proof before delivering any aha moment. |
| Execution Craft | X/10 | `[EVIDENCE]` Clean mobile/desktop layout, real error handling, fast TTFB. | `[EVIDENCE]` Broken secondary route, console error, or placeholder copy. |
| Evolution Scalability | X/10 | `[EVIDENCE]` Structured URL/route taxonomy and caching headers. | `[INFERENCE]` Unbounded client state or manual-ops onboarding bottleneck. |
| Defensibility / Delta | X/10 | `[EVIDENCE]` Proprietary workflow, data moat, or integration depth. | `[INFERENCE]` Thin prompt/UI wrapper easily copied by `<Peer 1>` in one sprint. |

## 2. Exhaustive Recon Ledger & External Peer Benchmark
### Key Verified Facts
- `[EVIDENCE]` **Static & Infra (`recon.py`)**: HTTP `<status>`, stack fingerprints (`<Next.js/Vercel/etc.>`), security headers, `robots.txt`/`sitemap.xml`, OG metadata status.
- `[EVIDENCE]` **Live Browser Audit (`browser` subagent)**: 5-second clarity verdict, verbatim hero/pricing quotes, tested user flows (including empty/invalid state behavior), console/network errors.

### External Peer Comparison
| Peer | Core Overlap | Target Project's Real Delta | Historical Lesson |
| :--- | :--- | :--- | :--- |
| `<Incumbent / Peer 1>` | `<Overlap>` | `<UX speed vs. missing depth>` | `<How incumbents absorb standalone point tools>` |
| `<Open-Source / Peer 2>` | `<Overlap>` | `<Hosted convenience vs. pricing friction>` | `<Unit-economics trap on free-tier AI wrappers>` |

## 3. Reverse-Engineered Original Intent
- **Stated Goal**: `[EVIDENCE]` Verbatim hero headline + subheadline.
- **Reconstructed Genesis Intent**: `[INFERENCE]` What the pricing tiering, gated vs. free flows, and micro-copy reveal about whether this is a bootstrapped cash-flow play, growth experiment, or VC narrative pitch.
- **Hidden Constraints**: `[INFERENCE]` Inference/API COGS pressure (forcing early auth/paywall), solo founder distribution reliance on SEO/Product Hunt.
- **Core Unspoken Bet**: `[INFERENCE]` What behavioral switch users must make for retention to survive day 7.

## 4. Downward Trajectory Extrapolation & Falsification Signals
- **2nd-Order Inertia Effects**: `[INFERENCE]` CAC rises as top-of-funnel curiosity clicks bounce at early gate; SEO gap (`missing OG/sitemap`) caps organic discovery. *(Falsification Signal: `<Interactive sandbox without login shipped + measurable retention benchmark published>`.)*
- **3rd-Order Terminal Effects**: `[INFERENCE]` Commodity margin squeeze when foundation platforms ship native equivalent. *(Falsification Signal: `<Workflow lock-in via team integrations or proprietary dataset>`.)*

## 5. Panoramic Timeline (`Past -> Present -> Future`)
```mermaid
flowchart LR
  T_2["T-2 Past: Point-solution wedge identified"] --> T_1["T-1 Lock-in: Marketing-first landing and gated flow"] --> T0["T0 Present: High polish but unverified retention"] --> T1["T+1 1-3m: Paid acquisition vs bounce ceiling"] --> T2["T+2 6-12m: Feature parity squeeze from peers"] --> T3["T+3 12m+: Niche workflow lock-in or churn fade"]
```

## 6. Four-Quadrant Autopsy (Hits, Misses, Time-Bombs & Bets)
- **High-Leverage Hits**: `[EVIDENCE]` `<Sharpest onboarding/UX choice>`
- **Core Misses**: `[P0]`/`[P1]`/`[P2]` `[EVIDENCE]` `<Broken flow, premature gate, or SEO/copy defect>`
- **Time-Bombs (Right Now / Wrong Later)**: `[P1]` `[INFERENCE]` `<Pricing/API cost mismatch or thin wrapper trap>`
- **Undervalued Bets (Weird Now / Right Later)**: `[INFERENCE]` `<Specific niche template or opinionated constraint>`

## 7. Branching Strategic Simulations
### Path A: Frictionless Proof-First Funnel
- **2nd-Order Outcome**: `<Higher activation, clearer PMF signal>`
- **Explicit Sacrifice / Cost**: `<Higher short-term anonymous compute/API spend>`
- **First 1–2 Week Validation Move**: `<Expose zero-signup interactive demo on 1 flagship sample>`
- **Kill / Pivot Trigger**: `<Demo-to-signup conversion < X% after 500 sessions>`

### Path B: Deep Workflow Lock-In Pivot
- **2nd-Order Outcome**: `<Escapes wrapper commodity trap>`
- **Explicit Sacrifice / Cost**: `<Drops casual single-player users>`
- **First 1–2 Week Validation Move**: `<Ship 1 bidirectional integration with core user system of record>`
- **Kill / Pivot Trigger**: `<Zero weekly active teams using integration after 30 days>`

## 8. Analysis Blind Spots & Due Diligence Interrogation
- **Unobservable Blind Spots**: `[ASSUMPTION]` Backend architecture, gross margin per active user, D7/D30 cohort retention, paid CAC.
- **Direct Questions for the Creator (3–5)**:
  1. `<Question on gated onboarding vs. real activation rate>`
  2. `<Question on gross margin and API cost ceiling at 10x free users>`
  3. `<Question on explicit moat when incumbent X adds this as a toggle>`
