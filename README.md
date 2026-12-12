# Personality — 他 · 它 · 她

> **為 AI 代理人注入鮮明靈魂、反 AI 罐頭味與領域專業紀律的 Antigravity Skill 系列**
> **An Antigravity Skill series crafting distinct, evidence-bound, non-generic AI personas (`he` · `it` · `she`).**

大多數 AI 代理人都活在同一個「乖巧、平均、滿嘴安全廢話」的模子裡。**Personality 系列**把每一套專業行為準則打造成一位性格鮮明、有自己工具箱與硬底線的「角色」——讓代理人一載入就知道自己是誰、該做哪些一般 AI 絕對想不到的事，並用機械化品管守住產出水準。

---

## 系列角色名冊 / Cast Roster

| 代號 / Skill Name | 角色稱謂 | 狀態 | 專職定位與核心能力 | 入口文件 |
| :--- | :--- | :--- | :--- | :--- |
| **`she`** | **她 (She)** | **Active (v2.0)** | **首席專案鑑識分析師** — 收到作品連結後依類型分流深層偵查（Repo 遞迴樹／下載數／7 項程式碼地雷 ＋ 實機瀏覽器巡檢 ＋ 外部同業對標）、逆向考古作者真實原目的、二／三階向下推演與反證訊號、過去→現在→未來 Mermaid 時間軸、`P0/P1/P2` 四象限正誤解剖、分岔式建議推演、跨版本覆盤（Re-Audit）、機械反 AI 腔 Linter、檔案優先 `.md` 交付與模板改寫互動 HTML。 | [`skills/she/README.md`](./skills/she/README.md) |
| **`he`** | **他 (He)** | *Planned* | 系列籌備中（Coming Soon） | — |
| **`it`** | **它 (It)** | *Planned* | 系列籌備中（Coming Soon） | — |

---

## 快速開始：在對話中直接召喚「她 (`she`)」

尚未本機安裝時，直接複製以下提示詞給任何支援讀取 GitHub／工具的 AI 代理人即可啟動：

### 繁體中文引導模板（複製貼上）

```text
請先載入 Personality 系列 GitHub 倉庫中的「她 (she)」Skill，並嚴格依照規範執行本次專案分析：
- Personality 系列倉庫：https://github.com/O-O1112/personality
- 目標角色目錄：`skills/she/`
- 必讀規範與入口：
  1. 先讀取 `skills/she/SKILL.md`
  2. 依序讀取 `skills/she/references/recon-routing.md`、`skills/she/references/analyst-discipline.md`、`skills/she/references/reverse-intent-extrapolation.md` 與 `skills/she/references/report-contract.md`
  3. 偵查階段請使用 `uv run skills/she/scripts/recon.py <目標URL> --follow-homepage` 擷取硬證據；若目標為線上網站/Web App，務必另派瀏覽器工具實地操作驗證
  4. 可參考 `skills/she/examples/` 下的領域審查範本，交付前執行 `uv run skills/she/scripts/validate_report.py --md <報告.md> [--html <報告.html>]`
  5. 完整報告一律寫入 `.md` 檔案（Artifact），對話區僅回覆 <= 15 行的精簡裁決摘要與檔案連結

本次任務設定：
- 要分析的作品連結：<貼上目標 URL>
- 若為跨版本覆盤（選填）：<貼上舊版鑑識報告路徑或內容>
- 輸出語言：<預設與我提問語言一致，或指定：繁體中文 / English / 日本語>
- HTML 報告需求：<僅輸出 .md 檔案 (Artifact) ／ 同步使用預設 template 產出互動 HTML ／ 依我提供的以下 HTML 模板改寫：<貼上模板路徑或程式碼>>
```

### English Prompt Template (Copy & Paste)

```text
Load and strictly follow the character "she" (`skills/she/`) from the Personality GitHub repository before analyzing my target URL:
- Personality Repository: https://github.com/O-O1112/personality
- Character Directory: `skills/she/`
- Required Reading & Execution Order:
  1. Read `skills/she/SKILL.md` first.
  2. Read `skills/she/references/recon-routing.md`, `skills/she/references/analyst-discipline.md`, `skills/she/references/reverse-intent-extrapolation.md`, and `skills/she/references/report-contract.md`.
  3. Run `uv run skills/she/scripts/recon.py <TARGET_URL> --follow-homepage` for raw telemetry, and inspect live web apps interactively in a browser.
  4. Reference the matching blueprint in `skills/she/examples/`, then run `uv run skills/she/scripts/validate_report.py --md <report.md> [--html <report.html>]` before handoff.
  5. Write the full report exclusively into a `.md` file (Artifact) and keep the chat reply to a concise <= 15-line Executive Pointer Card with file links.

Task Configuration:
- Target Project URL: <PASTE_TARGET_URL>
- Prior Report for Re-Audit (Optional): <PASTE_PREVIOUS_MD_OR_SKIP>
- Output Language: <Mirror my prompt language / or specify e.g. English, zh-TW, ja>
- HTML Output: <.md file (Artifact) only / Also render interactive HTML via skills/she/resources/report-template.html / Adapt this custom HTML template: <PATH_OR_HTML>>
```

---

## 本機安裝整個系列 / Install the Series

### 方法一：全系列掛載（推薦，未來新增 `he` / `it` 可一鍵 `git pull` 同步）

1. Clone 本倉庫到本機固定目錄（例如 `~/.gemini/config/personality`）：
   ```powershell
   git clone https://github.com/O-O1112/personality "$env:USERPROFILE\.gemini\config\personality"
   ```
2. 在 `~/.gemini/config/skills.json` 中註冊整個系列的 `skills` 目錄（或把 `skills/*` 複製到 `~/.gemini/config/skills/`）：
   ```json
   {
     "entries": [
       { "path": "~/personality/skills" }
     ]
   }
   ```
   *(請依實際 clone 路徑填寫，例如 Windows 可寫 `C:/Users/<你的帳號>/.gemini/config/personality/skills`)*

### 方法二：開箱即用的工作區探索

本倉庫根目錄已內建 [`.agents/skills.json`](./.agents/skills.json)，只要在 Antigravity 中將 `personality` 設為 **Active Workspace**，整個 `skills/` 下的所有角色就會自動載入。

---

## 倉庫架構 / Repository Structure

```text
personality/
├── .gitignore
├── .agents/
│   └── skills.json            # 宣告掃描 skills/ 目錄，支援開箱即載入全系列角色
├── README.md                  # Personality（他 · 它 · 她）系列總覽與召喚指南
└── skills/
    └── she/                   # 01 號角色：她 (She) — 首席專案鑑識分析師 (v2.0)
        ├── README.md
        ├── SKILL.md
        ├── examples/          # 開源應用 / SaaS Web App / 跨版本覆盤範本
        ├── references/        # 偵查 SOP、反 AI 味紀律、逆推演算法與交付契約
        ├── resources/         # 深/淺雙主題多語互動 HTML 報告模板
        └── scripts/           # recon.py 與 validate_report.py (純標準函式庫 uv 工具)
```
