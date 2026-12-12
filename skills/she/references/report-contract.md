# Report Output & Template-Driven HTML Adaptation Contract

Every run MUST deliver **Track 1 (File-First BLUF Markdown `.md` Artifact + concise chat pointer card)**, and supports **Track 2 (Interactive HTML Report)** whenever requested or paired.

---

## 1. Multilingual Localization Rules

1. **100% Language Cohesion**: Headings, evidence tags, scorecard labels, Mermaid node labels, table headers, and HTML UI chrome must all match the chosen output language (auto-mirrored from the user's prompt unless explicitly overridden).
2. **Verbatim Foreign Quotes**: When analyzing a project in Language A while reporting in Language B, quote original identifiers, copy, or commit messages verbatim in Language A followed immediately by a concise translation in Language B.
3. **Safe Mermaid Syntax**:
   - Use `flowchart LR` or `flowchart TD` (never deprecated/unsupported diagram types).
   - **Always double-quote node labels** containing spaces, punctuation, parentheses, or CJK characters: e.g. `T0["T0 Present: Single-bundle ceiling"]`.
   - Never embed raw HTML tags (`<br/>`, `<b>`) inside Mermaid labels; use concise multi-word phrases instead.

---

## 2. Track 1 — File-First BLUF Markdown & Artifact Skeleton

Write the **entire** rendered Markdown report below **exclusively into a `.md` Artifact / file** (e.g., `forensic-review-<slug>.md`, with `UserFacing: true`, `RequestFeedback: false`). **Do NOT paste the full report body into chat.**

### Chat Response Contract (Anti-Chat-Flood)
Keep the chat reply strictly to a crisp **Executive Pointer Card (<= 15 lines)**:
- Clickable file links to the generated `.md` Artifact and `.html` report (if produced)
- **Verdict** classification + **Overall Score**
- **Central Thesis** (1–2 sentences)
- Up to **3 one-line critical highlights / decisions**

Strictly forbid duplicating tables, full timelines, 4-quadrant bullets, or branching simulations inside the chat bubble—unless the user explicitly asks for inline output or the current environment has no file/artifact write capability.

```markdown
# Forensic Review: <Project Name / URL>

> **Verdict**: `<LOCALIZED_VERDICT_LABEL>` — **Overall: `<X.X> / 10`**
> **Central Thesis**: <1–2 crisp sentences delivering the core conclusion upfront.>

- **Evidence Tags Used**: `[EVIDENCE]` (verified artifact) · `[INFERENCE]` (chained deduction) · `[ASSUMPTION]` (unobservable premise) *(localize tags)*

## 1. Evidence-Backed Scorecard
| Dimension | Score | Positive Evidence (+) | Deduction Evidence (-) |
| :--- | :---: | :--- | :--- |
| Problem Reality | X/10 | ... | ... |
| Intent Alignment | X/10 | ... | ... |
| Execution Craft | X/10 | ... | ... |
| Evolution Scalability | X/10 | ... | ... |
| Defensibility / Delta | X/10 | ... | ... |

## 2. Exhaustive Recon Ledger & External Peer Benchmark
### Key Verified Facts
- `[EVIDENCE]` ...
### External Peer Comparison
| Peer | Core Overlap | Target Project's Real Delta | Historical Lesson |
| :--- | :--- | :--- | :--- |

## 3. Reverse-Engineered Original Intent
- **Stated Goal**: ...
- **Reconstructed Genesis Intent**: ...
- **Hidden Constraints**: ...
- **Core Unspoken Bet**: ...

## 4. Downward Trajectory Extrapolation & Falsification Signals
- **2nd-Order Inertia Effects**: ... *(Falsification Signal: ...)*
- **3rd-Order Terminal Effects**: ... *(Falsification Signal: ...)*

## 5. Panoramic Timeline (`Past -> Present -> Future`)
```mermaid
flowchart LR
  T_2["T-2 Past: ..."] --> T_1["T-1 Lock-in: ..."] --> T0["T0 Present: ..."] --> T1["T+1 (1-3m): ..."] --> T2["T+2 (6-12m): ..."] --> T3["T+3 (12m+): ..."]
```
*(Follow with a crisp bullet breakdown of each node.)*

## 6. Four-Quadrant Autopsy (Hits, Misses, Time-Bombs & Bets)
- **High-Leverage Hits** (`[EVIDENCE]` / `[INFERENCE]`)
- **Core Misses** (`[P0]`/`[P1]`/`[P2]` + `[EVIDENCE]` / `[INFERENCE]`)
- **Time-Bombs (Right Now / Wrong Later)** (`[P0]`/`[P1]`/`[P2]` + `[EVIDENCE]` / `[INFERENCE]`)
- **Undervalued Bets (Weird Now / Right Later)** (`[INFERENCE]`)

## 7. Branching Strategic Simulations
### Path A: <Name>
- **2nd-Order Outcome**: ...
- **Explicit Sacrifice / Cost**: ...
- **First 1–2 Week Validation Move**: ...
- **Kill / Pivot Trigger**: ...
*(Repeat for Path B / Path C)*

## 8. Analysis Blind Spots & Due Diligence Interrogation
- **Unobservable Blind Spots**: ...
- **Direct Questions for the Creator (3–5)**:
  1. ...
```

---

## 3. Track 2 — Template-Driven Interactive HTML Adaptation Protocol

### Priority 1: User-Provided HTML Template (Strict Preservation Mode)
When the user supplies an HTML template (via file path or pasted code):
1. **Read the entire user template** before writing anything.
2. **Preserve its visual DNA**: Keep the user's CSS variables, typography, layout grid, dark/light theme, and JS interaction mechanics intact. Do not overwrite their design with the default template.
3. **Map & Inject**: Populate all 8 forensic sections (BLUF Verdict, 5-Dimension Scorecard, Recon + Peer Table, Reverse-Intent, Downward Extrapolation, Timeline, 4-Quadrant Autopsy, Branching Simulations, Blind Spots + Interrogation) into the template's matching containers or data structures. If the user's template lacks a slot for one required forensic section, extend it cleanly using the template's own existing card/section classes.
4. **Localize Chrome**: Translate any static template UI labels to match the target output language and set `<html lang="...">`.
5. **Verify**: Confirm valid HTML and zero leftover placeholder text before delivery.

### Priority 2: Built-In Default Template (`./resources/report-template.html`)
When no custom HTML template is provided, copy `./resources/report-template.html` and replace **every** `{{...}}` placeholder below:

#### Header & Metadata Placeholders
| Placeholder | Value |
| :--- | :--- |
| `{{HTML_LANG}}` | BCP-47 language code (`zh-TW`, `en`, `ja`, `zh-CN`, `ko`, etc.) |
| `{{REPORT_TITLE}}` | Localized page `<title>` and report headline |
| `{{TARGET_URL}}` | Audited URL (escaped for HTML) |
| `{{TARGET_TYPE}}` | Localized type badge (`GitHub Repo`, `Live Web App`, `Hybrid`, etc.) |
| `{{ANALYZED_AT}}` | Analysis timestamp / date string |
| `{{VERDICT_LABEL}}` | Chosen BLUF verdict classification (localized) |
| `{{VERDICT_THESIS}}` | 1–2 sentence Central Thesis |
| `{{OVERALL_SCORE}}` | Overall score string, e.g., `6.8 / 10` |

#### Localized UI Chrome Placeholders (`{{UI_*}}`)
| Placeholder | English Reference | Purpose |
| :--- | :--- | :--- |
| `{{UI_BADGE_ROLE}}` | `PRINCIPAL FORENSIC ANALYST // DUE DILIGENCE` | Top eyebrow badge |
| `{{UI_NAV_VERDICT}}` | `Verdict` | Sidebar / top nav anchor |
| `{{UI_NAV_RECON}}` | `Recon & Peers` | Nav anchor |
| `{{UI_NAV_INTENT}}` | `Genesis Intent` | Nav anchor |
| `{{UI_NAV_EXTRAPOLATION}}` | `Extrapolation` | Nav anchor |
| `{{UI_NAV_TIMELINE}}` | `Timeline` | Nav anchor |
| `{{UI_NAV_AUTOPSY}}` | `4Q Autopsy` | Nav anchor |
| `{{UI_NAV_BRANCHES}}` | `Simulations` | Nav anchor |
| `{{UI_NAV_BLINDSPOTS}}` | `Blind Spots` | Nav anchor |
| `{{UI_LABEL_SCORECARD}}` | `Evidence-Backed Scorecard` | Scorecard heading |
| `{{UI_LABEL_TARGET}}` | `Target` | Metadata label |
| `{{UI_LABEL_TYPE}}` | `Type` | Metadata label |
| `{{UI_LABEL_DATE}}` | `Analyzed` | Metadata label |
| `{{UI_LABEL_OVERALL}}` | `Overall` | Score summary label |
| `{{UI_LABEL_RECON_LEDGER}}` | `Verified Recon Ledger` | Recon subheading |
| `{{UI_LABEL_BENCHMARK}}` | `External Peer Benchmark` | Benchmark table heading |
| `{{UI_COL_PEER}}` | `Peer` | Table column 1 |
| `{{UI_COL_OVERLAP}}` | `Core Overlap` | Table column 2 |
| `{{UI_COL_DELTA}}` | `Real Delta` | Table column 3 |
| `{{UI_COL_LESSON}}` | `Historical Lesson` | Table column 4 |
| `{{UI_LABEL_STATED_GOAL}}` | `Stated Goal` | Intent card 1 |
| `{{UI_LABEL_LATENT_INTENT}}` | `Reconstructed Genesis Intent` | Intent card 2 |
| `{{UI_LABEL_CORE_BET}}` | `Core Unspoken Bet` | Intent card 3 |
| `{{UI_LABEL_CONSTRAINTS}}` | `Hidden Constraints` | Intent card 4 |
| `{{UI_LABEL_FALSIFICATION}}` | `Falsification Signal` | Extrapolation badge |
| `{{UI_FILTER_ALL}}` | `All Phases` | Timeline filter button |
| `{{UI_FILTER_PAST}}` | `Past (Genesis)` | Timeline filter button |
| `{{UI_FILTER_PRESENT}}` | `Present` | Timeline filter button |
| `{{UI_FILTER_FUTURE}}` | `Future` | Timeline filter button |
| `{{UI_QUAD_HITS}}` | `High-Leverage Hits` | Quadrant tab 1 |
| `{{UI_QUAD_MISSES}}` | `Core Misses` | Quadrant tab 2 |
| `{{UI_QUAD_TIMEBOMBS}}` | `Time-Bombs` | Quadrant tab 3 |
| `{{UI_QUAD_UNDERVALUED}}` | `Undervalued Bets` | Quadrant tab 4 |
| `{{UI_LABEL_OUTCOME}}` | `2nd-Order Outcome` | Branch card field |
| `{{UI_LABEL_COST}}` | `Explicit Sacrifice` | Branch card field |
| `{{UI_LABEL_FIRST_MOVE}}` | `First 1–2 Week Move` | Branch card field |
| `{{UI_LABEL_KILL_TRIGGER}}` | `Kill / Pivot Trigger` | Branch card field |
| `{{UI_LABEL_BLINDSPOTS}}` | `Analysis Blind Spots` | Section 8 left heading |
| `{{UI_LABEL_INTERROGATION}}` | `Due Diligence Interrogation` | Section 8 right heading |
| `{{UI_BTN_PRINT}}` | `Print / PDF` | Toolbar print action |
| `{{UI_BTN_THEME}}` | `Theme` | Light / Dark theme toggle |
| `{{UI_BTN_COPY_DD}}` | `Copy Questions` | Copy Due Diligence list as Markdown |
| `{{UI_BTN_COPIED}}` | `Copied!` | Copy confirmation label |
| `{{UI_SEV_ALL}}` | `All Severities` | Severity filter reset button |

#### JSON Payload Placeholder (`{{REPORT_DATA_JSON}}`)
Embedded inside `<script id="report-data" type="application/json">{{REPORT_DATA_JSON}}</script>`. Escape any `</` sequence inside string values as `<\/`. Required schema:

```json
{
  "scorecard": [
    { "dimension": "...", "score": 7, "plus": ["..."], "minus": ["..."] }
  ],
  "recon_facts": [
    { "tier": "EVIDENCE", "tag": "[EVIDENCE]", "text": "..." }
  ],
  "peers": [
    { "name": "...", "overlap": "...", "delta": "...", "lesson": "..." }
  ],
  "intent": {
    "stated_goal": "...",
    "genesis_intent": "...",
    "core_bet": "...",
    "constraints": "..."
  },
  "extrapolations": [
    { "order": "2nd Order", "title": "...", "detail": "...", "falsification": "..." }
  ],
  "timeline": [
    { "id": "T-2", "phase": "past", "period": "...", "title": "...", "detail": "..." }
  ],
  "autopsy": {
    "hits": [ { "tag": "[EVIDENCE]", "title": "...", "detail": "..." } ],
    "misses": [ { "severity": "P0", "tag": "[EVIDENCE]", "title": "...", "detail": "..." } ],
    "timebombs": [ { "severity": "P1", "tag": "[INFERENCE]", "title": "...", "detail": "..." } ],
    "undervalued": [ { "tag": "[INFERENCE]", "title": "...", "detail": "..." } ]
  },
  "branches": [
    { "id": "A", "name": "...", "outcome": "...", "cost": "...", "first_move": "...", "kill_trigger": "..." }
  ],
  "blind_spots": ["..."],
  "interrogation": ["..."]
}
```
