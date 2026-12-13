# Exhaustive Type-Routed Reconnaissance & Peer Benchmarking SOP

Never analyze a project solely from its landing page, tagline, or `README.md`. Marketing copy and documentation describe what the author *wishes* existed; forensic analysis inspects what *actually* exists.

---

## 1. URL Classification & Routing Matrix

Classify the input URL(s) before running deep inspection:

| Type | Pattern Examples | Required Tooling | Primary Forensic Objective |
| :--- | :--- | :--- | :--- |
| **Type A: Code Repository** | `github.com/...`, `gitlab.com/...`, `bitbucket.org/...` | `uv run "<skill_dir>/scripts/recon.py" <url> --follow-homepage` + file/raw reads | Cross-check README promises against recursive directory structure, entry points, tests, CI, commit burst cadence, release downloads, and linked homepage. |
| **Type B: Live Web App / Portfolio / SaaS** | Custom domains, `vercel.app`, `netlify.app`, `pages.dev`, `framer.website` | `uv run "<skill_dir>/scripts/recon.py" <url>` **AND** `browser` subagent | Static HTML misses client-rendered state, interactive friction, auth walls, and broken flows. Visually inspect and click through live flows. |
| **Type C: Article / Case Study / Showcase** | Blog posts, Notion pages, Behance, Medium, Substack, Product Hunt | `uv run "<skill_dir>/scripts/recon.py" <url>` (plus `browser` if JS-rendered) | Audit narrative claims vs. concrete proof, omitted failure metrics, and hidden feasibility gaps. |
| **Type D: Hybrid (Repo + Live Demo)** | GitHub repo linking to a deployed app, or web app linking to source | Execute **both** Type A and Type B routines | Explicitly audit **Promise-vs-Reality Drift** between source code capabilities and deployed UX. |

---

## 2. Type-Specific Deep Inspection Checklists

### Type A — Code Repository Deep Dive
1. **Run `recon.py` first** (resolve `<skill_dir>` from the loaded `SKILL.md` parent folder; never run bare `./scripts/recon.py` from an external project CWD): `uv run "<skill_dir>/scripts/recon.py" <url> --follow-homepage` to obtain repository metadata, recursive `tree_stats`, `commit_forensics`, `total_release_downloads`, language breakdown, manifest detection, README excerpt, and automatic `homepage_recon`.
2. **Inspect Core Engineering Signals** (fetch raw files or inspect repo contents when accessible):
   - **Manifest & Dependencies**: Heavy frameworks for a tiny utility? Unpinned or conflicting packages? Dead dependencies?
   - **Entry Point & Architecture**: Where does real business logic live vs. boilerplate? Is the core idea actually implemented, or mocked/stubbed?
   - **Tests & CI/CD**: Are tests genuine behavioral assertions or empty smoke stubs? Does CI enforce lint/build/tests?
   - **Commit Cadence & Authorship**: Burst-built in one weekend (`single_author_burst`) vs. sustained iteration? Recent commits fixing structural bugs vs. cosmetic README tweaks?
   - **Code Hygiene & Debt**: `TODO`/`FIXME`/`HACK` clusters, hardcoded config assumptions, missing error boundaries.
3. **Mandatory Forensic Code-Smell & Promise-vs-Code Checklist**:
   1. **Privacy / Delete / Export Promises vs. Actual SQL/Storage**: Compare `PRIVACY.md` or UI clear-data buttons against actual database `DELETE` / export queries—check for orphaned tables or silent leaks.
   2. **Dead `.env.example` / Config Flags**: Verify whether advertised environment variables are actually read in source code or hardcoded as stubs.
   3. **Leaked Local Paths in Public Docs**: Scan `docs/`, `README.md`, and specs for local filesystem paths (`file:///C:/Users/...`, `/Users/...`, `/home/...`) pushed to public branches.
   4. **Dev Leftovers in Production Configs**: Check `tauri.conf.json`, `next.config.*`, CSP, or CORS configs for `localhost`, `127.0.0.1`, `ws://`, or wildcard dev rules.
   5. **Hot-Loop I/O & Lock Contention**: Inspect timers/1 Hz loops for repeated `Mutex` locking, full-table reads containing large blobs (e.g., Base64 images), or unbatched disk writes.
   6. **Crash Surfaces & Unbounded Growth**: Count `.unwrap()` / unchecked panics, missing error boundaries, and append-only tables lacking TTL/rollup.
   7. **Distribution Reality Check**: Cross-check claimed store/registry presence (Microsoft Store, WinGet, npm, PyPI, Chrome Web Store) and verify binary code signing vs. release artifacts.
4. **README-vs-Code Audit**: List every major feature claimed in `README.md` and mark whether real implementation exists (`Verified` / `Partial` / `Vaporware`).

### Type B — Live Web App / Portfolio / SaaS Deep Dive
1. **Run `recon.py` first** to capture HTTP status, redirect chain, security/cache headers, meta/OG/JSON-LD tags, heading outline, link topology, framework fingerprints, and `robots.txt`/`sitemap.xml` presence.
2. **Dispatch `browser` subagent** (mandatory for live web apps unless unreachable):
   - Verify above-the-fold clarity: Can a cold visitor tell what this does and for whom in 5 seconds?
   - Execute at least 2–3 core interactive journeys (navigation, search/filter, form/CTA, signup/demo flow, mobile/desktop layout checks).
   - Probe edge states: empty inputs, back-button behavior, slow/broken assets, placeholder copy (`Lorem ipsum`, dead links, `Coming soon` badges).
   - Extract verbatim headline copy, pricing/CTA wording, and concrete UX friction points as `[EVIDENCE]`.

### Type C — Article / Case Study / Design Showcase Deep Dive
1. Extract the core thesis, claimed outcomes (numbers, before/after), and methodology.
2. Audit what is **conspicuously omitted**: baseline conditions, sample size, failure modes, maintenance cost, or cherry-picked screenshots.
3. Check external links and cited artifacts to see if they actually substantiate the narrative.

---

## 3. External Peer Benchmarking SOP (Mandatory)

Never evaluate a project in a vacuum. Run 1–2 targeted `search_web` queries to locate **2–3 real peers** (direct competitors, dominant open-source alternatives, or historical precedents that solved the same problem).

Record a grounded comparison matrix covering:
- **Peer Name & Reference**: Real product/project name (and URL if verified).
- **Core Overlap**: Where it competes for the exact same user job-to-be-done.
- **Target Project's Real Delta**: What the analyzed project genuinely does differently (or fails to match).
- **Historical Lesson**: Did a precedent already prove or disprove this project's core bet?

---

## 4. Raw Fact Ledger Rules

Before entering Stage 2 (Reverse-Engineering Original Intent), assemble an internal or brief visible **Fact Ledger** following strict hygiene:
- **Separate Observation from Verdict**: Write `"Last push was 2024-03-11; 0 test files in root or tests/"` — NOT `"The project is abandoned and poorly engineered."`
- **Cross-Lingual Quote Preservation**: If the target site/repo uses a different language than the report, store the exact verbatim phrase/identifier alongside its translation (e.g., `"「今すぐ無料で試す」 (Try free now)"` or `"src/core/legacy_adapter.ts"`).
- **Record Gaps Explicitly**: If a repo is private, behind a login wall, or rate-limited, log the exact access boundary so it feeds directly into **Analysis Blind Spots** in Stage 6.
