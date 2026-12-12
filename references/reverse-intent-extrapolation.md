# Reverse-Intent Archaeology, Trajectory Extrapolation & Strategic Branching

This reference defines the analytical engine for Stages 2 through 6 of the pipeline.

---

## Stage 2: Reverse-Engineering Original Intent

Creators rarely state their *real* genesis trigger on the homepage or `README.md`. Reconstruct it using five forensic signals:

1. **Effort Asymmetry**: Where did the author spend disproportionate energy vs. slap together shortcuts? (e.g., 400 lines of custom keyboard-shortcut plumbing alongside zero error-handling on auth -> originally built as a personal power-user scratch-itch, not a team SaaS).
2. **Abstraction Boundaries**: What was cleanly decoupled vs. rigidly hardcoded? Hardcoded assumptions expose the exact first customer, dataset, or workflow that birthed the project.
3. **Copy-vs-Code Gap**: Compare headline promises against actual data models, routes, and states. Features emphasized in hero copy but stubbed or missing in code reveal post-hoc positioning bolted onto an earlier prototype.
4. **Constraint Fingerprints**: Stack choices, bundle hacks, solo-committer bursts, or hosting limits expose the real time, skill, and budget constraints at birth.
5. **Alternative-Not-Taken**: Why did the author build this *instead* of using the obvious baseline tool or existing peer? That delta usually reveals the creator's core frustration or thesis.

### Required Output Structure
- **Stated Goal**: Summarize what the project publicly claims to do.
- **Reconstructed Genesis Intent**: State the actual pain, motivation, or hypothesis the artifact's structure betrays (tagged `[INFERENCE]` with linked `[EVIDENCE]`).
- **Hidden Constraints**: Time, team size, domain blind spots, or distribution bottlenecks visible in the artifact.
- **Core Unspoken Bet**: One crisp sentence stating what *must* be true about users or the market for this project's design to win.

---

## Stage 3: Downward Trajectory Extrapolation

Assume the creator keeps shipping along their **exact current inertia** (same architecture, same positioning, same blind spots). Project **2nd-order and 3rd-order consequences** across four axes:

1. **Scale Stress (10x / 100x)**: Which bottleneck snaps first—client memory, N+1 queries, rate limits, manual onboarding, or cognitive overload in the UI?
2. **Complexity & Maintenance Drift**: As edge cases accumulate, where will conditional spaghetti, config sprawl, or schema lock-in paralyze shipping speed?
3. **User Mental-Model Drift**: How will new users misinterpret the product as marketing broadens while core abstractions remain rigid?
4. **Ecosystem / Competitor Pressure**: What happens when incumbent tools or fast-follower AI wrappers absorb the shallowest layer of this project within 6–12 months?

### Mandatory Falsification Signals
Every trajectory projection MUST attach a concrete **Falsification Signal**—an observable metric or event that would prove the projection *wrong* (e.g., *"Falsified if the maintainer splits state sync into background workers before crossing 20 active issue contributors"*).

---

## Stage 4: Panoramic Timeline (`Past -> Present -> Future`)

Synthesize causality across six anchor nodes:
- **Past (`T-2` Genesis Trigger)**: Reconstructed initial itch/constraint that forced the first commit or prototype.
- **Past (`T-1` Defining Pivot / Lock-In)**: The architectural or positioning choice that locked in today's shape.
- **Present (`T0` Current Anchor)**: Exact current state, core structural tension, and live bottleneck.
- **Future (`T+1` 1–3 Months)**: Immediate friction or early ceiling if inertia holds.
- **Future (`T+2` 6–12 Months)**: Structural inflection—either compounding wedge or visible stagnation/debt wall.
- **Future (`T+3` 12+ Months)**: Terminal trajectory under unchanged inertia (commodity absorption, niche survival, or forced rewrite).

---

## Stage 5: Four-Quadrant Right/Wrong Autopsy

Never produce a flat "Pros and Cons" list. Cross-reference current decisions against **both** Genesis Intent and Downward Trajectory:

1. **High-Leverage Hits (Right Now & Compounds Later)**: Choices that hit the real problem *and* get stronger as usage grows.
2. **Core Misses (Wrong Now & Wrong Later)**: Solving the wrong problem, drifting from original intent, or introducing unjustified complexity.
3. **Time-Bombs (Right Now / Wrong Later)**: Clever MVP shortcuts that legitimately accelerated launch *but* become destructive debt along the `T+1` / `T+2` timeline.
4. **Undervalued Bets (Looks Weird Now / Right Later)**: Non-standard choices or rough edges that look awkward today yet hold rare differentiation if developed properly.

---

## Stage 6: Branching Strategic Simulations & Due Diligence Interrogation

### 1. Branching Strategic Simulations (2–3 Mutually Exclusive Paths)
Reject vague wishlists ("improve docs, optimize performance"). Offer **2–3 distinct, competing strategic paths**—for example:
- **Path A — Radical Convergence**: Strip secondary scope and double down on the true genesis wedge.
- **Path B — Structural Breakaway**: Reframe positioning or architecture to escape commodity competition.
- **Path C — Stabilization & Debt Defusal**: Pause new surface features to dismantle the primary Time-Bomb before scaling.

For **each** path, run a mini forward extrapolation:
- **2nd-Order Outcome**: What changes 3–6 months out if this path is executed cleanly?
- **Explicit Sacrifice / Cost**: What must be killed, rewritten, or given up? (No free lunches.)
- **First 1–2 Week Validation Move**: One concrete, falsifiable experiment or refactor to run immediately.
- **Kill / Pivot Trigger**: Exact observable threshold indicating this path failed and should be aborted.

### 2. Analysis Blind Spots & Due Diligence Interrogation
Close every report by honoring epistemic boundaries:
- **Analysis Blind Spots**: Explicitly state what could not be inspected (e.g., private backend code, real retention cohorts, unit economics, user support logs, unpublished roadmap).
- **Due Diligence Interrogation (3–5 Questions)**: Write the sharpest, non-evadable questions a Principal Reviewer or lead investor would put directly to the creator based on contradictions uncovered during reconnaissance.

---

## Stage 7 (Optional): Cross-Version Re-Audit / Delta Mode

Activate this stage whenever the user provides a **previous forensic `.md` report** alongside a newer release, commit, or redesigned site (see [review-template-reaudit-delta.md](../examples/review-template-reaudit-delta.md)):

1. **Score Delta Table**: Compare all 5 dimensions (`Previous` vs. `Current` vs. `Delta`) with exact new `[EVIDENCE]` justifying every point moved.
2. **Prior Falsification Signal Grading**: Grade every projection from the earlier report as `CONFIRMED`, `FALSIFIED`, or `PENDING` against observable changes.
3. **P0 / P1 Remediation Ledger**: Track every previously flagged `[P0]` and `[P1]` defect (`FIXED` / `PARTIAL` / `OPEN` / `WORSENED`).
4. **New Regressions & Updated Branching**: Flag any newly introduced Time-Bombs and revise the active strategic path and Kill/Pivot Trigger accordingly.
