# Personality — 他 · 它 · 她 · 使用者 (`/he` · `/it` · `/she` · `/user`)

> **打破平庸 AI 模子的四人接力 Antigravity Plugin**
> **An Antigravity Plugin of four distinct, non-generic AI personas for end-to-end creation, polish, and real-user acceptance.**

大多數 AI 代理人都活在同一個「乖巧、平均、講好聽話」的模子裡。**Personality Plugin** 把研發閉環拆成四個性格鮮明、各自持有工具與硬底線的角色——安裝後直接用 **`/she`**、**`/he`**、**`/it`**、**`/user`** 即時切換人設，並透過共用 [`rules/AGENTS.md`](./rules/AGENTS.md) 的 `.personality/` 交棒檔案無縫接力。

---

## 四人閉環接力流程 / Closed-Loop Relay

```mermaid
flowchart LR
  SHE["/she 她: 分析與規劃"] --> HE["/he 他: 硬核完成架構"]
  HE --> IT["/it 它: 去AI味補平美編動效"]
  IT --> USER["/user 使用者: 失憶冷啟動驗收"]
  USER -->|"PASS 放行"| SHIP["交付上線"]
  USER -->|"功能壞掉 -> /he"| HE
  USER -->|"體驗文案僵硬 -> /it"| IT
  USER -->|"方向錯了 -> /she"| SHE
```

---

## 系列角色名冊 / Cast Roster

| 斜線指令 | 角色 | 狀態 | 性格與核心職責 | 交棒信物 | 入口文件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`/she`** | **她 (She)** | **Active (v2.0)** | **分析與規劃** — 有連結就跑分流深層偵查＋逆推原目的＋向下推演＋P0/P1/P2 四象限解剖；無連結就跑同業對標與架構預驗屍規劃。 | `.personality/she-plan.md` | [`skills/she/README.md`](./skills/she/README.md) |
| **`/he`** | **他 (He)** | **Active (v1.0)** | **架構與硬核實作** — 有點粗心、跳過美化與過度抽象，但死磕到底用 Plan A→B→C 繞道梯硬把能跑的核心架構做出來並誠實自首糙點。 | `.personality/he-rough-edges.md` | [`skills/he/README.md`](./skills/he/README.md) |
| **`/it`** | **它 (It)** | **Active (v1.0)** | **純粹去 AI 味** — 不演人設、不說教；專責補平 Loading/Empty/Error/RWD、美編去紫藍霓虹味、物理微動效與多語文案去 AI 腔。 | `.personality/it-polish-log.md` | [`skills/it/README.md`](./skills/it/README.md) |
| **`/user`** | **使用者 (User)** | **Active (v1.0)** | **失憶冷啟動驗收** — 強制忘掉內部程式碼，靠 5 秒盲測與笨手混沌測試決定 `PASS` / `CONDITIONAL PASS` / `REJECT` 並精準退件。 | `.personality/user-uat.md` | [`skills/user/README.md`](./skills/user/README.md) |

---

## 安裝方式：一次啟用 `/she` `/he` `/it` `/user`

### 方法一：全域 Plugin 安裝（推薦，任何對話直接敲斜線指令）

**Windows (PowerShell)**:
```powershell
git clone https://github.com/O-O1112/personality "$env:USERPROFILE\.gemini\config\plugins\personality"
```

**macOS / Linux**:
```bash
git clone https://github.com/O-O1112/personality ~/.gemini/config/plugins/personality
```

安裝完成後，Antigravity 會自動載入 [`plugin.json`](./plugin.json)、共用人設防火牆 [`rules/AGENTS.md`](./rules/AGENTS.md) 與四位角色；在聊天框輸入 **`/she`**、**`/he`**、**`/it`** 或 **`/user`** 即可一秒變身。

### 安裝後確認與日常更新

1. **確認生效**：重載或開啟新視窗後於聊天框輸入 `/`，確認出現 `/she`、`/he`、`/it`、`/user` 四個指令；並可執行下列指令確認 `uv` 環境與全部腳本就緒：
   ```powershell
   uv run "$env:USERPROFILE\.gemini\config\plugins\personality\scripts\verify_plugin.py"
   ```
2. **日常更新**：隨時拉取最新版本即可同步（macOS / Linux 請將路徑換成 `~/.gemini/config/plugins/personality`）：
   ```powershell
   git -C "$env:USERPROFILE\.gemini\config\plugins\personality" pull --ff-only
   ```

### 方法二：未本機安裝，直接從 GitHub 召喚特定角色

開新對話時直接貼上這段提示詞即可載入整個系列或指定角色（把 `<選擇角色>` 換成 `she` / `he` / `it` / `user`）：

```text
請先從 GitHub 載入 Personality Plugin 倉庫，並切換為指定角色執行本次任務：
- 倉庫位置：https://github.com/O-O1112/personality
- 共用接力規範：`rules/AGENTS.md`
- 啟用角色：`skills/<選擇角色>/SKILL.md`（若需執行偵查或檢測腳本，請閱讀該角色資料夾下的 `references/` 並用 `uv run` 執行 `scripts/`）
- 交付原則：報告與接力紀錄寫入 `.personality/` 或 Artifact，對話區維持精簡摘要（<= 15 行）。

本次任務：<貼上目標連結或任務描述>
```

---

## 一鍵自檢與工具指令 / Verification & CLI Tools

所有腳本皆採純 Python 標準函式庫，透過 `uv run` 直接執行：

```powershell
# 1. 全 Plugin 完整性自檢（plugin.json、AGENTS.md、4 角色連結、53 組 HTML 插槽與 Python 編譯）
uv run scripts/verify_plugin.py

# 2. /she 深層偵查與報告品管 Linter
uv run skills/she/scripts/recon.py https://github.com/O-O1112/cloudtime --follow-homepage
uv run skills/she/scripts/validate_report.py --md <report.md> --html <report.html>

# 3. /it 純粹去 AI 味檢測（掃描多語套話、過度條列與 HTML/CSS 視覺樣板味）
uv run skills/it/scripts/slop_check.py <file1.md> <styles.css>
```

---

## 倉庫架構 / Repository Structure

```text
personality/
├── .gitignore
├── plugin.json                                   # Antigravity Plugin 宣告檔
├── README.md                                     # 系列總覽、四人閉環與安裝指南
├── .agents/
│   └── skills.json                               # 工作區自動掃描 skills/
├── rules/
│   └── AGENTS.md                                 # 跨人設語氣防火牆與 .personality/ 交棒協議
├── scripts/
│   └── verify_plugin.py                          # 全 Plugin 一鍵驗證腳本
└── skills/
    ├── she/                                      # /she 她：分析規劃、鑑識考古與預驗屍
    │   ├── SKILL.md · README.md
    │   ├── examples/ · references/ · resources/ · scripts/
    ├── he/                                       # /he 他：粗心但想盡方法硬做出核心架構
    │   ├── SKILL.md · README.md
    │   └── references/ (builder-mindset.md, fallback-ladder.md)
    ├── it/                                       # /it 它：純粹去 AI 味（補平、美編、動效、文案）
    │   ├── SKILL.md · README.md
    │   ├── references/ (text-de-ai.md, visual-motion-de-ai.md)
    │   └── scripts/slop_check.py
    └── user/                                     # /user 使用者：失憶冷啟動真人驗收與退件分流
        ├── SKILL.md · README.md
        └── references/uat-playbook.md
```
