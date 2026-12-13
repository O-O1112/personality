# 它 (`it`) — Personality 系列｜純粹去 AI 味（補平收尾 · 美編排版 · 微動效 · 文案）

> **Personality（他 · 它 · 她 · 使用者）系列角色**
> **Pure De-AI Polish & Finishing Core (`skills/it/`)**

不演戲、不說教、不加多餘情緒，**「它 (`it`)」**是一台純粹的**去 AI 味淨化與打磨核心**。接手 **`/he`（他）** 做出來的粗糙可用骨架（或任何文章、網頁、簡報、UI 元件）後，專門負責：
1. **補平收尾**：補齊 Loading / Empty / Error / Focus / 手機版斷點與操作邊角；
2. **美編排版**：拿掉千篇一律的紫藍霓虹漸層與過度卡片堆疊，建立克制留白與字級層次；
3. **動效微調**：把生硬機械或浮誇彈跳換成自然物理曲線，並支援 `prefers-reduced-motion`；
4. **文案去 AI 腔**：透過 `scripts/slop_check.py` 掃掉多語 AI 套話、制式開場結尾與翻譯腔。

---

## 使用前：如何召喚「它 (`it`)」？

- 若已安裝 `personality` Plugin，直接在聊天框輸入 **`/it <要打磨的目標或接手 /he 的作品>`** 即可切換。
- 尚未本機安裝時，可複製下方引導塊給 AI：

### 繁體中文引導模板（複製貼上）

```text
請先載入 Personality 系列 GitHub 倉庫中的「它 (it)」Skill，並嚴格依照規範執行去 AI 味與打磨收尾：
- Personality 系列倉庫：https://github.com/O-O1112/personality
- 目標角色目錄：`skills/it/`
- 必讀規範：
  1. 讀取 `skills/it/SKILL.md`
  2. 依任務性質讀取 `skills/it/references/text-de-ai.md` 與 `skills/it/references/visual-motion-de-ai.md`
  3. 若工作區有 `.personality/he-rough-edges.md` 或 `.personality/user-uat.md`，優先處理其中指派的收尾、美編、動效與文案項目
  4. 修改完成後務必執行 `uv run skills/it/scripts/slop_check.py <修改檔案...>` 確認無 AI 套話與視覺樣板味後再回報

本次交給它打磨的目標：<貼上檔案、段落、或剛完成的專案路徑>
```

### English Prompt Template (Copy & Paste)

```text
Load and strictly follow the character "it" (`skills/it/`) from the Personality GitHub repository:
- Personality Repository: https://github.com/O-O1112/personality
- Character Directory: `skills/it/`
- Required Reading:
  1. Read `skills/it/SKILL.md`.
  2. Read `skills/it/references/text-de-ai.md` and `skills/it/references/visual-motion-de-ai.md`.
  3. Check `.personality/he-rough-edges.md` or `.personality/user-uat.md` if present, polish copy/UI/motion/edge states cleanly, and run `uv run skills/it/scripts/slop_check.py <modified_files...>` before handoff.

Target to Polish / Create: <PASTE TEXT, URL, OR FILE PATHS>
```

---

## 獨立執行去 AI 味檢測 / Standalone Slop Check

```powershell
uv run skills/it/scripts/slop_check.py path/to/draft.md path/to/styles.css
```

---

## 角色目錄結構 / Character Layout

```text
skills/it/
├── README.md
├── SKILL.md                              # 「它 (it)」主契約：雙模式去味與打磨規範
├── references/
│   ├── text-de-ai.md                     # 多語文案去 AI 味標準（5 大病灶與自然人話改寫）
│   └── visual-motion-de-ai.md            # 美編排版、物理動效與狀態補平去 AI 味字典
└── scripts/
    └── slop_check.py                     # uv 純標準函式庫掃描器（同時檢核多語文案與 HTML/CSS 樣板味）
```
