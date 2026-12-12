# Review Blueprint: Open-Source Desktop / CLI / Local-First App (Type A or Hybrid Type D)

> **Purpose**: Reference structure for AI agents reviewing open-source apps, desktop clients (Tauri/Electron/Qt), or CLI tools. Replace all bracketed guidance with real `[EVIDENCE]` from `uv run ./scripts/recon.py <URL> --follow-homepage`, source files, and live `browser` inspection. Note: Never emit banned AI-slop phrases; pass `uv run ./scripts/validate_report.py`.

---

# Forensic Review: <Project Name> (<owner/repo>)

> **Verdict**: `<LOCALIZED_VERDICT_LABEL>` — **Overall: `<X.X> / 10`**
> **Central Thesis**: <1–2 blunt sentences stating what genuine gap the app hits, what structural flaw or trust gap undercuts it today, and what happens under current inertia.>

- **Evidence Tags**: `[EVIDENCE]` (source file/line, config, browser, or API fact) · `[INFERENCE]` (chained deduction) · `[ASSUMPTION]` (unobservable external context)
- **Severity Tiers**: `[P0]` Trust/Privacy/Fatal Blocker · `[P1]` Scale/Architecture/Distribution Ceiling · `[P2]` Surface Hygiene/Copy Defect
- **Target**: `<Repo URL>` (+ `<Live Homepage URL>` if Hybrid) · **Baseline Commit/Tag**: `<sha / tag>`

## 1. Evidence-Backed Scorecard
| Dimension | Score | Positive Evidence (+) | Deduction Evidence (-) |
| :--- | :---: | :--- | :--- |
| Problem Reality | X/10 | `[EVIDENCE]` Cite exact peer gap solved (e.g., manual config vs. built-in loop). | `[INFERENCE]` Cite adoption friction or narrow target persona ceiling. |
| Intent Alignment | X/10 | `[EVIDENCE]` Cite core workflow file proving focus on real problem. | `[EVIDENCE]` Cite premature packaging, dead `.env.example`, or scope drift. |
| Execution Craft | X/10 | `[EVIDENCE]` Cite real OS/security/CI rigor (`ci.yml`, input validation, tests). | `[EVIDENCE]` Cite privacy/spec-vs-code bug, leaked paths, or dev CSP leftover. |
| Evolution Scalability | X/10 | `[EVIDENCE]` Cite batching/WAL/index safeguards if present. | `[EVIDENCE]` Cite 1 Hz lock contention, large-blob reads, `.unwrap()` count, or unbounded tables. |
| Defensibility / Delta | X/10 | `[EVIDENCE]` Cite distinctive mechanism peers lack. | `[EVIDENCE]` Cite hardcoded heuristics, unsigned binaries, `0` stars / `<N>` downloads. |

## 2. Exhaustive Recon Ledger & External Peer Benchmark
### Key Verified Facts
- `[EVIDENCE]` **Cadence & Traction (`recon.py`)**: Created `<date>`, `<N>` commits across `<hours/days>` by `<author_count>` author(s) (`single_author_burst: true/false`); `<stars>` stars, `<total_release_downloads>` release downloads.
- `[EVIDENCE]` **7-Point Code-Smell Audit**: Report concrete findings for Privacy-vs-SQL parity, dead env vars, leaked local paths, prod dev-leftovers, hot-loop I/O, panic/unbounded growth, and code signing/store presence.
- `[EVIDENCE]` **Homepage / Docs Audit** *(if Type D)*: Report browser inspection of primary landing clarity, asset status, and copy/i18n bugs.

### External Peer Comparison
| Peer | Core Overlap | Target Project's Real Delta | Historical Lesson |
| :--- | :--- | :--- | :--- |
| `<Peer 1>` | `<Shared job-to-be-done>` | `<Concrete advantage vs. structural disadvantage>` | `<What precedent proved about retention/monetization>` |
| `<Peer 2>` | `<Shared job-to-be-done>` | `<Concrete advantage vs. structural disadvantage>` | `<What precedent proved about hard constraints/UX>` |

## 3. Reverse-Engineered Original Intent
- **Stated Goal**: `[EVIDENCE]` Quote README/landing claim.
- **Reconstructed Genesis Intent**: `[INFERENCE]` Chain effort asymmetries, hardcoded personal workflows/lists, and tech choices to uncover whether this began as a personal scratch-itch, portfolio showcase, or commercial wedge.
- **Hidden Constraints**: `[INFERENCE]` Zero signing budget, solo maintainer bandwidth, lack of external telemetry/bug reports.
- **Core Unspoken Bet**: `[INFERENCE]` One crisp sentence stating what users must willingly trade off for this app to win.

## 4. Downward Trajectory Extrapolation & Falsification Signals
- **2nd-Order Inertia Effects (10x Usage / Real Assets)**: `[INFERENCE]` Trace specific hot-loop bottleneck, rule false-positives, or trust collapse when privacy gap surfaces. *(Falsification Signal: `<Exact refactor/test observable before release X>`.)*
- **3rd-Order Terminal Effects (6–18 Months)**: `[INFERENCE]` Trace SmartScreen/distribution stall, maintainer burnout, or incumbent absorption. *(Falsification Signal: `<Exact registry PR, external issue velocity, or model shift>`.)*

## 5. Panoramic Timeline (`Past -> Present -> Future`)
```mermaid
flowchart LR
  T_2["T-2 Past: Personal friction trigger"] --> T_1["T-1 Lock-in: Rapid burst build and static rules"] --> T0["T0 Present: Functional core with unpatched P0/P1 debt"] --> T1["T+1 1-3m: Unsigned install drop-off"] --> T2["T+2 6-12m: Hot-loop and DB query drag"] --> T3["T+3 12m+: Portfolio artifact or niche tool"]
```
- **T-2 -> T-1 -> T0 -> T+1 -> T+2 -> T+3**: Crisp one-line causal summary per node.

## 6. Four-Quadrant Autopsy (Hits, Misses, Time-Bombs & Bets)
- **High-Leverage Hits**
  - `[EVIDENCE]` `<Core differentiator anchored to file/UX>`: `<Why it compounds>`
- **Core Misses**
  - `[P0]` `[EVIDENCE]` `<Privacy/trust/data-loss break anchored to file & line>`: `<Exact consequence>`
  - `[P2]` `[EVIDENCE]` `<Hygiene/copy/leaked-path slip>`: `<Exact location>`
- **Time-Bombs (Right Now / Wrong Later)**
  - `[P1]` `[EVIDENCE]` `<MVP shortcut in hot loop / multi-window / unbounded table>`: `<Why fine in dev, destructive at scale>`
- **Undervalued Bets (Weird Now / Right Later)**
  - `[INFERENCE]` `<Unconventional UX or psychological hook>`: `<How it can become organic distribution>`

## 7. Branching Strategic Simulations
### Path A: Radical Convergence (`<Focused Wedge Name>`)
- **2nd-Order Outcome**: `<3–6 month state>`
- **Explicit Sacrifice / Cost**: `<What scope or ambition is cut>`
- **First 1–2 Week Validation Move**: `<Fix P0/P1 + ship to N real users>`
- **Kill / Pivot Trigger**: `<Exact metric threshold after M users/days>`

### Path B: Structural Breakaway (`<Ecosystem / Extensible Upgrade>`)
- **2nd-Order Outcome**: `<3–6 month state>`
- **Explicit Sacrifice / Cost**: `<Maintenance multiplier>`
- **First 1–2 Week Validation Move**: `<Single thin prototype>`
- **Kill / Pivot Trigger**: `<Exact failure condition>`

### Path C: Stabilization & Reference Archival
- **2nd-Order Outcome**: `<3–6 month state>`
- **Explicit Sacrifice / Cost**: `<No active growth>`
- **First 1–2 Week Validation Move**: `<Benchmark + clean v0.2 release>`
- **Kill / Pivot Trigger**: `<Re-activation signal>`

## 8. Analysis Blind Spots & Due Diligence Interrogation
- **Unobservable Blind Spots**: `[ASSUMPTION]` Runtime profiling, private roadmap, real user retention cohorts.
- **Direct Questions for the Creator (3–5)**:
  1. `<Direct question confronting P0 privacy/code gap>`
  2. `<Direct question confronting P1 hot-loop / resource cost>`
  3. `<Direct question confronting distribution theater vs. real user validation>`
