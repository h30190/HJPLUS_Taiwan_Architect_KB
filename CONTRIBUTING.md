# 歡迎加入！一起來建這個知識庫

感謝你想要參與貢獻。不管你是資深建築師、學生、還是教職同仁，這裡都歡迎你。我們把這個專案想像成一個大家一起種的花園，你種一棵花、澆一片土，它都能開得更好。

## 兩種貢獻方式

### 自己動手（建議用 AI 輔助）

用 **貢獻者 PR 工作流程技能**（`contributor-pr-workflow/SKILL.md`）引導你從頭到尾：

1. 讓 AI 讀取該技能，它會一步步帶你走
2. 從 clone/fetch 開始 → 建立分支 → 複製樣板 → 寫檔 → 自我驗證 → 送 PR
3. 每個階段都有檢查閘，不會漏掉結構、frontmatter、index.md 等常見問題

直接對 AI 說：「**用 contributor-pr-workflow 技能帶我送一個新技能 PR**」

### 不熟 Git？用講的就好

上面步驟一個都不會也沒關係——開一則 **[知識/經驗投稿](../../issues/new?template=knowledge.yml)** 就可以了：把你的經驗用自己的話寫下來（就像跟同事聊案子那樣），格式、分類、雙語整理全部交給維護者。很多最有價值的知識是「經歷過才知道」的實務經驗，這種東西本來就沒有標準格式，先寫下來最重要。

如果你已經會開 PR，但拿不準格式規則，也**直接送出來就好**——照這個專案一直以來的慣例，維護者會在合併後幫忙整理格式，你的名字會完整留在貢獻紀錄裡。

## 目錄長怎樣

每個主題（技能）的完整結構如下：

```text
分類名稱（繁體中文）
└── 子類別（繁體中文）
    └── 公開招標（中文知識入口，人類直覺找尋）
        ├── domain.md             ← 人類打開此資料夾第一眼看到的中文說明
        ├── 參考資料/              ← 人類使用的圖片、範本等附件（可選）
        │   └── README.md
        └── public-bidding/       ← AI 識別技能資料夾（小寫英文）
            ├── SKILL.md          ← 主檔案（全大寫，給 AI 讀，英文）
            ├── references/       ← 參考文件（法規條文、技術規格等，可選）
            │   └── README.md
            ├── scripts/          ← 執行腳本（Python、Bash 等，可選）
            │   └── README.md
            └── assets/           ← AI 技能用的圖片、範本等非文字資源（可選）
                └── README.md
```

### 雙層架構命名規則

> **上層中文資料夾（給人類）：讓台灣使用者直覺找到知識。**
> **下層英文資料夾（給 AI）：符合 Agent Skills 標準，讓 AI 自動識別。**

| 層級 | 格式 | 範例 |
|------|------|------|
| 分類 | 繁體中文 | `公共工程/` |
| 子分類 | 繁體中文 | `公開招標/` |
| **知識入口** | **繁體中文** | **`排煙窗法規檢討/`** |
| **AI 技能** | **小寫英文 + 連字號** | **`smoke-exhaust-review/`** |

| 狀態 | 範例 |
|------|------|
| ✅ 正確 | `公共工程/公開招標/domain.md` (人類入口) |
| ✅ 正確 | `公共工程/公開招標/public-bidding/SKILL.md` (AI 技能) |
| ❌ 錯誤 | `公共工程/公開招標/assets/skill.md` (AI 找不到) |

如果你用中文建立了資料夾，AI 會自動幫你將最底層的技能資料夾改為英文並告知你已轉換。

> **AI 技能資料夾名稱必須是英文翻譯，不可使用中文拼音。**

| 狀態 | 範例 | 說明 |
|------|------|------|
| ✅ 正確 | `building-area-review/` | 英文翻譯 |
| ✅ 正確 | `smoke-exhaust-review/` | 英文翻譯 |
| ❌ 錯誤 | `jian-zhu-mian-ji/` | 中文拼音 |
| ❌ 錯誤 | `pai-yan-she-bei-shen-cha/` | 中文拼音 |

### 建立新技能的正確步驟

1. **複製知識樣板**：將 `知識樣板/` 整個資料夾複製到目標位置。
2. **資料夾改名（中文）**：將複製後的資料夾**改名為中文**（例如 `公開招標` 或 `排煙窗法規檢討`）。
   - 這是人類瀏覽的入口，必須使用直覺的中文命名。
3. **填寫 `domain.md`**：在資料夾根目錄填寫 `domain.md`（繁體中文說明）。
   frontmatter 只放 `type: Knowledge Entry` 與 `title`（與 `# H1` 一致），不要放 `name`、`metadata` 等技能欄位。
   - 這是人類打開資料夾後第一眼看到的內容。
4. **子資料夾改名（英文）**：進入內部的 `skill-name-hyphenated/`，將其**改名為英文**（例如 `public-bidding` 或 `smoke-exhaust-review`）。
   - 這是給 AI 識別的技能層，必須符合 Agent Skills 標準（小寫英文 + 連字號）。
5. **填寫 `SKILL.md`**：在英文資料夾內填寫 `SKILL.md`（英文指令與 Frontmatter）。
   - `SKILL.md` 的 `name` 必須與資料夾名稱**完全一致**。
6. **刪除不需要的子資料夾**：如果技能不需要 `scripts/`、`assets/` 或 `references/`，直接刪掉即可。
7. **更新父層 `index.md`**：如果上層目錄有 `index.md`，在 `## Skills` 下新增一筆新技能的連結。
   如果上層目錄還沒有 `index.md` 但已包含多個子條目，請依照 [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) 格式建立一份。

### SKILL.md 的 Frontmatter 規則

每個 SKILL.md 開頭必須有 YAML frontmatter（`---` 包起來）：

```yaml
---
type: Skill
name: skill-name-hyphenated
description: "This skill should be used when [具體觸發情境]。"
license: CC-BY-SA-4.0
compatibility: claude-code,opencode,agent-skills
sources:
  - id: btr-33
    resource: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0070115
    title: 建築技術規則建築設計施工編 §33
    last_modified: 2024-03-14
metadata:
  audience: architects
  region: taiwan
  class: C
  status: draft
  data-currency: "YYYY-MM-DD"
---
```

| 欄位 | 規則 |
|------|------|
| `type` | **必填**，固定為 `Skill`（OKF v0.3 §3.2/§4.1 要求每份概念文件都要有 `type`） |
| `name` | **必填**，1-64 字，小寫英文數字 + 單連字號，不能以 `-` 開頭或結尾，必須與資料夾名稱一致 |
| `description` | **必填**，1-1024 字，必須包含具體觸發情境，讓 AI 知道何時呼叫此技能 |
| `sources` | **新技能必填**，每筆需有 `id` 與 `resource`；正文用 `[^id]` 註腳標註是哪一句話引用了它 |
| `license` | 可選，授權聲明 |
| `compatibility` | 可選，相容性宣告 |
| `verified` | 建議填，格式 `- { by: human:<GitHub 帳號>, at: YYYY-MM-DDT00:00:00Z }`；`metadata.status` 為 `unverified` 時**不要寫這個欄位**，OKF 就是以「沒有 `verified`」表示未查證 |
| `status`（頂層） | 可選，只能是 `draft`／`stable`／`deprecated`。**不要填 `verified`／`unverified`**，那是 `metadata.status` 的值域 |
| `stale_after` | 可選，`YYYY-MM-DD`，僅在確實有失效日期時填 |
| `metadata.class` | **必填**，`A`／`B`／`C`（分類定義見下表） |
| `metadata.status` | 可選，`verified`（數值已逐條查證）／`unverified`（數值未查證，AI 引用前必重查）／`draft`（骨架） |
| `metadata.data-currency` | 建議填，`"YYYY-MM-DD"`——最後一次查證來源的日期 |
| `metadata`（其他 key） | 可選，key-value 擴充欄位 |

送出 PR 前請執行 `python scripts/validate_okf.py`，必須回報 0 errors。

### 技能分類與特殊要求

| 分類 | 說明 | 特殊要求 |
|------|------|----------|
| **A 類通用** | 國際標準，無需台灣適配 | 無特殊要求 |
| **B 類適配** | 國際規範 → 台灣適配 | 在美國/國際規範區塊前加上 `<!-- TODO: Taiwan adaptation needed -->` |
| **C 類台灣法規** | 台灣法規，MCP 工具對接 | 必須包含 MCP 工具呼叫範例（`taiwan-building-code_search_building_code`、`pcc-downloader` 等） |

### 雙語檔案對照

| 檔案 | 語言 | 用途 |
|------|------|------|
| **SKILL.md** | 英文 | 給 AI 讀，定義核心步驟、技術規格、MCP 工具呼叫 |
| **domain.md** | 繁體中文 | 給人讀，說明使用情境、學習目標、實務應用 |

我們目前的八大分類架構：

| 分類 | 說明 | 目前有幾篇 |
|------|------|-----------|
| 建築設計與規劃 | 設計理論、建築基礎 | 5 |
| 專業複委託 | 材料設備、結構系統、機電系統 | 4 |
| 建築性能 | 採光、隔音、永續、計算工具 | 4 |
| 建築法規 | 消防、容積、施組、無障礙 | 5 |
| 專案管理 | 時程、預算、風險管理等 | 8 |
| 經營管理 | 契約、行銷、證照管理等 | 11 |
| 建築施工與材料 | 待擴充 | 0 |
| 建築執照 | 待擴充 | 0 |

不知道從哪裡開始？看看哪些資料夾還是空的，或者哪一篇只有英文版沒有中文版，這些都是可以動手的地方。

## 寫文件的小提醒

- **不用一次寫一篇大作**：改一個錯字、補一句說明，都算數。
- **語氣自然就好**：不要寫得太像公文，用你跟同事討論工程的語氣來寫就可以了。
- **記得附上來源連結**：如果是引用法規、標準、或是別人寫的資料，請附上連結，這樣其他人查閱時會更方便。
- **保持雙語對齊**：如果你修改了 SKILL.md，domain.md 記得也要跟著更新。
- **SKILL.md 保持精簡**：建議控制在 500 行以內，詳細法規條文或參考資料請放進 `references/` 資料夾。
- **B 類技能不要刪除 TODO 標記**：`<!-- TODO: Taiwan adaptation needed -->` 是提醒待完成的台灣適配，完成後才能移除。
- **C 類技能必須有 MCP 範例**：包含 `taiwan-building-code_search_building_code` 等工具呼叫範例，方便 AI 對接官方資料庫。
- **勿手動編輯自動產生檔**：`docs/data.json`（首頁資料）由 CI 於部署時經 `scripts/update_landing_page.py` 自動重產，**請勿手動編輯或納入 PR**（已列入 `.gitignore`）；README 底部 `<!-- COUNT -->` 技能計數則由 `scripts/update_readme_counts.py` 維護，同樣不需手改。

## 品質檢查清單（送 PR 前自己過一遍）

這份清單來自知識庫的方法論層（`raw/建築顧問方法論/`），目的是避免「AI 自信地引用錯數字」：

- [ ] **規範性數值必附條號**：尺寸、比例、金額、罰則，每個數字都要有法源條號。**沒有條號的罰則或門檻金額，寧可不寫**——寫了 AI 會當事實引用。
- [ ] **附查證日期**：frontmatter 填 `data-currency: "YYYY-MM-DD"`，正文有 Data Currency 段說明來源與變動風險。
- [ ] **`metadata.class` 必填**：A（國際通用）／B（國際適配）／C（台灣法規）。
- [ ] **誠實標示狀態**：數值沒逐條查證就標 `status: unverified`，不要假裝查過。解不掉的點寫進「To Verify」段，不要默默省略。
- [ ] **查重疊、互連結**：搜尋 `raw/` 有沒有主題重疊的技能；有就互列 Related Skills 並在 Overview 聲明分工（誰管陷阱、誰管算法）。
- [ ] **至少一個實作範例**：只有規則沒有 worked example 的技能是查表，不是技能。
- [ ] **「典型值」要標明**：業界慣用值（例如「一般 5–10%」）必須明寫是實務慣例，不可寫得像法規規定。
- [ ] **不要修改 README.md**：技能計數與「最近更新」由維護者與 CI 維護，詳見下節。

### 用腳本自己跑一遍

上面幾項裡，有三項可以直接用腳本檢查：

```bash
python scripts/validate_okf.py     # OKF schema
python scripts/check_content.py    # 相對連結、去識別化、README 計數同步
```

CI 在 PR 上跑的是同一支腳本，本機過了 CI 就會過。若 `check_content.py` 誤報（例如把政府函號當成電話號碼、把公開案例中的事務所名當成個資），請在 PR 說明指出，維護者會調整規則——**不要為了讓檢查通過而刪掉正確的內容**。

### 請不要修改 README.md

README 的**技能分類計數表**與**「最近更新」**兩個區塊，由維護者在合併後統一處理（計數另有 CI 自動重算）。

這不是格式潔癖，而是因為**那是整個庫最容易衝突的地方**：你送出 PR 之後，只要 main 又合併了其他人的 PR，計數就會對不上，你就得再 rebase 一次。你只要專注在自己的技能檔案，就算落後幾十個 commit 也不會衝突。

如果你已經在 fork 上改了，把那部分的改動撤掉即可，不影響你其他內容的審查。

## 我們怎麼處理你的貢獻

1. **你送出 PR 後**：我們會收到通知，在你的修改內容下方留言討論。
2. **檢查與合併**：確認內容沒問題、符合規定之後，我們會把你的修改合進主線。
3. **公開致意**：你的貢獻會出現在 Git 歷史紀錄中，所有人都會看得到。

如果你在技術上遇到了問題，直接開個 Issues 或是到聚會問我都可以，沒問題。

---

## 關於授權

本專案採用**分層開源授權**模式：

- **文字檔案**（`.md` 文件、知識文件）：使用 [創用 CC 姓名標示—相同方式分享 4.0 國際公眾授權條款](https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant) 授權。
- **程式碼**（`.sh`、`.py`、`.js`、`.ts` 等）：使用 [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) 授權。

### 貢獻者聲明

- 各貢獻者保留其貢獻內容之著作權。
- 當你送出 Pull Request 時，即視為你同意將貢獻內容以本專案對應的授權條款（CC BY-SA 4.0 或 Apache 2.0）開放給專案使用與散布。
- 若你的貢獻包含第三方素材（圖片、文字、程式碼等），請確保該素材的授權條款與本專案相容，並附上來源說明。

### 保密與資料揭露（重要）

貢獻內容一經送出 PR 即為**公開**，且合併後以 CC BY-SA 4.0 授權對外散布、可被任意轉載，**實務上無法收回**。因此投稿前請務必確認：

- **請勿上傳業主或專案機密**：包括未公開的設計圖說、投標文件、報價／單價、合約內容等。
- **請勿上傳個人資料**：客戶或第三人的姓名、地址、電話等可識別資訊（涉《個人資料保護法》）。
- **請勿上傳受營業秘密或保密協議（NDA）拘束的資料**。
- **鼓勵去識別化後投稿**：最有價值的往往是實務經驗本身——請將個案抽象成通用知識，隱去可辨識的專案、當事人與敏感數據後再分享。

#### 去識別化怎麼做

`python scripts/check_content.py` 會掃描下列樣式並在 PR 階段擋下：身分證字號、統一編號、行動電話、email、建照號碼、地號、與專案關聯的事務所名、承辦人姓名、本機絕對路徑（`C:\Users\…`、`/Users/…`）、以及 API 金鑰或密碼樣式。

但腳本只能抓固定樣式，**真正的判斷還是在你**。實務上最常見的三種夾帶：

1. **檔案路徑洩漏專案名**：`C:\Users\王大明\Desktop\OO建設信義案\圖說.dwg` —— 路徑本身就包含業主、案名與你的姓名。
2. **截圖沒有遮蔽**：地籍圖、建照存根、系統畫面上的地號與案號。
3. **範例沿用真實案件**：worked example 直接拿手上的案子改寫，尺寸與地號都還是原案的。

#### 內部文件當來源時，誠實標示它

事務所內部的實務經驗（送件流程、表單代碼、對副本清單）往往是最有價值的內容，但它們**沒有公開出處可查證**。這種情況不要硬掰一個官方來源，而是誠實標示：

```yaml
sources:
  - id: firm-sop-taipei-permit
    resource: urn:firm-internal:taipei-permit-sop
    title: 事務所內部臺北市建照送件實務文件（圖冊開號慣例、無紙化平台檔名前綴、
           協審對副本攜帶清單）—— 專案識別資訊與承辦人姓名已去識別化
    last_modified: 2026-05-05
```

`urn:firm-internal:` 這個寫法明確表達「這不是公開可查證的來源」，讀者就知道要自行向主管機關再確認一次。內文引用時用腳註指回這個來源，並在該段標明它是**行政慣例而非成文規定**。

這個做法來自 [#69](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/69)，可作為範例參考。

若不確定某項內容是否適合公開，請先以 [Issue](../../issues/new?template=knowledge.yml) 詢問維護者，切勿直接送出。
