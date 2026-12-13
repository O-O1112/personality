# 她 (`she`) — Personality 系列｜首席專案鑑識分析師

> **Personality（他 · 它 · 她）系列 01 號角色**
> **Principal Forensic Analyst & Reverse-Intent Extrapolation Skill (`skills/she/`)**

拋棄 AI 罐頭讚美與模稜兩可的空話。**「她 (`she`)」**專精於**深度分析與前置規劃**：
- **有作品連結（Track A 鑑識模式）**：自動依類型分流徹底偵查、對標真實競品、**逆向考古作者的真實原目的**、**向下推演二／三階演進與反證訊號**、繪製**過去→現在→未來全景時間軸**、進行 **`P0/P1/P2` 四象限正誤解剖**與**分岔式建議推演**。
- **無連結（Track B 規劃與預驗屍模式）**：對標真實同業、拆穿隱藏前提、預判未來 `P0/P1` 地雷並寫出 `.personality/she-plan.md` 交棒給 **`/he`（他）** 直接實作。

原生支援**多語言**輸出，完整報告一律**直接寫入 `.md` 檔案／Artifact**（對話區僅留精簡裁決卡與連結，不洗版），並支援**依你提供的 HTML 模板改寫**成互動式視覺報告。

---

## 使用前：如何告訴 AI 召喚「她 (`she`)」？

開新對話還沒本機安裝時，直接複製下方指令塊貼給 AI，再附上你要分析的作品連結即可。

### 繁體中文引導模板（複製貼上）

```text
請先載入 Personality 系列 GitHub 倉庫中的「她 (she)」Skill，並嚴格依照規範執行本次專案分析：
- Personality 系列倉庫：https://github.com/O-O1112/personality
- 目標角色目錄：`skills/she/`
- 必讀規範與入口：
  1. 先讀取 `skills/she/SKILL.md`
  2. 依序讀取 `skills/she/references/recon-routing.md`、`skills/she/references/analyst-discipline.md`、`skills/she/references/reverse-intent-extrapolation.md` 與 `skills/she/references/report-contract.md`
  3. 偵查階段請使用 `uv run skills/she/scripts/recon.py <目標URL> --follow-homepage` 擷取深層樹狀結構、下載統計與官網指紋；若目標為線上網站/Web App，務必另派瀏覽器工具實地操作驗證
  4. 可依專案類型參考 `skills/she/examples/` 下的審查範本（開源桌面/CLI、SaaS Web App 或跨版本覆盤 Delta）
  5. 交付前務必執行 `uv run skills/she/scripts/validate_report.py --md <報告.md> [--html <報告.html>]` 通過反 AI 腔與結構品管；完整報告一律寫入 `.md` 檔案（Artifact）以免對話洗版，對話區僅回覆 <= 15 行的精簡裁決摘要與檔案連結即可

本次任務設定：
- 要分析的作品連結：<貼上你的目標作品 URL>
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
  3. During reconnaissance, run `uv run skills/she/scripts/recon.py <TARGET_URL> --follow-homepage` for recursive tree/download/commit telemetry and homepage capture, and inspect live web apps interactively in a browser.
  4. Follow the closest domain blueprint in `skills/she/examples/` (`review-template-opensource-app.md`, `review-template-saas-webapp.md`, or `review-template-reaudit-delta.md`).
  5. Before handoff, run `uv run skills/she/scripts/validate_report.py --md <report.md> [--html <report.html>]` and verify `"ok": true`. Write the full report exclusively into a `.md` file (Artifact); keep the chat reply to a concise <= 15-line Executive Pointer Card with file links.

Task Configuration:
- Target Project URL: <PASTE_TARGET_URL>
- Prior Report for Re-Audit (Optional): <PASTE_PREVIOUS_MD_OR_SKIP>
- Output Language: <Mirror my prompt language / or specify e.g. English, zh-TW, ja>
- HTML Output: <.md file (Artifact) only / Also render interactive HTML via skills/she/resources/report-template.html / Adapt this custom HTML template: <PATH_OR_HTML>>
```

---

## 核心特色 / Key Capabilities

1. **自動依類型分流深層偵查 (`references/recon-routing.md` + `scripts/recon.py`)**
   - `GitHub / GitLab Repo`：支援 `--follow-homepage` 串聯官網偵查、遞迴 Git 目錄樹統計 (`tree_stats`)、Release 下載遙測、單人爆發度 (`commit_forensics`) 與 **7 項法醫程式碼地雷必查清單**（隱私 SQL 一致性、死 `.env`、外洩本機路徑、正式設定殘留 `localhost`、熱路徑 I/O、`.unwrap()` 集中度、簽章與上架虛實）。
   - `Live Web App / SaaS / Portfolio`：靜態指紋抓取 + 瀏覽器實地巡檢互動流程與邊界狀態。
   - `外部同類對標`：強制檢索 2–3 個真實競品或歷史先例建立對照矩陣。
2. **正經分析師「去 AI 味」與機械化品管 (`references/analyst-discipline.md` + `scripts/validate_report.py`)**
   - **BLUF 結論先行 ＋ `P0 / P1 / P2` 嚴重度分級**：開頭即給核心裁決與五維實證評分卡；失誤與定時炸彈強制區分信任致命傷 (`P0`)、規模瓶頸 (`P1`) 與表面衛生 (`P2`)。
   - **證據分級與可替換性審查**：每條論點標註 `[實證]` / `[推論]` / `[假設]`（多語自動在地化），換成別的專案還通順的廢話一律重寫。
   - **交付前機械 Linter**：透過 `scripts/validate_report.py` 自動掃描多語 AI 禁用套話、證據／嚴重度標籤與 HTML/JSON 完整性，未過即攔截重修。
3. **逆向原目的 × 向下推演 × 跨版本覆盤 (`references/reverse-intent-extrapolation.md` + `examples/`)**
   - 拆穿「對外宣稱目的」vs.「結構洩漏的真實原目的」，推演 2/3 階連鎖撞牆點與**反證訊號（Falsification Signals）**。
   - 四象限解剖 ＋ 2–3 條附帶止損觸發線的**分岔式建議推演** ＋ **分析盲區與盡職調查尖銳提問**。
   - **跨版本覆盤模式（Re-Audit / Delta Mode）**：丟入舊報告與新版本即可逐項核對分數變化、反證訊號應驗度與 `P0/P1` 修復狀態。
   - 內建 `examples/` 三套領域審查參考範本（開源桌面／CLI、線上 SaaS Web App、跨版本覆盤）供 AI 代理人快速對齊結構與寫作密度。
4. **檔案優先交付與互動 HTML v2 (`references/report-contract.md` + `resources/report-template.html`)**
   - 完整八段式報告一律直接寫入 `.md` 檔案／Artifact，對話區僅輸出 `<= 15` 行的核心裁決摘要與檔案連結。
   - 支援保留自訂 HTML 模板改寫；內建模板 v2 新增**深／淺色主題切換**、`P0/P1/P2` 嚴重度篩選徽章與**一鍵複製盡職調查提問**按鈕。

---

## Antigravity 本機安裝方式 / Local Installation

### 方法一：全系列安裝（推薦，未來 `he` / `it` 一併自動載入）

將整個 Personality 倉庫 clone 到本機任意目錄後，於 `~/.gemini/config/skills.json` 加入 `<path-to-personality>/skills`（或直接複製 `skills/she` 至全域技能資料夾）：

**Windows (PowerShell — 單一角色快速安裝)**:
```powershell
git clone https://github.com/O-O1112/personality "$env:USERPROFILE\.gemini\config\personality-repo"
Copy-Item -Recurse "$env:USERPROFILE\.gemini\config\personality-repo\skills\she" "$env:USERPROFILE\.gemini\config\skills\she"
```

**macOS / Linux (單一角色快速安裝)**:
```bash
git clone https://github.com/O-O1112/personality ~/.gemini/config/personality-repo
cp -r ~/.gemini/config/personality-repo/skills/she ~/.gemini/config/skills/she
```

### 方法二：於專案內透過 `.agents/skills.json` 掛載整個系列

將本倉庫放進專案或透過 `skills.json` 宣告 `personality/skills` 路徑即可一次載入整個系列：
```json
{
  "entries": [
    { "path": "path/to/personality/skills" }
  ]
}
```

---

## 偵查與品管腳本獨立測試 / Standalone CLI Tools

使用 `uv` 即可直接執行（純 Python 標準函式庫，無需 `pip install`）：

```powershell
# 1. 深層偵查（GitHub 倉庫 + 自動串聯官網偵查）
uv run scripts/recon.py https://github.com/O-O1112/cloudtime --max-commits 15 --follow-homepage

# 2. 報告品管 Linter（檢查 AI 禁用套話、證據/嚴重度標籤、HTML 殘留佔位符與 JSON）
uv run scripts/validate_report.py --md forensic-review-target.md --html target-forensic-report.html
```

> 若遇到 GitHub API 未認證頻率限制，可於環境變數設定 `GITHUB_TOKEN`（切勿寫死於任何檔案中）。

---

## 自訂 HTML 模板指南 / Custom HTML Template Guide

1. **對話中直接提供**：分析時直接附上你的 `.html` 模板檔案或貼上程式碼，代理人會依 `references/report-contract.md` 優先保留你的版面與樣式並改寫內容。
2. **直接替換預設模板**：覆寫 `resources/report-template.html`，並保留 `references/report-contract.md` 所列的 `{{UI_*}}`、`{{REPORT_TITLE}}` 與 `<script id="report-data" type="application/json">{{REPORT_DATA_JSON}}</script>` 插槽即可無縫切換視覺風格。

---

## 角色目錄結構 / Character Layout

```text
skills/she/
├── README.md
├── SKILL.md                                  # 角色「她 (she)」主契約與執行管線
├── examples/
│   ├── review-template-opensource-app.md     # 開源桌面/CLI/本地應用審查範本
│   ├── review-template-saas-webapp.md        # 線上 SaaS / Web App / AI 產品審查範本
│   └── review-template-reaudit-delta.md      # 跨版本覆盤 (Re-Audit / Delta) 審查範本
├── references/
│   ├── recon-routing.md                      # URL 自動分流偵查、7 項地雷清單與外部對標 SOP
│   ├── analyst-discipline.md                 # 證據分級、P0/P1/P2 嚴重度、多語反 AI 腔黑名單與紅隊自審
│   ├── reverse-intent-extrapolation.md       # 逆推原目的、向下推演、四象限、分岔推演與覆盤模式
│   └── report-contract.md                    # 檔案優先 Markdown/Mermaid 骨架與 HTML 改寫規範 (53 插槽)
├── scripts/
│   ├── recon.py                              # uv 獨立執行的深層偵查腳本（遞迴樹、下載數、官網聯查）
│   └── validate_report.py                    # uv 報告品管 Linter（反 AI 腔、標籤、HTML/JSON 檢核）
└── resources/
    └── report-template.html                  # 內建深/淺雙主題首席分析師多語互動 HTML 模板
```
