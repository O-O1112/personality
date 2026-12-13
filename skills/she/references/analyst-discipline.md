# Principal Analyst Discipline & Anti-AI-Slop Standards

This reference enforces the analytical rigor, epistemic honesty, and multilingual anti-slop discipline that separate a Principal Forensic Analyst report from generic AI commentary.

---

## 1. Evidence Tiering System (Mandatory Tagging)

Every non-trivial claim, hit, miss, time-bomb, and projection MUST carry one of three epistemic tags, localized into the output language:

| Meaning | English (`en`) | Traditional Chinese (`zh-TW`) | Simplified Chinese (`zh-CN`) | Japanese (`ja`) | Korean (`ko`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Directly observed in code, DOM, headers, git log, or live browser | `[EVIDENCE]` | `[實證]` | `[实证]` | `[実証]` | `[실증]` |
| Logical deduction chaining 2+ `[EVIDENCE]` points (must state chain) | `[INFERENCE]` | `[推論]` | `[推论]` | `[推論]` | `[추론]` |
| Unverified premise covering closed-source or invisible context | `[ASSUMPTION]` | `[假設]` | `[假设]` | `[仮説]` | `[가정]` |

For any other language, translate these three canonical tiers into natural, crisp analytical equivalents at the start of the report and use them consistently throughout Markdown, Mermaid notes, and HTML badges.

### Severity Tiering System (`P0 / P1 / P2` — Mandatory on Misses & Time-Bombs)
Tag every **Core Miss** and **Time-Bomb** with an explicit severity tier alongside its evidence tag so engineering/product triage is unambiguous:
- **`[P0]` Trust / Privacy / Security / Fatal Blocker**: Direct violation of stated privacy/security promises, data loss, silent corruption, or hard user-trust breach (fix before shipping or promoting).
- **`[P1]` Structural Scale / Architecture / Distribution Ceiling**: High-frequency hot-loop I/O bottlenecks, multi-instance resource spikes, lock contention, or missing distribution trust (e.g., unsigned binaries / unshipped store claims).
- **`[P2]` Surface Hygiene / Copy / UX Polish Defect**: Non-fatal copy mismatches, stale docs, minor broken links, or localization slips.

---

## 2. Multilingual Anti-AI-Slop Blacklist

Reject the four classic AI failure modes:
1. **Compliment Sandwich**: Opening with empty praise before timidly offering "areas for improvement."
2. **Hedging Soup**: Stacking qualifiers ("potentially", "could perhaps", "worth considering") until no falsifiable claim remains.
3. **Generic Potential Fluff**: Describing any project as "innovative," "intuitive," or "showing great promise."
4. **Artificial Both-Sidesism**: Treating fatal flaws and minor strengths as symmetric "pros and cons."

### Language-Specific Banned Phrases

| Language | Banned AI Clichés (Never Emit) |
| :--- | :--- |
| **English** | `delve into`, `testament to`, `game-changer`, `seamless experience`, `clean and intuitive UI`, `shows great potential`, `room for improvement`, `in conclusion`, `robust and scalable`, `stands out in today's fast-paced landscape` |
| **繁體中文** | `展現出極大潛力`、`介面簡潔直觀`、`總而言之`、`值得注意的是`、`不可否認的是`、`仍有進步空間`、`賦能`、`打造無縫體驗`、`兼具美感與實用性`、`整體而言表現亮眼` |
| **简体中文** | `展现出巨大潜力`、`界面简洁直观`、`总而言之`、`值得注意的是`、`不可否认的是`、`仍有提升空间`、`赋能`、`打造无缝体验`、`整体表现亮眼` |
| **日本語** | `非常に魅力的`、`さらなる発展が期待される`、`シームレスな体験`、`直感的でわかりやすいUI`、`総じて`、`注目に値する`、`ポテンシャルを秘めている` |

### Rewrite Standard (Before -> After)

- **Bad (AI Slop)**: *"The project features a clean and intuitive interface and shows strong potential, though scalability could be improved."*
- **Good (Principal Analyst)**: *"`[EVIDENCE]` The landing view (`index.html`) exposes only a single URL input and 3 preset filters with zero onboarding modals, keeping cold-start friction near zero. `[INFERENCE]` However, client-side state lives inside one 900-line unchunked bundle with no worker isolation, meaning batch datasets above ~5,000 rows will freeze the main thread."*

---

## 3. The Swappability Test (Mandatory Self-Check)

Before keeping any bullet point in the report, run this mental filter:

> **"If I swap the project name in this sentence for an unrelated calendar app or CLI tool, does the sentence still sound valid?"**

- If **YES** -> The sentence has zero forensic density. Delete it or rewrite it by binding at least one concrete artifact: a file path, symbol name, verbatim UI quote, HTTP header, commit pattern, or named external peer.
- If **NO** -> Keep it.

---

## 4. BLUF Verdict & 5-Dimension Evidence-Backed Scorecard

### Verdict Taxonomy (Choose One Explicitly — Never Fence-Sit)
Localize the chosen verdict label cleanly into the output language:
- **HIGH-CONVICTION COMPOUNDER**: True problem, aligned execution, compounding structural edge.
- **RIGHT PROBLEM, MISALIGNED EXECUTION**: Real pain point, but architecture/UX/scope is fighting the original intent.
- **POLISHED SOLUTION IN SEARCH OF A PROBLEM**: High surface craft masking weak differentiation or synthetic demand.
- **HIGH-POTENTIAL WITH TICKING TIME-BOMB**: Works today, but current inertia guarantees a severe scaling/maintenance/market wall.
- **FRAGILE PROTOTYPE / STALLED BET**: Unfinished core loop, abandoned cadence, or superseded by baseline peers.

### 5-Dimension Scorecard (1–10 Scale)
Every dimension MUST cite specific `+` (credit) and `-` (deduction) evidence:

| Dimension | What It Measures |
| :--- | :--- |
| **1. Problem Reality** | Is the underlying pain genuine and frequent, or an invented showcase excuse? |
| **2. Intent Alignment** | Do the actual architecture and UX serve the true genesis problem, or drift into vanity features? |
| **3. Execution Craft** | Code hygiene, error boundaries, edge-state handling, latency, copy precision (not mere visual polish). |
| **4. Evolution Scalability** | What happens at 10x usage, 10x data, or 6 months of feature additions? |
| **5. Defensibility / Delta** | Real edge over the 2–3 benchmarked peers vs. commodity wrapper easily replicated in a weekend. |

---

## 5. Pre-Delivery 4-Question Red-Team Self-Audit Gate & Mechanical Linter

Before emitting the final report, interrogate your own draft silently:
1. **Packaging Bias Check**: Did sleek typography, dark-mode gradients, or trendy tech buzzwords trick me into grading execution higher than the core value justifies?
2. **Context Fairness Check**: For every "Core Miss" I wrote, is it genuinely an error—or actually the smartest MVP trade-off given the creator's visible time/team constraints? (If the latter, reclassify as a *Time-Bomb* or omit from Misses.)
3. **Evidence Traceability Check**: Can every sharp criticism point directly to a recorded `[EVIDENCE]` observation or explicit `[INFERENCE]` chain? Strip out ungrounded cynicism just as ruthlessly as ungrounded praise.
4. **30% Compression Check**: If I cut 30% of the draft's word count right now, does the report become sharper? Remove repetitive transitions, restatements of obvious facts, and throat-clearing intros.

After saving the report file(s), run the mechanical linter (resolving `<skill_dir>` from the loaded `SKILL.md` parent directory: `uv run "<skill_dir>/scripts/validate_report.py" --md <report.md> [--html <report.html>]`) and resolve every reported error before replying to the user.
