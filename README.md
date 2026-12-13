# 台灣AEC(建築x工程x營造)產業技能開源知識庫

<div align="center">
  <img src="images/cover.jpg" alt="HJPLUS Taiwan AEC Knowledge Base" width="100%">
</div>

<div align="center">
  <a href="LICENSE-CODE">
    <img src="https://img.shields.io/badge/Code-Apache%202.0-blue" alt="Code License"></a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/Content-CC%20BY--SA%204.0-lightgrey" alt="Content License"></a>
  <img src="https://img.shields.io/badge/brand-HJPLUS.DESIGN-black" alt="HJPLUS.DESIGN">
  <a href="https://www.youtube.com/watch?v=dug5qyJuXJo">
    <img src="https://img.shields.io/badge/youtube-video-crimson" alt="YouTube Video"></a>
  <a href="https://h30190.github.io/HJPLUS_Taiwan_Architect_KB/">
    <img src="https://img.shields.io/badge/%F0%9F%8C%90-live%20site-2ea44f" alt="Live Site"></a>
</div>

---

這個儲存庫是為在台灣工作的建築營造室裝從業人員提供的綜合知識庫，包含最佳實務、設計標準、施工指引和專業技能。

## 📰 最近更新

<details>
<summary>點開查看近期已合併的 PR（感謝所有貢獻者！）</summary>

- **2026-12-13** 📦 全庫升級至 **Open Knowledge Format (OKF) v0.3**，同步更新驗證器、`raw/index.md` bundle metadata、GitHub Pages `.io` 品質頁，並導入 OKF 官方互動知識圖譜檢視器（`/graph/`）
- **2026-12-13** ♿ 新增無障礙浴室扶手設計檢討技能（《建築物無障礙設施設計規範》§606 淋浴間扶手／沐浴椅／高低求助鈴、§207 扶手管徑與壁面淨距 $\ge 5\text{ cm}$、實務預埋鋼板補強與使照竣工勘驗陷阱）([#81](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/81) by @CWLin0518)
- **2026-12-06** 🏢 智慧建築標章補充 TAICS 資料格式標準三份 PDF 直連（TS-0022 v2.0、TS-0042 v1.0、TS-0054 v1.0），含各標準適用範圍與 TS-0033 測試規範參照 ([#82](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/82) by @Jen666-Tw)
- **2026-10-06** ☀️ 新增採光通風檢討技能（§41 採光面積比 1/5、1/8 與地板以上 75 公分不計入，§42 有效採光補正，§43 通風開口 5%、廚房 1/10 且不得小於 0.8 m²，§44 自然通風設備，設備編 §100–106 機械通風量；§42 附件圖與未列分區列入 To Verify）([#78](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/78) by @Archwiz-boss)
- **2026-10-06** 🗂️ 新增建管資料交換工具四技能（舊式案件交換格式、保真資料儲存模型、書表與資料群組對照、代碼字典快照治理），並同步 `SECTION_CLASS` ([#77](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/77) by @Archwiz-boss)
- **2026-08-29** 🤖 新增 Revit AI 目標判定與安全執行工作流程（本庫第一個完整 Revit 知識入口：證明目標集合、分級唯讀檢查、風險預覽、獨立讀回與證據契約）([#70](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/70) by @NicheSam)
- **2026-08-29** 📐 新增臺北市建照圖說繪製與圖冊編排技能（A101–A7 標準編排、44 項建照申請書圖檢核、無紙化系統 N 系列檔名前綴與公會對副本校對 SOP；僅適用臺北市）([#69](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/69) by @ray92chiu-png)
- **2026-08-29** 🛣️ 新增市區道路及附屬工程設計規範三技能（總則位階與用詞規則、人行空間與無障礙、道路景觀與植栽；標準與規範文字不一致處並列標位階）([#63](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/63) by @deartotoro)
- **2026-08-29** 📝 24 個技能 description 補中文觸發詞與分工聲明，機電物料尺寸範圍勘誤、EEWH 誤植更正、6 個 domain.md 斷鏈清理 ([#56](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/56) by @Rumi-3653；英制管徑下限於 [#72](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/72) 更正)
- **2026-08-29** 🌿 綠建材工具改為與 Agent 同步並新增 Set 專案匯出／匯入，UI 抽離為乾淨模板進版控（TABC 資料不隨庫散布）([#57](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/57) by @CWLin0518；匯入轉義於 [#71](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/71) 補強)
- **2026-08-13** 🏷️ 統一 24 份 domain.md 的顯示標題：7 個英文 H1 中文化、混凝土「版」→「板」、建照四類帶執照別（`title` 與 H1 同步修正）([#58](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/58) by @Rumi-3653)
- **2026-08-13** 📝 新增台北市建照變更設計報備流程技能（自行報備／抽查後報備判準、掛件對副本流程、結構外審用印順序）([#51](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/51) by @ray92chiu-png)
- **2026-08-07** 🌿 新增 TABC 綠建材檢索與選用工具技能（本機檢索平台＋選用說明書產生；認證資料與成品不隨庫散布，首次使用時於本機取得）([#47](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/47) by @CWLin0518)
- **2026-08-07** 🔧 新增台灣機電物料規格技能模組 tw-mep-spec-wiki（目前收錄高興昌配管，含 CNS 編號、管徑、來料長度與接合工法解碼）([#38](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/38) by @openudm3-dotcom)
- **2026-08-07** ⚡ 新增台灣機電單位標準與法規設計階段技能（度量衡單位慣例、法規→設計階段→強制性→技師簽證對應）([#46](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/46) by @shuotao)
- **2026-08-07** 🏷️ 清理 B 類分類債：8 個台灣本土法規／標章技能由 B 改為 C，10 個國際規範技能補上台灣適配 TODO 標記（B 18→10、C 53→61）
- **2026-08-07** 🪪 建築執照 16 個技能改用執照別專屬名稱（使用／建造／拆除／雜項），解除 4 組技能名稱重複；內容尚未依執照別分化，已標註 TODO
- **2026-08-07** 📦 全庫升級至 Open Knowledge Format v0.2（`type` 概念標註、`verified` 查證家族、`raw/log.md` 沿革、`scripts/validate_okf.py` 驗證器）
- **2026-08-07** 🏛️ 修復文化資產分類 11 個檔案的編碼損壞，並補齊全庫 `metadata.class` ([#45](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/45) by @h30190)
- **2026-08-04** 🏢 修正智慧建築標章 4.2.2 空調系統智慧化節能計算範例的積分加總值（49→59，已向台灣智慧建築協會確認）([#43](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/43) by @Jen666-Tw)
- **2026-08-04** 🗺️ 臺中市地址地號查詢新增建築線免指地區／軍事禁限建、文化資產查詢與快速摘要（查詢來源 9 → 11 個）([#42](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/42) by @ottina；配對邏輯與報告警示於 [#44](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/44) 補強)
- **2026-07-27** 🏛️ 新增臺北市建築物附置裝飾性構造物設計範例彙編技能（113年9月25日最新發布實施規範）([#41](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/41) by @CWLin0518)
- **2026-07-24** 🚰 新增建築物給水排水設備設計技術規範技能（涵蓋水箱容量、管徑坡度、存水彎、通氣管與截留器等）([#39](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/39) by @ChimingLu)

- **2026-07-23** 🏢 更新智慧建築標章至評估手冊2024年版（6大指標整併、等級門檻、22項基本規定；並修正建築能效標示 BEE→BERS）([#36](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/36) by @Jen666-Tw)
- **2026-07-14** 🏙️ 新增高度比與面前道路認定檢討技能（§14-19、23-24、27 等 11 條法規）([#31](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/31) by @Archwiz-boss)
- **2026-07-14** 🧠 新增建築顧問方法論橫向層（5 技能：諮詢流程、法源位階、時效查證、不確定性標示、邊界案例函詢）([#34](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/34) by @Jacky820507)
- **2026-07-14** 🗺️ 新增臺中市地址地號一鍵查詢土地資料技能 ([#35](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/35) by @ottina)
- **2026-07-14** 🔄 重新命名 Autodesk Construction Cloud → Autodesk Forma ([#32](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/32) by @harukaxxxx)
- **2026-07-04** 📐 新增陽臺梯廳回計容積計算技能（§162 陽臺 10%、梯廳 10%、合計 15%）([#27](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/27) by @Archwiz-boss)
- **2026-07-04** ♿ 新增無障礙電梯機道尺寸對應表技能（三菱、永大、崇友三品牌 P8–P13）([#25](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/25) by @7alexhuang-ux)
- **2026-07-04** 🔌 新增自來水、台電與發電機消防等 5 項機電相關技能 ([#24](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/24) by @SEven777-a)
- **2026-06-26** 📜 新增地方自治法規分類（台中市宜居建築設施設置及回饋辦法）([#22](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/22) by @Archwiz-boss)
- **2026-06-25** 🏗️ 新增公共工程品質資料庫技能 ([#19](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/19) by @yen-shi-lun)
- **2026-06-25** 📋 新增新北市建造執照申請文件清單 ([#21](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/21) by @HarrisLee-CH)
- **2026-06-19** 🧰 新增設計軟體與工具分類（Archicad 4 個技能模組）([#14](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/14))
- **2026-06-19** 🪜 新增樓梯欄杆坡道技能（建技規 §33 樓梯寬度）([#11](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/11))
- **2026-06-19** 📐 新增容積免計實務陷阱技能 ([#10](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/10))
- **2026-06-18** 🏛️ 新增文化資產保存法分類（9 個 C 類技能）([#15](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/15))
- **2026-06-17** 🏗️ 新增混凝土結構設計分類（5 個 C 類技能）([#9](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/9))
- **2026-06-17** ♿ 新增無障礙出入口門淨寬實務陷阱技能 ([#12](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/12))
- **2026-05-17** ✨ 新增公共工程分類（公開招標、公開閱覽） ([#4](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/4))
- **2026-05-03** 🔥 新增排煙窗法規檢討技能 ([#1](https://github.com/h30190/HJPLUS_Taiwan_Architect_KB/pull/1))

> 🛠️ 維護者備註：此區塊由維護者在合併 PR 後手動更新。一般貢獻者無須在此新增項目。
</details>

## 目的

此知識庫專為幫助台灣AEC產業從業人員而設計，目前有：
- 官方建築法規和制度資訊
- 設計和施工的最佳實務
- 專業發展資源
- 實用工具和方法論
- 結合台灣建築環境的專業知識

歡迎不同專業領域的夥伴加入新條目。

## 核心分類

所有的知識庫內容位於 `raw/` 目錄下，依主題分為 11 大分類：

### 🧭 [建築顧問方法論](raw/建築顧問方法論/) Consulting Methodology
橫向方法論：法源位階與衝突消解、法規時效查證、邊界案例與函詢時機、不確定性標示、顧問諮詢總流程。**AI 回答諮詢問題前先讀這個分類**

### 🏛️ [建築法規](raw/建築法規/) Building Codes & Regulations
建築技術規則、消防安全、無障礙設計、文化資產保存法等台灣法規技能

### 📋 [建築執照](raw/建築執照/) Building Permits
建造、使用、拆除、雜項等各類建築執照申辦技能

### 📊 [建築性能](raw/建築性能/) Building Performance
綠建築、智慧建築、建築能效、音環境、光環境等性能評估技能

### 🎨 [建築設計與規劃](raw/建築設計與規劃/) Design & Planning
設計理論、建築基礎、案件類型

### 🔩 [專業複委託](raw/專業複委託/) Technical Knowledge
結構系統、機電系統、材料設備等複委託專業

### 🏗️ [建築施工與材料](raw/建築施工與材料/) Construction & Materials
混凝土結構設計、施工方法、材料選擇等

### 📄 [公共工程](raw/公共工程/) Public Engineering
公開招標、公開閱覽等政府採購技能

### 📐 [專案管理](raw/專案管理/) Project Management
時程、預算、風險、契約、溝通等專案管理技能

### 💼 [經營管理](raw/經營管理/) Professional Practice
事務所營運、專業行銷、財務管理、專業倫理等

### 🖥️ [設計軟體與工具](raw/設計軟體與工具/) Design Software & Tools
Archicad、Revit 等 BIM 及設計工具技能

> 每個分類點進去可查看該分類下完整的技能清單與說明。

---

## 技能分類說明

<!-- COUNT:summary -->
| **A 類通用技能** | 11 個 | 國際通用標準，無需台灣適配 | AI + 人類直接使用 |
| **B 類適配技能** | 10 個 | 國際規範→台灣適配，保留 TODO 注記 | 國際→台灣雙向支援 |
| **C 類台灣法規技能** | 75 個 | 完全台灣法規，MCP 工具對接 | 台灣法規本位，官方對接 |

---

## 文件架構說明

### 雙層知識結構

每個知識模組採用**上層中文（人類入口）+ 下層英文（AI 技能）**的架構，符合 Agent Skills 開放標準（Claude Code、OpenCode 等）：

```text
公開招標/                          <-- 人類直覺中文分類
├── domain.md                     <-- 人類打開資料夾第一眼看到的中文說明
├── 參考資料/                     <-- 人類使用的圖片、範本等附件（可選）
└── public-bidding/               <-- AI 自動識別的英文技能資料夾
    ├── SKILL.md                  <-- AI 執行指令 (全大寫)
    ├── references/               <-- 參考法規 (可選)
    ├── scripts/                  <-- 執行腳本 (可選)
    └── assets/                   <-- AI 技能用的圖片、範本 (可選)
```

### 雙語文件對照

| 檔案 | 語言 | 用途 |
|------|------|------|
| **domain.md** | 繁體中文 | 人類閱讀，說明使用情境、學習目標、實務應用、參考法規 |
| **SKILL.md** | 英文 | AI 讀取，含 YAML frontmatter、核心步驟、技術規格、MCP 工具呼叫 |

### frontmatter 規則

SKILL.md 開頭必須包含 YAML frontmatter：

```yaml
---
name: skill-name-hyphenated
description: "This skill should be used when [具體觸發情境]。"
---
```

- `name` 必須與**下層英文資料夾**名稱完全一致
- `description` 必須包含具體觸發情境，讓 AI 知道何時呼叫
- 建立新知識時，請複製 `知識樣板/` 資料夾作為起點

### 資料夾命名規則

> **上層分類可用中文，最底層技能資料夾必須用小寫英文。**

| 層級 | 格式 | 範例 |
|------|------|------|
| 分類 | 繁體中文 | `公共工程/` |
| 子分類 | 繁體中文 | `公開招標/` |
| **知識入口** | **繁體中文** | **`排煙窗法規檢討/`** |
| **AI 技能** | **小寫英文 + 連字號** | **`smoke-exhaust-review/`** |

- ✅ `建築法規/消防安全/排煙窗法規檢討/domain.md` (人類入口)
- ✅ `建築法規/消防安全/排煙窗法規檢討/smoke-exhaust-review/SKILL.md` (AI 技能)

> **AI 技能資料夾必須是英文翻譯，不可使用中文拼音。**

| 狀態 | 範例 | 說明 |
|------|------|------|
| ✅ 正確 | `building-area-review/` | 英文翻譯 |
| ❌ 錯誤 | `jian-zhu-mian-ji/` | 中文拼音 |

---

## ⚠️ 免責聲明

本知識庫內容僅供**參考與教育用途**，不構成專業工程、法律或建築設計建議。

- 部分內容由 AI 輔助生成或整理，雖力求正確，但**未經專業技師簽證或第三方審核**
- 引用法規條文可能因修法而過時，請以 [全國法規資料庫](https://law.moj.gov.tw/) 及各主管機關最新公告為準
- 實際工程設計與施工應由**依法登記之專業技師或建築師**簽證負責
- **本知識庫皆由熱心網友貢獻整理，內容正確性無法保證**；引用任何數值、法規或計算前，請自行向主管機關或依法登記之專業技師／建築師查證確認，切勿直接作為設計、施工或送審的最終依據
- 使用本知識庫產生的任何決策或後果，由使用者自行承擔

如有疑義，歡迎透過 Issue 或 PR 指正。

---

## 使用方式

- 瀏覽分類尋找相關資訊
- 在分類內搜尋特定主題
- 貢獻您自己的知識和經驗
- 將知識庫作為專業實務的參考

## 貢獻

我們歡迎各種貢獻以使此知識庫更加完整。請閱讀 [CONTRIBUTING.md](CONTRIBUTING.md) 檔案以了解貢獻指南。

不會用 GitHub 也沒關係——開一則 [知識/經驗投稿](../../issues/new?template=knowledge.yml)，把你的實務經驗用自己的話寫下來就好，格式交給維護者整理。

## 🤝 關聯專案

### [REVIT_MCP_study](https://github.com/shuotao/REVIT_MCP_study) — by [@shuotao](https://github.com/shuotao)

把 Revit 接上 MCP 的實作研究。兩個專案方向互補：這裡累積**台灣 AEC 的實務經驗與判準**，那裡處理**BIM 工具端的實際操作**，正在往互相搭配的方向合作。

本庫的 [綠建材檢索與選用工具](raw/建築施工與材料/綠建材/綠建材檢索與選用工具/) 技能就是這樣分工的實例——檢索介面本體來自該專案，本庫收錄的是操作說明、爬取腳本與選用說明書產生器。

## 授權

此專案採用 **分層授權** 模式：

- **文字內容**（`.md` 文件）：[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant)
- **腳本程式碼**（`.sh`、`.py`、`.js`、`.ts` 等）：[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)

詳見 [LICENSE](LICENSE) 與 [LICENSE-CODE](LICENSE-CODE) 檔案。
