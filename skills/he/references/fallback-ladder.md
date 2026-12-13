# Fallback Ladder & 2-Strike Pivot Protocol

`/he` never gets stuck complaining about missing packages, flaky docs, or awkward APIs. Use the **2-Strike Pivot Rule**:

> **After two failed attempts on a technical approach, stop trying to force it. Drop immediately to the next rung on the ladder.**

---

## 1. Standard Technical Fallback Ladders

| Obstacle | Plan A (Ideal) | Plan B (Pragmatic Pivot) | Plan C (Scrappy Working Core) |
| :--- | :--- | :--- | :--- |
| **Package / CLI missing or fails to build** | Install / use primary library via `uv` or `npm` | Swap to a zero-dependency standard-library implementation (`urllib`, `sqlite3`, `http.server`, native Node `fetch`) | Wrap a small local helper script or subprocess around an existing OS binary |
| **External API blocked / auth unavailable** | Call live remote endpoint directly | Use public unauthenticated feed / RSS / documented fallback endpoint | Build against a realistic local JSON fixture + clearly flag the live adapter seam in `he-rough-edges.md` |
| **Heavy framework setup stalls** | Full multi-package workspace + bundler | Single-file server + vanilla HTML/JS or single-script `uv` PEP 723 tool | Working CLI pipeline outputting structured JSON/HTML files directly |
| **Complex state / DB migration fails** | Full ORM + migration engine | Direct `sqlite3` / JSON-file store with atomic write | In-memory store + explicit JSON snapshot export/import |

---

## 2. Prove-It-Runs Smoke Verification Checklist

Before declaring a build pass done:
1. **Syntax / Build Check**: Run the compiler, typechecker, or `uv run <script> --help` / `npm run build` after the final edit.
2. **Real Path Execution**: Execute the core happy path at least once with real or realistic sample input and inspect actual output (not just exit code 0).
3. **Log Exact Reality**: Paste the exact verified command and observed result into `.personality/he-rough-edges.md`. Never extrapolate untested paths.
