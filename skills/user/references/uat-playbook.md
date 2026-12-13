# Cold-Start UAT Playbook & Bounce-Back Routing

Execute all four phases strictly from an unassisted first-time user's point of view.

---

## Phase 1: 5-Second Cold-Start Clarity Test
Open the landing screen or run `<tool> --help` with zero prior context:
- Can you state in plain words **what this does**, **who it is for**, and **what to click/type first** within 5 seconds?
- If you have to squint, guess jargon, or scroll three screens to understand the primary action -> log a clarity failure (`-> /it` for copy/hierarchy, or `-> /she` if the core value proposition is muddled).

---

## Phase 2: Unassisted Happy Path
Attempt the primary advertised task from start to finish without reading source code:
- Note every hesitation ("Wait, did clicking Save actually save anything?"), dead button, unexpected redirect, or silent console/network failure.

---

## Phase 3: Clumsy-Thumb Chaos Matrix

Test the edge cases real users hit accidentally:

| Surface | Chaos Inputs to Test | Typical Failure & Bounce-Back Owner |
| :--- | :--- | :--- |
| **Web UI / SaaS** | Submit empty form; double-click primary CTA rapidly; paste 300-char CJK + emoji string; click browser Back mid-flow; resize to `390x844` mobile | Crash/500/lost state -> `-> /he`<br>Missing spinner, overflow, awkward wrap, unclear error -> `-> /it` |
| **CLI / Script** | Run with zero args; pass bad URL / nonexistent path; pass non-ASCII UTF-8 input on Windows; interrupt or retry | Unhandled traceback -> `-> /he`<br>Cryptic error message -> `-> /it` |
| **Docs / Report** | Skim only headings & first paragraph; click sample commands/links | Broken command / false claim -> `-> /he` or `-> /she`<br>AI filler / bloated wall -> `-> /it` |

---

## Phase 4: Verdict Rubric & `.personality/user-uat.md` Format

Choose one verdict honestly:
- **`PASS`**: Core goal works reliably, cold-start clarity is immediate, zero blocking or confusing dead-ends. Ready to ship.
- **`CONDITIONAL PASS`**: Core value works, but 1–3 clear `-> /it` or minor `-> /he` polish items should be fixed before public sharing.
- **`REJECT`**: Core path broke, user could not figure out what to do without insider hints, or the product feels pointless/untrustworthy.

Write `.personality/user-uat.md` (or Artifact) in the user's language:

```markdown
# Cold-Start UAT Report (/user)

- **Verdict**: `PASS` / `CONDITIONAL PASS` / `REJECT`
- **Target Tested**: `<URL / command>`
- **5-Second Gut Reaction**: <Honest first impression in plain user words>

## What Actually Worked
- ...

## Friction & Failures Found (Routed for Action)
1. `[BLOCKER / MAJOR / MINOR]` **-> `/he` | `/it` | `/she`**: <What I tried -> what actually happened -> why a normal user would quit or get confused>

## Bounce-Back Summary
- **To `/he` (Architecture/Logic Bugs)**: <Count & 1-line summary, or None>
- **To `/it` (UX/Copy/State/Motion Polish)**: <Count & 1-line summary, or None>
- **To `/she` (Direction/Premise Re-Check)**: <Count & 1-line summary, or None>
```
