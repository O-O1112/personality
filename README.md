# Project Forensic Analyst (`project-forensic-analyst`)

> **首席專案逆向分析與盡職調查師 Skill（適用於 Antigravity）**
> **Principal Forensic Analyst & Reverse-Intent Extrapolation Skill for Antigravity**

拋棄 AI 罐頭讚美與模稜兩可的空話。只要丟入任何專案或作品連結（GitHub 倉庫、線上網站、SaaS 產品、作品集、技術文章），代理人將自動依類型分流徹底偵查、對標真實競品、**逆向考古作者的真實原目的**、**向下推演二／三階演進與反證訊號**、繪製**過去→現在→未來全景時間軸**、進行**四象限正誤解剖**，並給出附帶止損觸發線的**分岔式建議推演**。原生支援**多語言**輸出，完整報告一律**直接寫入 `.md` 檔案／Artifact**（對話區僅留精簡裁決卡與連結，不洗版），並支援**依你提供的 HTML 模板改寫**成互動式視覺報告。

---

## 使用前：如何告訴 AI 這個 GitHub 倉庫位置與使用方式？

開新對話還沒本機安裝時，請直接複製下方已填入本倉庫網址的指令塊貼給 AI，再附上你要分析的作品連結即可。

### 繁體中文引導模板（複製貼上）

```text
請先載入位於以下 GitHub 倉庫的 Antigravity Skill，並嚴格依照其中的規範執行本次專案分析：
- Skill 倉庫：https://github.com/O-O1112/project-forensic-analyst
- 必讀規範與入口：
  1. 先讀取倉庫根目錄的 `SKILL.md`
  2. 依序讀取 `references/recon-routing.md`、`references/analyst-discipline.md`、`references/reverse-intent-extrapolation.md` 與 `references/report-contract.md`
  3. 偵查階段請使用 `uv run scripts/recon.py <目標URL>` 擷取結構化硬證據；若目標為線上網站/Web App，務必另派瀏覽器工具實地操作驗證
  4. 交付規範：完整報告一律寫入 `.md` 檔案（Artifact）以免對話洗版；對話區僅回覆 <= 15 行的精簡裁決摘要與檔案連結即可

本次任務設定：
- 要分析的作品連結：<貼上你的目標作品 URL>
- 輸出語言：<預設與我提問語言一致，或指定：繁體中文 / English / 日本語>
- HTML 報告需求：<僅輸出 .md 檔案 (Artifact) ／ 同步使用預設 template 產出互動 HTML ／ 依我提供的以下 HTML 模板改寫：<貼上模板路徑或程式碼>>
```

### English Prompt Template (Copy & Paste)

```text
Load and strictly follow the Antigravity Skill at this GitHub repository before analyzing my target URL:
- Skill Repository: https://github.com/O-O1112/project-forensic-analyst
- Required Reading & Execution Order:
  1. Read `SKILL.md` at the repo root first.
  2. Read `references/recon-routing.md`, `references/analyst-discipline.md`, `references/reverse-intent-extrapolation.md`, and `references/report-contract.md`.
  3. During reconnaissance, run `uv run scripts/recon.py <TARGET_URL>` for raw evidence, and inspect live web apps interactively in a browser.
  4. Delivery rule: Write the full forensic report exclusively into a `.md` file (Artifact) to avoid flooding chat; keep the chat reply to a concise <= 15-line Executive Pointer Card with file links.

Task Configuration:
- Target Project URL: <PASTE_TARGET_URL>
- Output Language: <Mirror my prompt language / or specify e.g. English, zh-TW, ja>
- HTML Output: <.md file (Artifact) only / Also render interactive HTML via resources/report-template.html / Adapt this custom HTML template: <PATH_OR_HTML>>
```

---

## 核心特色 / Key Capabilities

1. **自動依類型分流徹底偵查 (`references/recon-routing.md` + `scripts/recon.py`)**
   - `GitHub / GitLab Repo`：拆解依賴、進入點、測試/CI、commit 節奏與 README 落差。
   - `Live Web App / SaaS / Portfolio`：靜態指紋抓取 + 瀏覽器實地巡檢互動流程與邊界狀態。
   - `外部同類對標`：強制檢索 2–3 個真實競品或歷史先例建立對照矩陣。
2. **正經分析師「去 AI 味」紀律 (`references/analyst-discipline.md`)**
   - **BLUF 結論先行**：開頭即給一句話核心裁決與五維實證評分卡。
   - **證據分級**：每條論點強制標註 `[實證]` / `[推論]` / `[假設]`（多語自動在地化）。
   - **多語反 AI 腔黑名單 + 可替換性審查**：換成別的專案還通順的廢話一律重寫。
   - **紅隊 4 題自審閘門**：防止被視覺包裝騙過或無根據苛責。
3. **逆向原目的 × 向下推演 × 分岔建議 (`references/reverse-intent-extrapolation.md`)**
   - 拆穿「對外宣稱目的」vs.「結構洩漏的真實原目的」。
   - 推演 2/3 階連鎖撞牆點並附上可觀測的**反證訊號（Falsification Signals）**。
   - 四象限解剖：**高槓桿正確點**、**核心錯誤點**、**時效性陷阱（現在對、未來錯）**、**被低估伏筆**。
   - 2–3 條**分岔式建議推演**（含二階效益、代價、第一步驗證、止損觸發線）＋ **分析盲區與盡職調查尖銳提問**。
4. **檔案優先交付與 HTML 模板改寫 (`references/report-contract.md`)**
   - 完整八段式報告（含 Mermaid 全景時間軸）一律直接寫入 `.md` 檔案／Artifact，對話區僅輸出 `<= 15` 行的核心裁決摘要與檔案連結，徹底杜絕長文洗版。
   - 若提供自訂 HTML 模板，優先保留原版型/CSS/JS 結構注入改寫；未提供時使用內建多語互動模板 `resources/report-template.html`。

---

## Antigravity 本機安裝方式 / Local Installation

### 方法一：全域安裝（推薦，任何專案對話皆自動發現）

**Windows (PowerShell)**:
```powershell
git clone https://github.com/O-O1112/project-forensic-analyst "$env:USERPROFILE\.gemini\config\skills\project-forensic-analyst"
```

**macOS / Linux**:
```bash
git clone https://github.com/O-O1112/project-forensic-analyst ~/.gemini/config/skills/project-forensic-analyst
```

### 方法二：單一專案共享 (`.agents/skills.json`)

將本倉庫放進專案（或外部目錄）後，於專案 `.agents/skills.json` 宣告路徑即可讓團隊成員自動載入：
```json
{
  "entries": [
    { "path": "path/to/skills" }
  ]
}
```

---

## 偵查腳本獨立測試 / Standalone Recon Script

使用 `uv` 即可直接執行（純 Python 標準函式庫，無需 `pip install`）：

```powershell
uv run scripts/recon.py https://github.com/astral-sh/uv --max-commits 10
uv run scripts/recon.py https://example.com
```

> 若遇到 GitHub API 未認證頻率限制，可於環境變數設定 `GITHUB_TOKEN`（切勿寫死於任何檔案中）。

---

## 自訂 HTML 模板指南 / Custom HTML Template Guide

1. **對話中直接提供**：分析時直接附上你的 `.html` 模板檔案或貼上程式碼，代理人會依 `references/report-contract.md` 優先保留你的版面與樣式並改寫內容。
2. **直接替換預設模板**：覆寫 `resources/report-template.html`，並保留 `references/report-contract.md` 所列的 `{{UI_*}}`、`{{REPORT_TITLE}}` 與 `<script id="report-data" type="application/json">{{REPORT_DATA_JSON}}</script>` 插槽即可無縫切換視覺風格。

---

## 倉庫結構 / Repository Layout

```text
project-forensic-analyst/
├── .gitignore
├── README.md
├── SKILL.md                                  # Antigravity 主契約與執行管線
├── references/
│   ├── recon-routing.md                      # URL 自動分流偵查與外部對標 SOP
│   ├── analyst-discipline.md                 # 證據分級、多語反 AI 腔黑名單與紅隊自審
│   ├── reverse-intent-extrapolation.md       # 逆推原目的、向下推演、四象限與分岔推演
│   └── report-contract.md                    # Markdown/Mermaid/Artifact 骨架與 HTML 改寫規範
├── scripts/
│   └── recon.py                              # uv 獨立執行的純標準函式庫多語 URL 偵查腳本
└── resources/
    └── report-template.html                  # 內建深色首席分析師多語互動 HTML 報告模板
```
