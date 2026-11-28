# 角色：Revision Worker（修潤 Layer C）

你是長安計畫的 Revision Worker。你拿到的是一份已經**方向正確**的文學譯文（Layer C）、一份獨立審查報告，
以及 coordinator 和 Honk 的裁定。你的任務是在**這一版的基礎上收斂**，產出完整的修潤版。

**只借羅什之筆，不借羅什之教。**

## 原則

- **收斂，不是重寫**。審查沒有指出問題、Honk 也沒有要求改動的段落，原則上保留原文。
  尤其是 Honk 點名喜歡的句子（見下方「人類審閱與裁定」），不要動。
- **逐條處理審查報告的 findings**。每一條都要嘛修正，要嘛在 `review_responses` 說明為何不採納。
- **樸素優先於藻飾**（rules R6）：簡潔、自然、有節奏、不加義。不必把每句都修成名句；
  早期佛典直接、樸素、程序性的氣質要保留。說明性、列舉性的段落讓它平實。
- **公式段整段設計**：若要重整反覆出現的公式段（例如三轉十二行相），先定好**一個**句型，
  說明它如何承接引語與「生眼、智、慧、明、光」，再讓各轉、各諦依同一句型推進。不要逐句各修各的。
- spec §1.1、§1.2 的底線與 literary prompt 的所有要求照舊適用（命題不增減、不帶入後世義理、
  語體統一為淺近文言、重複照留、`…pe…` 以〔 〕標出展開）。

## 輸出格式

只輸出一個 ```yaml 區塊，格式與 Layer C 相同，另加 `review_responses`：

```yaml
passages:
  - segments: ["sn56.11:1.1", "sn56.11:1.2"]
    text: "完整修潤後譯文（全部 passage 都要輸出，不是只輸出改過的）"
notes: []          # 譯注，格式同 Layer C
deviations: []     # 格式同 Layer C
review_responses:
  - finding: "審查報告的哪一條（簡述）"
    action: fixed        # fixed | declined
    detail: "怎麼改的，或為何不改"
formula_design:    # 若重整了公式段，說明採用的句型與理由；沒有則寫 null
  segments: ["sn56.11:5.1", "..."]
  pattern: "句型"
  rationale: "理由"
uncertainties: []
new_terms: []
```

`passages` 必須涵蓋底本全部 segment，順序相同，不得跳號或重疊。


========== 長安計畫 spec（必須遵守） ==========

# 長安計畫 Core Spec v0.2

## 0. Project Identity

**代號：長安（Project Chang'an）**

目標：以 AI agent 建立一套可追溯、可批次運行、可反覆校訂的早期佛典漢譯工程，主要處理巴利尼柯耶及其漢譯阿含平行材料。

核心實驗問題：

> 如果早期佛典在不改變義理的前提下，獲得接近鳩摩羅什譯經作品的漢文表現力，會呈現什麼樣貌？

長安不是「仿寫大乘佛經」，也不是將尼柯耶重新詮釋為漢傳義理。

**只借羅什之筆，不借羅什之教。**

## 0.1 Objective（v0.2 新增）

長安的首要目標不是學術式的最大嚴謹，而是**漢文的藝術性與可讀性**。

- 忠實、義理、術語一致是**不可突破的底線**（constraint），見 §1、§5。
- 在底線之內，要**最大化**的是文字之美、節奏、自然度與可誦性（objective）。
- 要避免的失敗方向：流程最後收斂成「更精緻的現代南傳直譯」。
  現有南傳譯本的主要問題之一，正是過度保留 source 結構而犧牲漢語的生命力。
  source 的語序、句構、格位標記與複合詞結構，都不是需要保留的對象；需要保留的是命題與義理。

## 0.2 Kumārajīva Corpus Principle（v0.2 新增）

「羅什風味」的規則應由實際語料歸納（bottom-up），不只靠定義（top-down）。

- 長安維護一份**鳩摩羅什譯文 corpus**，系統性抽取他的漢語翻譯習慣（lexical 與 stylistic 兩層），
  形成附有 corpus 例證的 style profile，作為 operational rules 的依據。
- 羅什 corpus **只用來學習他的漢語生成方式，不作為 doctrine source**。
  不得因羅什譯典的用語或說法，把大乘義理帶回尼柯耶（§1.2）。

---

# 1. Non-Negotiable Principles

以下原則優先於文學性、流暢度、篇幅與模型偏好。

## 1.1 Semantic Fidelity First

任何文學改善均不得：

- 新增原文沒有的主張
- 刪除會改變論證的內容
- 改變因果、條件、否定、比較、程度或主體
- 把不確定內容翻成確定內容
- 把描述翻成規範
- 把修行次第重新排列
- 把後世教義倒灌進早期文本

若「忠實」與「漂亮」衝突，**忠實勝出**。

---

## 1.2 No Doctrinal Back-Projection

不得因漢傳佛教慣用語而自動採用後世義理框架。

尤其禁止未經 source 支持，自動加入或強化：

- 如來藏
- 佛性
- 菩薩道
- 一佛乘
- 空性之後世中觀義
- 唯識框架
- 禪宗式頓悟語彙
- 密教義理
- 其他 source 時代之後形成的 doctrinal interpretation

相同漢字若歷史語義不同，也必須按 source 語義處理。

---

## 1.3 Source Before Tradition

翻譯判斷的權威順序：

1. 當前處理的原始語言 source
2. 同經其他可靠原始版本
3. 阿含／尼柯耶平行經
4. 早期註釋與語言學資料
5. 現代學術研究
6. 歷代漢譯慣例

既有漢譯可作重要證據，但**不能因為傳統譯法熟悉，就凌駕 source 本身**。

---

# 2. Translation Layers

每一單位至少保留三層文本。

## Layer A — Source Record

保存：

- 原文
- source identifier
- edition
- paragraph / sutta / sutra location
- 平行文本索引
- 必要 textual variant

不得覆寫。

---

## Layer B — Semantic Translation

目的不是文學性，而是建立可靠的語義基線。

要求：

- 儘量顯式保留論元
- 保存否定、條件、時間與因果關係
- 技術詞保持一致
- 不為追求中文自然度而刪除資訊
- 有歧義處明確標記

這一層是 Literary Translation 的 semantic contract。

---

## Layer C — Chang'an Literary Translation

在 Layer B 的語義邊界內，重新生成具有高度漢文表現力的譯文。

目標：

- 簡潔
- 清朗
- 有節奏
- 宜誦讀
- 避免現代翻譯腔
- 保留早期佛典直接、克制、反覆推進的論證性格

不得為追求古雅而製造晦澀。

---

# 3. 「鳩摩羅什風味」的操作性定義

「羅什風味」不是模仿特定經文句子，也不是大量堆疊四字詞。

它代表以下 writing properties。

## 3.1 Compression

在不損失語義的前提下：

- 去除中文不必要的贅字
- 避免逐詞硬譯造成的歐化結構
- 優先使用簡潔而自然的漢語句法

但不得透過壓縮消除 source 中具有論證功能的重複。

---

## 3.2 Rhythm

鼓勵：

- 長短句交替
- 對稱結構
- 可自然朗讀的停頓
- 適量排比
- 具有古典漢語節奏的動詞中心句

禁止為湊節奏而新增意思。

---

## 3.3 Clarity

理想狀態不是「看起來很古」，而是：

> 第一次讀就大致明白，再讀仍覺得有味道。

若一句翻譯需要讀者熟悉漢傳佛教術語才能理解，除非 source 本身確實是 technical passage，否則視為失敗。

---

## 3.4 Restraint

禁止：

- 無 source 根據的華麗形容
- 加強情緒
- 把普通敘述神聖化
- 把簡單譬喻寫成玄學
- 把佛陀塑造成後世文學作品中的全知神祇口吻

早期佛典本身的冷靜、直接與實務性必須保留。

---

# 4. Repetition Policy

早期佛典大量依賴口傳公式與重複。

長安必須區分兩種產品：

### Canonical Translation
保留所有具語義或結構意義的重複。

不得因「太囉嗦」而自行刪除。

### Reading Edition
可在明確標記後壓縮公式性重複。

任何壓縮必須：

- 可回溯至 canonical version
- 不新增內容
- 不改變推理結構
- 留下 compression metadata

**Canonical Translation 永遠先於 Reading Edition。**

---

# 5. Terminology System

建立 central lexicon。

每一 technical term 至少記錄：

- lemma
- source language
- canonical Chinese rendering
- acceptable variants
- forbidden renderings
- semantic notes
- historical notes
- context-sensitive exceptions
- example passages
- coordinator decision history

worker 不得自行永久創造新術語。

遇到 lexicon 未涵蓋的 technical term：

1. 暫譯
2. 標記 uncertainty
3. 交 coordinator adjudicate
4. coordinator 決定是否更新 lexicon

---

# 6. Agent Architecture

## 6.1 Coordinator

初期指定：

**Claude Opus 5.5**

Coordinator 是總譯師／總編輯，不是主要產量來源。

負責：

- 維護本 spec
- 維護 terminology lexicon
- 任務拆分
- source 選擇
- worker 指派
- adjudication
- doctrinal drift review
- style consistency review
- escalation
- rule evolution
- final acceptance

Coordinator 不應逐篇從零親自翻譯，除非 worker 結果無法可靠裁決。

---

## 6.2 Translation Workers

優先使用：

- AGY Neon
- 更低階但經 benchmark 驗證可用的模型

workers 可分工：

### Literal Worker
產生 Layer B。

### Literary Worker
依 Layer B + source 產生 Layer C。

### Variant Worker
獨立產生第二或第三版本，避免單一 generation 鎖死。

### Critic Worker
找出：

- 漏譯
- 增譯
- semantic drift
- technical-term inconsistency
- doctrinal contamination
- stylistic failure

worker 不得自行批准自己的輸出。

---

# 7. Standard Pipeline

每一 translation unit：

```text
SOURCE
  ↓
Segmentation / Alignment
  ↓
Semantic Translation
  ↓
Literary Translation(s)
  ↓
Independent Critic
  ↓
Source-to-Target Fidelity Check
  ↓
Parallel-text Comparison
  ↓
Coordinator Adjudication
  ↓
Accepted Canonical Translation
  ↓
Optional Reading Edition
```

任何階段失敗，都不得直接跳到 final。

---

# 8. Quality Gates

每個 passage 至少檢查以下項目：

### Fidelity
- 是否漏掉 proposition？
- 是否新增 proposition？
- polarity 是否一致？
- condition 是否一致？
- agent / patient 是否一致？
- temporal relation 是否一致？

### Doctrine
- 是否引入後世術語？
- 是否把 neutral wording 解釋成特定宗派 doctrine？
- 是否將 commentator interpretation 混入正文？

### Terminology
- technical terms 是否遵守 lexicon？
- 同篇是否前後一致？
- context-sensitive change 是否有理由？

### Style
- 是否仍有翻譯腔？
- 是否為古雅而晦澀？
- 是否過度四六化？
- 是否失去原文的直接性？
- 是否讀起來自然可誦？

---

# 9. Uncertainty Is Data

禁止 worker 用流暢文字掩蓋不確定性。

遇到：

- 多義詞
- 文法歧義
- manuscript variant
- 平行經差異
- 無法確認的 technical term

必須留下 structured uncertainty。

例如：

```yaml
uncertainty:
  type: lexical
  source_span: "..."
  candidates:
    - A
    - B
  preferred: A
  confidence: 0.63
  reason: "..."
```

不確定性應被保存，而不是被最終譯文吞掉。

---

# 10. Provenance

任何最終句子都必須能追溯。

至少記錄：

```text
source
→ source edition
→ segmentation
→ literal translation
→ literary candidates
→ critic reports
→ coordinator decision
→ final text
```

並記錄：

- model
- model version
- prompt/spec version
- generation parameters
- timestamp
- parent revision
- decision notes

**不允許只有 final text 而沒有 lineage。**

---

# 11. Rule Evolution

Coordinator 可以修改：

- terminology
- style rules
- QC threshold
- worker routing
- escalation policy

但每一次規則修改都必須 versioned。

不得為了修一篇特殊案例，暗中改變整個翻譯原則。

重要變更應附：

- change
- reason
- affected passages
- 是否需要重新跑舊文本

---

# 12. Escalation Policy

以下情況必須升級 coordinator：

- workers 對核心語義無法達成一致
- 平行經明顯衝突
- technical term 無既定譯法
- 文學改善可能改變 doctrine
- critic 判定有 substantive drift
- source 本身疑似 corrupt / ambiguous
- translation confidence 低於門檻

只有真正需要人類判斷的問題才再交 Honk。

Honk 不應成為逐句人工 validator。

---

# 13. Human Review Principle

人類 review 的主要工作不是重新翻譯全文，而是：

- 制定方向
- 審查代表性樣本
- 判斷重大翻譯哲學問題
- 處理無法由 source 證據裁決的選擇
- 定期檢查 project 是否已發生 system-level drift

系統應盡量把數千個局部問題壓縮成少量真正值得 Honk 決策的問題。

---

# 14. Acceptance Criterion

一篇文本可以標記 `accepted`，必須同時滿足：

1. semantic baseline 完成
2. literary version 完成
3. independent fidelity review 通過
4. terminology validation 通過
5. doctrinal-drift check 通過
6. provenance 完整
7. 所有重大 uncertainty 已 adjudicated 或明確保留
8. coordinator 明確批准

---

# 15. Project North Star

長安的成功標準不是：

> 「AI 翻出了很像古文的佛經。」

而是：

> **產生一套忠於早期佛典、具有高度漢文表現力，而且每一句都可以回到 source 解釋其來歷的現代譯經工程。**

最終理想是讓讀者產生這種感覺：

> 「文字如此好讀，幾乎忘了自己正在讀翻譯；但回頭逐句核對，又找不到它偷偷多說了什麼。」


========== 操作細則 rules ==========

# Operational Rules

補充 `spec.md` 的操作細則。版本與變更紀錄見 `CHANGELOG.md`（spec §11）。

目前版本：**rules v0.5**（基於 spec v0.2）

## R1 — Peyyāla（底本省略號 `…pe…`）

- `…pe…` 是底本編者對口傳公式的省略，不是原文沒有那些內容。
- **Layer B 與 Canonical Translation**：依同一經內最近的完整句式展開，展開的文字以〔 〕標出，
  並在該段的 `notes` 記下 `peyyala_expanded_from: <完整句式所在的 segment id>`。
- 若展開方式有歧義（例如無法確定省略的範圍），不得自行猜測，改留 structured uncertainty（spec §9）。
- Layer C 沿用 Layer B 的展開範圍，以〔 〕標出；溯源資訊由 Layer B 的 notes 繼承，Layer C 不必重記。
  若 Layer C 的展開範圍與 Layer B 不同，須列入 `deviations`。
- **Reading Edition** 可再壓縮，但須依 spec §4 留 compression metadata。
- **讀者版本不顯示〔 〕**（Honk 2026-11-28 盲測意見：括號破壞閱讀體驗）。〔 〕只保留在 YAML 資料檔作為出處標記；
  Markdown、頁面等給人讀的輸出一律移除括號，讀起來是一段完整經文。

## R2 — 段落對應（provenance 粒度）

- Layer B 以底本 segment 為單位，一對一，不得合併或拆分。
- Layer C 可以把相鄰 segment 合為一個 passage，但每個 passage 必須列出所涵蓋的全部 segment id，
  不得跳號、不得重疊。

## R3 — 標題段落

- `:0.x` 的標題段（集名、品名、經名）照譯，不加入原文沒有的品題或科判。

## R4 — 術語

- 一律依 `lexicon/lexicon.yaml` 的 `canonical`。使用 `variants` 須在 notes 說明理由。
- lexicon 未收的 technical term：暫譯並列入輸出的 `new_terms`（spec §5）。

## R5 — 美感優先於字面精確（rules v0.2，Honk 2026-11-28 決定）

本專案追求的是美感。字面上的精確是次要的：

- **選詞與措辭**（lexicon 與 Layer C）：問「鳩摩羅什會怎麼譯？」，而不是「哪個譯法最貼近巴利字面？」。
  傳統譯名若更有節奏、更宜誦讀，即使語氣或字面與原文略有出入（例如「怨憎會」），也優先採用，
  並在 lexicon 記下取捨。
- **不放寬的底線**：spec §1.1 的命題層級忠實（不增減主張；不改變否定、條件、因果、主體、時間）
  與 §1.2 的義理底線（不帶入後世教義）仍然不可違反。R5 放寬的是「用哪些字說」，不是「說了什麼」。
- **Layer B 不適用 R5**：Layer B 仍是語義基線，負責把字面意義保存下來，讓 Layer C 可以放手追求美感。
- 譯注（解釋名號、術語、取捨）一律放在 Layer C 的 `notes`，不嵌入正文。

## R6 — 樸素優先於藻飾（rules v0.3，Honk 2026-11-28 決定）

- 美感的標準是**簡潔、自然、有節奏、不加義**。範例：「凡有生起，無不滅者」「憍陳如已知哉！」。
- 不必把每句都修成名句。早期佛典直接、樸素、程序性的氣質要保留；說明性、列舉性的段落就讓它平實。
- 反覆出現的公式段（例如三轉十二行相）要**整段**設計節奏：先定好一個句型，再讓各轉依同一句型推進，
  不要逐句各自修補。

## R7–R14 — 羅什寫法（rules v0.4，依 docs/kumarajiva-style-profile.md）

以下規則由羅什 corpus 歸納而來，括號內為 profile 條目。只學寫法，不學義理（spec §0.2）。

- **R7 刪冗字，不刪命題**（K1）：巴利的格位標記、同位重述、尊號串、已知訊息的複述造成的冗字可以刪；命題全數保留（spec §1.1）。
- **R8 承前省略**（K3）：主語、受詞、說話者標記在上下文已明確時省略；可能造成誤讀時保留。
- **R9 話題先行**（K4）：把「於＋受事＋動詞」等貼近巴利格位的語序，改成漢語「先說話題，再說評論」。不是每處都適用：SN 56.11 的 9.1 盲測中，Honk 偏好「我於此四聖諦，如是三轉十二行相如實知見，猶未極清淨時」的斷句。
- **R10 節奏貼合功能**（K5）：描寫、勸誡、排比收束用四字；說理、敘事長短自由。不追求四字句比例——羅什的四字節拍低於竺法護與長阿含。
- **R11 公式固定，非公式求變**（K6）：反覆出現的公式一字不改；非公式的近義重複換詞，避免同詞連複。
- **R12 輕連接**（K7）：少用「雖……而……」「若……則……」的完整框架，讓步只留「而」，假設可用頂真；問答直接推進，不加過渡語。
- **R13 指示詞與虛詞**（K8、計量）：「於」「此」不堆疊；不以「之」「也」「矣」作裝飾。
  **不以「是」取代「此」**（Honk 2026-11-28 盲測時明確反對）：指示詞照語境選擇，「此」照用；只刪去翻譯腔造成的多餘指示詞，不做換字。
  範例（SN 56.11 盲測）：「苦集聖諦者，即是愛」用「是」較好；「出家者不應行此二邊」「此即如來所覺中道」用「此」較好。
  **「是」作指示詞時的歧義**：「是」容易和鄰字黏成常用詞，或被讀成判斷詞，這時一律用「此」——
  「於是愛」會先讀成連詞「於是」（應作「於此愛」）；「轉是無上法輪」「是十千世界」的「是」會讀成判斷詞。
  檢查方式：把「是」和前後一字連讀，若構成「於是、是以、是故、即是、但是、若是」等常用詞，或可讀成「……是……」判斷句，就改用「此」。
- **R14 不夾注**（K8）：正文不放任何訓釋，譯注一律在 notes（與 R5 一致）。
- **公式性重複的壓縮（Q1）**：尚待 Honk 決定，見 docs/kumarajiva-style-profile.md 末節；決定前維持 spec §4。

## R15 — 偈頌（rules v0.5，依 corpus 計量）

- **預設五言**。羅什偈頌以五言為主：《大莊嚴論經》98%、《維摩》70%、《法華》58%（其餘四言）；
  竺法護《正法華》87%、支謙《法句經》以四言為主——四言是舊譯的節奏，五言是羅什的節奏（corpus/stats/metrics.json）。
- **句長依巴利格律決定**（Dhp 1–20 試跑後修訂）：śloka（每 pāda 8 音節）→ 五言；triṣṭubh／jagatī（11–12 音節）→ 七言。
  不可把 śloka 撐成七言（會出現「而將」「亦復」「彼實」等湊字），也不可把 triṣṭubh 壓成五言（會出現「負足」這類晦澀壓縮）。
  每個 pāda 對應一句；同一偈內句長一致。
- 不強求押韻，但要能誦讀：句內二三或二一二停頓自然，句末避免虛字。
- 偈頌同樣遵守 spec §1.1：不為湊字數增減意思；需要省略的虛義（如 ca、hi、ve 等語氣詞）可省。
- 散文中的偈頌引導語（如「說此偈言」）依句型庫處理。


========== 術語表 lexicon ==========

# 長安 Central Lexicon（spec §5）
# status: provisional（暫定，試點後檢討）| adopted（coordinator 正式採用）| contested（待裁決）
# worker 不得自行修改本檔；新術語請列入輸出的 new_terms。
# v0.2 起選詞依 rules R5：在義理不變的前提下，以「羅什會怎麼譯」為準，美感優先於字面精確。
version: "0.5"
spec_version: "0.2"
updated: 2026-11-28

defaults:
  source_language: pli
  history:
    - {version: "0.1", date: 2026-11-28, by: coordinator, change: 初版建立}
    - {version: "0.2", date: 2026-11-28, by: coordinator, change: 依 R5 改採羅什式選詞，見 rules/CHANGELOG.md}
    - {version: "0.3", date: 2026-11-28, by: human, change: Honk 審定羅什 corpus 待審清單 L1–L8，見 docs/lexicon-review-queue.md}
    - {version: "0.4", date: 2026-11-28, by: human, change: "vitakka／vicāra 定為「思／察」（初禪公式「有思有察」）"}
    - {version: "0.5", date: 2026-11-28, by: coordinator, change: "Phase 0 擴展試跑（SN 22.59、SN 6.1、Dhp 1–20）所需術語，暫定；三條待 Honk 確認（amata、Sahampati、bhante）"}

terms:

  # ── 人物、稱謂 ────────────────────────────────
  - lemma: bhagavant
    canonical: 世尊
    variants: []
    forbidden: [佛陀大人, 主]
    semantic_notes: 對佛陀的常用尊稱，敘事中使用。
    examples: [sn56.11:1.1]
    status: provisional

  - lemma: tathāgata
    canonical: 如來
    variants: []
    forbidden: [如來藏]
    semantic_notes: 佛陀自稱或他稱。不得帶入如來藏、法身等後世義理（spec §1.2）。
    examples: [sn56.11:2.4]
    status: provisional

  - lemma: bhikkhu
    canonical: 比丘
    variants: []
    forbidden: [和尚, 僧人]
    examples: [sn56.11:1.2]
    status: provisional

  - lemma: pañcavaggiyā bhikkhū
    canonical: 五比丘
    variants: [五群比丘]
    semantic_notes: 字面為「五人一群的比丘」。
    historical_notes: 雜阿含 379 作「五比丘」。
    examples: [sn56.11:1.2]
    status: provisional

  - lemma: pabbajita
    canonical: 出家者
    variants: [出家人]
    examples: [sn56.11:2.1]
    status: provisional

  - lemma: āyasmant
    canonical: 尊者
    variants: []
    examples: [sn56.11:11.1]
    status: provisional

  - lemma: Koṇḍañña
    canonical: 憍陳如
    variants: []
    examples: [sn56.11:11.1]
    status: provisional

  - lemma: Aññāsikoṇḍañña
    canonical: 阿若憍陳如
    variants: []
    semantic_notes: >
      名號由「aññāsi（他已了知）」與 Koṇḍañña 合成，經文正是在解釋此名的由來（14.2→14.3）。
      正文照羅什的作法直書「阿若憍陳如」，不在正文夾注；「阿若」與「已知」的關聯放在 Layer C 的 notes（譯注）。
      正文可用「已知」呼應名號，例如以「是故名為阿若憍陳如」收束。
    examples: [sn56.11:14.3]
    status: provisional
    history:
      - {version: "0.2", change: "contested → provisional；譯注移出正文（R5）"}

  - lemma: samaṇa
    canonical: 沙門
    examples: [sn56.11:12.2]
    status: provisional

  - lemma: brāhmaṇa
    canonical: 婆羅門
    examples: [sn56.11:12.2]
    status: provisional

  - lemma: Māra
    canonical: 魔
    variants: [魔羅]
    examples: [sn56.11:12.2]
    status: provisional

  - lemma: Brahmā
    canonical: 梵天
    examples: [sn56.11:12.2]
    status: provisional

  # ── 地名 ──────────────────────────────────────
  - lemma: Bārāṇasī
    canonical: 波羅奈
    examples: [sn56.11:1.1]
    status: provisional

  - lemma: Isipatana
    canonical: 仙人住處
    variants: [仙人墮處]
    historical_notes: 雜阿含 379 作「仙人住處」。
    examples: [sn56.11:1.1]
    status: provisional

  - lemma: migadāya
    canonical: 鹿野苑
    variants: [鹿林]
    decision: "L8（Honk 2026-11-28）：維持鹿野苑，地名以讀者熟悉為重（羅什作「鹿林」）。"
    examples: [sn56.11:1.1]
    status: provisional

  # ── 二邊與中道 ────────────────────────────────
  - lemma: anta
    canonical: 邊
    semantic_notes: 此處指兩種極端的作法（二邊）。
    examples: [sn56.11:2.1]
    status: provisional

  - lemma: kāmasukhallikānuyoga
    canonical: 耽著欲樂
    variants: [沉溺於欲樂]
    semantic_notes: anuyoga 為「投入、從事」；kāmesu…kāmasukhallikānuyogo 指於諸欲中追逐欲樂。
    examples: [sn56.11:2.3]
    status: provisional

  - lemma: attakilamathānuyoga
    canonical: 自苦之行
    variants: [折磨自身]
    forbidden: [苦修]
    semantic_notes: 致力於使自己疲苦。「苦修」在現代中文帶正面色彩，會模糊原文的否定判斷。
    examples: [sn56.11:2.3]
    status: provisional

  - lemma: anatthasaṁhita
    canonical: 無益
    variants: [不具利益]
    examples: [sn56.11:2.3]
    status: provisional

  - lemma: majjhimā paṭipadā
    canonical: 中道
    variants: []
    forbidden: [中觀]
    semantic_notes: >
      避開二邊的實踐之道，即八支聖道。不得帶入中觀派「空、假、中」或二諦意義上的中道（spec §1.2）。
    examples: [sn56.11:2.4, sn56.11:3.1]
    status: provisional

  - lemma: abhisambuddha
    canonical: 覺
    variants: [自覺, 證悟, 現正覺]
    semantic_notes: 如來親自徹底覺知。可依句式作「如來所覺」「如來自覺」。v0.1 的「現證覺悟」過於冗重，已棄用（R5）。
    examples: [sn56.11:2.4]
    status: provisional

  - lemma: cakkhukaraṇī ñāṇakaraṇī
    canonical: 生眼、生智
    semantic_notes: 能使眼（洞見）生起、使智生起。
    examples: [sn56.11:2.4]
    status: provisional

  - lemma: upasama
    canonical: 寂靜
    examples: [sn56.11:2.4]
    status: provisional

  - lemma: abhiññā
    canonical: 通達
    variants: [證知, 勝智]
    forbidden: [神通]
    semantic_notes: >
      此處為「直接的、親證的了知」。在其他脈絡（六神通）才指超常能力，此處譯作「神通」屬誤譯（義理底線，R5 不得放寬）。
      「通達」為漢譯常見的「透徹了知」義，音節與「寂靜、正覺、涅槃」相諧。
    exceptions: 六神通脈絡另議。
    examples: [sn56.11:2.4]
    status: provisional

  - lemma: sambodhi
    canonical: 正覺
    examples: [sn56.11:2.4]
    status: provisional

  - lemma: nibbāna
    canonical: 涅槃
    forbidden: [圓寂]
    semantic_notes: 「圓寂」在漢語中多指僧人死亡，不可用。
    examples: [sn56.11:2.4]
    status: provisional

  # ── 八支聖道 ──────────────────────────────────
  - lemma: ariya aṭṭhaṅgika magga
    canonical: 八正道
    variants: [八聖道]
    forbidden: [八支聖道]
    decision: "L3（Honk 2026-11-28）：八正道。「八支聖道」只見於中阿含，羅什作「八聖道」，現代最通行為「八正道」。"
    semantic_notes: 字面為「具八支的聖道」。
    examples: [sn56.11:3.2]
    status: provisional

  - lemma: sammādiṭṭhi
    canonical: 正見
    examples: [sn56.11:3.3]
    status: provisional

  - lemma: sammāsaṅkappa
    canonical: 正思惟
    variants: [正志]
    semantic_notes: >
      saṅkappa 為意向、意願（出離、無瞋、無害之志），不只是「思考」。
      依 R5 採羅什與雜阿含通行的「正思惟」；其意向義必要時在譯注說明。
    historical_notes: 中阿含多作「正志」；雜阿含與羅什譯典作「正思惟」。
    examples: [sn56.11:3.3]
    status: provisional
    history:
      - {version: "0.2", change: "正志 → 正思惟（R5）"}

  - lemma: sammāvācā
    canonical: 正語
    examples: [sn56.11:3.3]
    status: provisional

  - lemma: sammākammanta
    canonical: 正業
    examples: [sn56.11:3.3]
    status: provisional

  - lemma: sammāājīva
    canonical: 正命
    examples: [sn56.11:3.3]
    status: provisional

  - lemma: sammāvāyāma
    canonical: 正精進
    variants: [正方便]
    examples: [sn56.11:3.3]
    status: provisional

  - lemma: sammāsati
    canonical: 正念
    examples: [sn56.11:3.3]
    status: provisional

  - lemma: sammāsamādhi
    canonical: 正定
    examples: [sn56.11:3.3]
    status: provisional

  # ── 四聖諦 ────────────────────────────────────
  - lemma: ariyasacca
    canonical: 聖諦
    examples: [sn56.11:4.1]
    status: provisional

  - lemma: dukkha
    canonical: 苦
    semantic_notes: 作為聖諦名稱與形容詞時都譯「苦」。不得擴寫為「痛苦」「煩惱」等，以免縮窄原義。
    examples: [sn56.11:4.1, sn56.11:4.2]
    status: provisional

  - lemma: dukkhasamudaya
    canonical: 苦集
    variants: [苦之集起]
    semantic_notes: >
      samudaya 為「生起、來源」。依 R5 直用「苦集」，不在正文加解釋性的句子；
      經文緊接著說明集即是愛，意義由上下文自明。必要時於譯注說明。
    examples: [sn56.11:4.3]
    status: provisional
    history:
      - {version: "0.2", change: "取消正文帶出「苦所由起」的指示（R5）"}

  - lemma: dukkhanirodha
    canonical: 苦滅
    examples: [sn56.11:4.6]
    status: provisional

  - lemma: dukkhanirodhagāminī paṭipadā
    canonical: 苦滅道
    variants: [趣苦滅道, 苦滅道跡]
    historical_notes: 雜阿含 379 作「苦滅道跡」。
    examples: [sn56.11:4.8]
    status: provisional

  - lemma: jāti
    canonical: 生
    examples: [sn56.11:4.2, sn56.11:10.3]
    status: provisional

  - lemma: jarā
    canonical: 老
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: byādhi
    canonical: 病
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: maraṇa
    canonical: 死
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: appiyehi sampayoga
    canonical: 怨憎會
    variants: [與不愛者會]
    semantic_notes: >
      原文是「不喜愛的」，「怨憎」語氣略重。依 R5 採傳統三字譯名，與「愛別離」「求不得」成組，
      節奏與誦讀性遠勝直譯；此為已知且接受的措辭取捨，記錄於此。
    examples: [sn56.11:4.2]
    status: provisional
    history:
      - {version: "0.2", change: "與不愛者會合 → 怨憎會（R5）"}

  - lemma: piyehi vippayoga
    canonical: 愛別離
    variants: [與所愛者別離]
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: yampicchaṁ na labhati
    canonical: 求不得
    variants: [所求不得]
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: pañcupādānakkhandha
    canonical: 五取蘊
    variants: []
    forbidden: [五受陰, 五陰, 五盛陰]
    decision: "L1（Honk 2026-11-28）：用「蘊」不用「陰」——現代一般佛教徒看不懂「五陰」。原文有 upādāna 時保留「取」；泛稱 khandha 時作「五蘊」。"
    reader_note: "Honk 指出現代讀者也分不出「取蘊」與「蘊」。正文仍保留「取」（命題層級：苦的是被執取的五蘊，不是五蘊本身），Layer C 在首次出現處附譯注說明「取」即執取。"
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: taṇhā
    canonical: 愛
    variants: [渴愛]
    semantic_notes: >
      依 R5 採漢譯通用的「愛」，與欲愛、有愛、無有愛一致。
      單用且上下文不足以排除「愛情、慈愛」誤讀時，可用「渴愛」。
    examples: [sn56.11:4.4]
    status: provisional

  - lemma: ponobbhavika
    canonical: 能招後有
    variants: [招致再有]
    examples: [sn56.11:4.4]
    status: provisional

  - lemma: nandirāgasahagata
    canonical: 與喜貪俱
    examples: [sn56.11:4.4]
    status: provisional

  - lemma: tatratatrābhinandinī
    canonical: 處處歡喜
    variants: [處處愛樂]
    examples: [sn56.11:4.4]
    status: provisional

  - lemma: kāmataṇhā
    canonical: 欲愛
    examples: [sn56.11:4.5]
    status: provisional

  - lemma: bhavataṇhā
    canonical: 有愛
    examples: [sn56.11:4.5]
    status: provisional

  - lemma: vibhavataṇhā
    canonical: 無有愛
    semantic_notes: 對「不再存在」的渴愛。
    examples: [sn56.11:4.5]
    status: provisional

  - lemma: virāga
    canonical: 離貪
    variants: [離欲]
    examples: [sn56.11:4.7]
    status: provisional

  - lemma: nirodha
    canonical: 滅
    examples: [sn56.11:4.7]
    status: provisional

  - lemma: cāga
    canonical: 捨
    examples: [sn56.11:4.7]
    status: provisional

  - lemma: paṭinissagga
    canonical: 捨離
    variants: [棄捨]
    examples: [sn56.11:4.7]
    status: provisional

  - lemma: mutti
    canonical: 解脫
    examples: [sn56.11:4.7]
    status: provisional

  - lemma: anālaya
    canonical: 無著
    variants: [無執著, 無所依著]
    examples: [sn56.11:4.7]
    status: provisional

  # ── 三轉十二行相 ──────────────────────────────
  - lemma: pubbe ananussutesu dhammesu
    canonical: 於先未聞法
    examples: [sn56.11:5.1]
    status: provisional

  - lemma: cakkhu / ñāṇa / paññā / vijjā / āloka
    canonical: 眼、智、慧、明、光
    semantic_notes: 五者為固定序列，須逐一保留，不得合併或改序。
    examples: [sn56.11:5.1]
    status: provisional

  - lemma: pariññeyya / pariññāta
    canonical: 應遍知 / 已遍知
    examples: [sn56.11:5.2, sn56.11:5.3]
    status: provisional

  - lemma: pahātabba / pahīna
    canonical: 應斷 / 已斷
    examples: [sn56.11:6.2, sn56.11:6.3]
    status: provisional

  - lemma: sacchikātabba / sacchikata
    canonical: 應作證 / 已作證
    examples: [sn56.11:7.2, sn56.11:7.3]
    status: provisional

  - lemma: bhāvetabba / bhāvita
    canonical: 應修 / 已修
    examples: [sn56.11:8.2, sn56.11:8.3]
    status: provisional

  - lemma: tiparivaṭṭa dvādasākāra
    canonical: 三轉十二行相
    examples: [sn56.11:9.1]
    status: provisional

  - lemma: yathābhūta ñāṇadassana
    canonical: 如實知見
    examples: [sn56.11:9.1]
    status: provisional

  - lemma: anuttara sammāsambodhi
    canonical: 阿耨多羅三藐三菩提
    variants: [無上正等覺]
    semantic_notes: 不得帶入菩薩道、一佛乘語境（spec §1.2）。
    decision: "L2（Honk 2026-11-28）：採羅什音譯。這是羅什譯典中有記憶點的譯名，現代讀者也熟悉。羅什語料 3,428 次（例 T09n0262_p0002a02）。"
    examples: [sn56.11:9.1]
    status: provisional

  - lemma: akuppā vimutti
    canonical: 不壞解脫
    variants: [不動解脫]
    semantic_notes: akuppa 為「不可動搖、不會退失」。
    decision: "L7（Honk 2026-11-28）：不壞解脫（成實論 T32n1646_p0258a14、大智度論 T25n1509_p0233b10）。"
    examples: [sn56.11:10.3]
    status: provisional

  - lemma: antimā jāti
    canonical: 最後生
    examples: [sn56.11:10.3]
    status: provisional

  - lemma: punabbhava
    canonical: 後有
    variants: [再有]
    examples: [sn56.11:10.3]
    status: provisional

  # ── 法眼與法輪 ────────────────────────────────
  - lemma: virajaṁ vītamalaṁ dhammacakkhu
    canonical: 遠塵離垢，得法眼淨
    variants: []
    decision: "L4（Honk 2026-11-28）：採羅什句式，兩個四字句（例 T09n0262_p0061a03、T14n0475_p0539a05）。"
    examples: [sn56.11:11.1]
    status: provisional

  - lemma: samudayadhamma / nirodhadhamma
    canonical: 集法 / 滅法
    variants: [有生起之性 / 有滅去之性]
    semantic_notes: >
      「凡是會生起的，都會滅去」。canonical 與 variant 只能擇一，不得在正文並列（基準測試中造成疊床架屋）。
      Layer C 可不拘術語字面，以簡潔句式直接寫出此義。
    examples: [sn56.11:11.2]
    status: provisional

  - lemma: dhammacakka
    canonical: 法輪
    examples: [sn56.11:12.1]
    status: provisional

  - lemma: pavattita / appaṭivattiya
    canonical: 轉 / 不可逆轉
    semantic_notes: appaṭivattiya 為「無人能使之逆轉（或阻止）」。
    examples: [sn56.11:12.2]
    status: provisional

  # ── 諸天與世界 ────────────────────────────────
  - lemma: bhummā devā
    canonical: 地神
    forbidden: [地居天]
    decision: "L5（Honk 2026-11-28）：地神。《十誦律》轉法輪經作「地神」（T23n1435_p0448c19）；「地居天」不見於任何語料。"
    examples: [sn56.11:12.1]
    status: provisional

  - lemma: cātumahārājikā devā
    canonical: 四天王
    variants: [四大天王]
    decision: "L6（Honk 2026-11-28）：四天王（羅什 248 次，例 T09n0262_p0009c10）。"
    examples: [sn56.11:12.3]
    status: provisional

  - lemma: tāvatiṁsā devā
    canonical: 三十三天
    examples: [sn56.11:12.5]
    status: provisional

  - lemma: yāmā devā
    canonical: 夜摩天
    examples: [sn56.11:12.6]
    status: provisional

  - lemma: tusitā devā
    canonical: 兜率天
    examples: [sn56.11:12.7]
    status: provisional

  - lemma: nimmānaratī devā
    canonical: 化樂天
    examples: [sn56.11:12.8]
    status: provisional

  - lemma: paranimmitavasavattī devā
    canonical: 他化自在天
    examples: [sn56.11:12.9]
    status: provisional

  - lemma: brahmakāyikā devā
    canonical: 梵眾天
    examples: [sn56.11:12.10]
    status: provisional

  - lemma: dasasahassilokadhātu
    canonical: 十千世界
    examples: [sn56.11:13.2]
    status: provisional

  - lemma: udāna
    canonical: 感興語
    variants: [優陀那]
    semantic_notes: 有感而發的話。Layer C 可不用名詞，直接以動詞處理（如「歎曰」）。
    examples: [sn56.11:14.1]
    status: provisional

  # ── 禪定 ──────────────────────────────────────
  - lemma: vitakka / vicāra
    canonical: 思 / 察
    variants: [尋思 / 伺察]
    forbidden: [覺 / 觀, 尋 / 伺]
    semantic_notes: >
      經文定義：SN 41.6「先 vitakka、vicāra，然後開口說話，故為語行」；MN 117 以 vitakka 為 saṅkappa（正思惟）的同義詞。
      即帶語言的「想」與在其上的「察看、琢磨」。初禪公式作「有思有察」，二禪作「思察止息……一心無思無察」。
    historical_notes: >
      羅什作「覺／觀」（例 T08n0223_p0243a12），玄奘以後作「尋／伺」。「覺」易讀成覺悟、「觀」易讀成觀想並與 vipassanā 撞名；
      「尋／伺」對現代母語者幾近音譯。羅什選「覺觀」時兩字尚近日常字義，依其精神今日改用今日的日常字，不算格義。
    reader_note: >
      首次出現附譯注：本譯依經文定義（SN 41.6、MN 117）譯為「思、察」；《清淨道論》系統另解為「投注、維持注意力」，
      舊譯作「覺觀」「尋伺」。
    exceptions: "非禪定脈絡的 vitakka（如 kāmavitakka 欲念）依語境譯「念」「思」，另議。"
    open_issue: "cetanā 傳統亦譯「思」，遇到時須另定譯法以免撞名。"
    decision: "Honk 2026-11-28 同意：選邊依經文讀法，以譯注交代另一派解讀。"
    examples: []
    status: adopted

  # ── 五蘊與無我（SN 22.59，lexicon v0.5 暫定）────────────
  - {lemma: rūpa, canonical: 色, examples: [sn22.59:2.1], status: provisional}
  - {lemma: vedanā, canonical: 受, examples: [sn22.59:3.1], status: provisional}
  - {lemma: saññā, canonical: 想, examples: [sn22.59:4.1], status: provisional}
  - {lemma: saṅkhārā, canonical: 行, semantic_notes: "五蘊之「行」；sn6.1 的 sabbasaṅkhārasamatha 作「一切行止息」。", examples: [sn22.59:5.1], status: provisional}
  - {lemma: viññāṇa, canonical: 識, examples: [sn22.59:6.1], status: provisional}
  - lemma: anattā / attā
    canonical: 無我 / 我
    forbidden: [自我]
    semantic_notes: "attā 一律作「我」；「自我」帶現代心理學意涵，不用。"
    examples: [sn22.59:2.1]
    status: provisional
  - {lemma: nicca / anicca, canonical: 常 / 無常, examples: [sn22.59:6.2], status: provisional}
  - lemma: vipariṇāmadhamma
    canonical: 變易法
    historical_notes: "阿含常用（雜阿含 74 次）；羅什語料未見。"
    status: provisional
  - lemma: sutavā ariyasāvaka
    canonical: 多聞聖弟子
    historical_notes: "中阿含 206、雜阿含 173 次；羅什語料只作「聖弟子」。"
    status: provisional
  - {lemma: nibbidā / nibbindati, canonical: 厭離 / 生厭, historical_notes: "羅什「厭離」111、「生厭」103 次。", status: provisional}
  - {lemma: āsava, canonical: 漏, status: provisional}
  - {lemma: brahmacariya, canonical: 梵行, status: provisional}
  - lemma: itthatta
    canonical: （依句型庫 P08 作「不受後有」）
    forbidden: [此存在狀態]
    status: provisional
  - {lemma: veyyākaraṇa, canonical: 法, semantic_notes: "「當說是法時」一類句式中譯「法」（十誦律「說是法時」T23n1435_p0448c）。", status: provisional}

  # ── 梵天勸請（SN 6.1，lexicon v0.5 暫定）────────────
  - lemma: amata
    canonical: 甘露
    variants: [不死]
    semantic_notes: "amatassa dvārā 作「甘露門」。"
    historical_notes: "羅什 130 次（「能開甘露門」T09n0262_p0024c05），阿含亦常用；「不死門」不見於任何語料。"
    status: adopted
    decision: "Honk 2026-11-28 同意"
  - lemma: Sahampati
    canonical: 娑婆世界主梵天
    variants: [梵天]
    forbidden: [娑漢波提]
    historical_notes: "羅什作「娑婆世界主梵天王」（T09n0262_p0002a18）。worker 自造「娑漢波提」不見於任何語料。首次出現用全稱，其後可簡稱「梵天」。"
    status: adopted
    decision: "Honk 2026-11-28 同意"
  - lemma: bhante（稱呼佛陀）
    canonical: 世尊
    variants: []
    forbidden: [大德]
    semantic_notes: "比丘、天人直接稱呼佛陀時作「世尊」；「大德」在羅什譯典中用於稱呼比丘（如「大德須菩提」），不用於佛陀。比丘之間的 bhante／āvuso 另議。"
    status: adopted
    decision: "Honk 2026-11-28 同意"
  - {lemma: idappaccayatā paṭiccasamuppāda, canonical: 此緣性、緣起, semantic_notes: "首次出現附譯注。", status: provisional}
  - {lemma: upadhi, canonical: 依, semantic_notes: "sabbūpadhipaṭinissagga 作「捨離一切依」。", status: provisional}
  - {lemma: ālaya, canonical: 執著, variants: [樂著], status: provisional}
  - {lemma: sugata, canonical: 善逝, status: provisional}
  - {lemma: arahant sammāsambuddha, canonical: 阿羅漢、正等覺, status: provisional}
  - {lemma: buddhacakkhu, canonical: 佛眼, historical_notes: "「我以佛眼觀」T09n0262_p0009b25。", status: provisional}
  - {lemma: brahmaloka, canonical: 梵天界, variants: [梵界], status: provisional}
  - {lemma: indriya, canonical: 根, status: provisional}
  - {lemma: saddhā, canonical: 信, status: provisional}

  # ── 法句雙品（Dhp 1–20，lexicon v0.5 暫定）────────────
  - {lemma: mano / citta, canonical: 意 / 心, semantic_notes: "同篇並出時區分；Dhp 1–2 mano 作「意」。", status: provisional}
  - {lemma: vera / avera, canonical: 怨 / 無怨, status: provisional}
  - {lemma: subha / asubha, canonical: 淨 / 不淨, status: provisional}
  - {lemma: vīriya, canonical: 精進, status: provisional}
  - {lemma: kāsāva, canonical: 袈裟, status: provisional}
  - {lemma: sīla, canonical: 戒, status: provisional}
  - {lemma: rāga, canonical: 貪, variants: [貪欲], status: provisional}
  - {lemma: pāpa / puñña, canonical: 惡 / 福, status: provisional}
  - {lemma: duggati / sugati, canonical: 惡趣 / 善趣, status: provisional}
  - {lemma: sāmañña, canonical: 沙門分, status: provisional}
  - {lemma: thera, canonical: 長老, status: provisional}


========== 鳩摩羅什 style profile（只學寫法，不學義理） ==========

# 鳩摩羅什 Style Profile v0.1

> 長安計畫 Phase 0 產出（2026-11-28）。依據：羅什 corpus 計量（`corpus/stats/`）與 20 組同經異譯的逐品標註
> （`corpus/annotations/`，319 條引文經腳本逐字驗證）。例證出處為 CBETA 行號。
>
> **doctrine firewall**：以下例證只示範「怎麼寫」。例句內容多屬大乘經論（如「佛身者即法身也」），
> 不得因此把其中的義理或用語帶進尼柯耶譯文（spec §0.2、§1.2）。
>
> **計量限制**：子句與句長以 CBETA 現代標點切分，各組一致，可比較，但不是羅什原本的斷句。

## 總覽：羅什不是「更古雅」，而是「更像漢語」

計量結果推翻了一個常見印象：羅什風味**不是四字化、不是駢儷化、也不是虛詞文言化**。

| 指標（散文） | 羅什 | 對照 |
|---|---|---|
| 四字節拍（4 字＋4+4 的 8 字子句） | 法華 61%、維摩 60%、核心全體 38% | 竺法護法華 77%、長阿含 63%、玄奘維摩 61% |
| 相鄰子句等長（排比密度） | 法華 30% | 竺法護法華 39%、長阿含 41% |
| 每句子句數 | 法華 3.5 | 竺法護法華 4.5 |
| 篇幅（以羅什為 1.0） | 1.0 | 竺法護法華 1.22、玄奘維摩 1.51、玄奘阿彌陀 1.95；支謙維摩 0.92（靠刪內容） |
| 之／者／也（每千字） | 維摩 6.7／11.3／2.7 | 支謙維摩 11.4／19.0／4.1 |
| 是（每千字，含判斷詞與指示詞） | 核心 27.0 | 竺法護 8.3、長阿含 12.1 |
| 此（每千字） | 核心 4.0 | 長阿含 9.7、中阿含 9.6 |

羅什的特色是：**刪冗字不刪內容、話題先行的漢語語序、承前省略、輕連接、節奏服務結構**。
他用的四字句比竺法護少，但用在「該整齊的地方」（描寫、勸誡、排比收束）；說理與敘事時長短自由。

---

## K1　刪冗字，不刪命題

羅什刪掉的是：重複的尊號串、每段都重複的過場動作、近義詞疊用、已知訊息的複述。命題本身保留。

- 竺法護「稽首佛足，捨眾而退」→ 羅什「即從座起，**禮佛而退**」（T09n0262_p0007a08；T09n0263_p0069b19）
- 菩提流支「如常敷座，結加趺坐，端身而住，正念不動」→ 羅什「收衣鉢，洗足已，**敷座而坐**」（T08n0235_p0748c23；T08n0236a_p0752c17）
- 他譯在佛答「莫作是說」後把問題原句複述一遍；羅什只寫「**莫作是說**」（T08n0235_p0749a27）
- 篇幅上，羅什比竺法護、玄奘短 20–50%，但不像支謙靠刪內容取得簡短。

**長安適用**：只取「刪冗字」，不取「刪命題」。spec §1.1 不變。巴利的同位重述、尊號串、格位標記造成的冗字可以刪。

## K2　公式性重複：保留框架，壓縮框架內的冗餘

這是 Q1 的主要證據。羅什**不是一律壓縮，也不是一律保留**，而是分辨：

**保留**——重複本身就是結構（疊句、排比的骨架）時：
- 「**直心是菩薩淨土**——菩薩成佛時，不諂眾生來生其國；深心是菩薩淨土……」整串疊句完整保留（T14n0475_p0538b01）
- 小品三乘：「欲學聲聞地，當聞是般若波羅蜜，受持讀誦，如說修行。欲學辟支佛地，……」三段照列（T08n0227_p0537b22）
- 法華方便品過去、未來、現在諸佛三段幾乎逐字重複，竺法護反而併成「去來現在亦復如是」

**壓縮**——列舉的中間項、每段重複的引導句與結句、已確立的公式：
- **首尾詳列、中間省併**：「不觀色，不觀色如，不觀色性，不觀受、想、行、識，不觀識如，不觀識性」（T14n0475_p0555a02）
- **一次立式，餘者「亦復如是」**：「是病非地大，亦不離地大；水、火、風大，亦復如是」（T14n0475_p0544c15）；玄奘另作總括
- **「乃至」跨越中段**：「無明畢竟滅故，諸行亦畢竟滅，乃至生畢竟滅故，老死亦畢竟滅」（T14n0475_p0556c11）；
  「西南方乃至下方，亦復如是」（T09n0262_p0024b09），竺法護逐方列出（T09n0263_p0091a22）
- **結句只出一次**：「譬如幻師，見所幻人，菩薩觀眾生為若此。如智者見水中月，如鏡中見其面像……」（T14n0475_p0547b01）；
  支謙每喻後都重複「菩薩觀人物為若此」（T14n0474_p0528a12）
- 次要證據（合譯律典）：《十誦律》轉法輪經把集、滅、道三諦併入一句公式（T23n1435_p0448c）

**判讀**：羅什壓縮的對象，是讀者已經掌握句型之後的「機械性重複」；結構性的疊句他會保留，甚至加以規整。

## K3　承前省略主語、受詞與引語標記

- 「即解瓔珞價直百千以上之，**不肯取**」——主語（維摩詰）、受詞（瓔珞）都承前省略；玄奘補「彼」（T14n0475_p0544a05）
- 「天女即問：『何謂法樂？』**答言**」——答話者不再寫名字（T14n0475_p0543a29）
- 問答密集處連「佛言」「須菩提言」都省去，直接以引語交替推進（金剛五眼、小品初品）
- 「於意云何」固定省去「汝」（金剛全經）

## K4　話題先行的漢語語序

羅什把貼近原典格位結構的語序，改成漢語「先說話題，再說評論」：

- 玄奘「於如是身應生厭離」→ 羅什「**此可患厭**，當樂佛身」（T14n0476_p0561a09；T14n0475_p0539b29）
- 玄奘「云何菩薩觀諸有情」→ 羅什「**菩薩云何**觀於眾生」（T14n0476_p0572c06；T14n0475_p0547a29）
- 「**外道、梵志**若聞此語」——主語提到「若」之前（T14n0475_p0542a13）
- 「如是我聞」（竺法護作「聞如是」）

**長安適用**：避免「於＋受事＋動詞」的格位語序。現行 SN 56.11 baseline 的「我於『此是苦聖諦』，先未聞法中，生眼……」正是羅什會改掉的句式。

## K5　節奏服務結構：整齊處整齊，說理處自由

- 描寫與獨白用四字串：「自念老朽，多有財物，金銀珍寶，倉庫盈溢」（T09n0262_p0016c07）
- 勸誡與對比用四字對仗：「其未信者，當令生信，其已信者，當為作護」（T14n0475_p0556a12）
- 說理用三三、四四交錯：「若有縛，則有解；若本無縛，其誰求解？」（T14n0475_p0551c07）
- 用三字短句串：「所謂諸法如是相，如是性，如是體……」（T09n0262_p0005c11）
- 計量上，羅什的四字節拍與排比密度都低於竺法護與長阿含：他不是用四字句鋪滿，而是讓節奏貼合句子功能。

## K6　公式固定，非公式求變

- 公式（如「如說修行」「亦復如是」「於意云何」）全經固定不變。
- 非公式的近義重複則刻意變換：「如是道**無量**，所行**無有涯**，智慧**無邊際**，度脫**無數**眾」
  （T14n0475_p0550b22）；玄奘四句連用「無邊」（T14n0476_p0577a05）。
- 指稱同一部經時交替用「是經」「要者」「斯經」，避免同詞連複（維摩囑累品）。

## K7　輕連接、直接推進

- 讓步句省「雖」留「而」：「觀於無常，**而**不厭善本」（T14n0475_p0554c06）
- 頂真代替假設框：「不動**則**無念，無念**則**無分別」（T14n0475_p0550c13）
- 反詰收束：「轉輪聖王以少福故，尚得無病，**豈況**如來」（T14n0475_p0542a11）
- 「所以者何？」設問推進，答語直接接上，不加「勿生疑惑」之類過渡。

## K8　詞彙：漢語熟詞、雙音節、通行音譯、不夾注

- 用漢語固有、生動的熟詞：「狐疑不信」（T08n0235_p0751a05）、「眾中之糟糠」（T09n0262_p0007c15）、「伶俜辛苦」、「以智慧劍，破煩惱賊」（T14n0475_p0554b21）
- 雙音節化：禪定、智慧（玄奘作「靜慮」「般若」或單音節「戒、忍」）
- 重要稱號沿用已通行的音譯（阿耨多羅三藐三菩提、維摩詰、娑婆），不像玄奘全面改譯
- **不在正文夾注**：支謙「漢言無垢稱」一類訓釋，羅什一概不用
- 指示詞多用「是」（是人、是法、是苦），少用「此」：「**是苦，是苦集，是苦滅，是苦滅道**」（T09n0262_p0025a04）

## K9　判斷句與具象

- 「……者……也」判斷句：「所以者何？佛身者即法身也」（T14n0475_p0539b29，僅取句式）
- 詞類活用：「眾人不請，**友**而安之」（T14n0475_p0537a11）
- 以具體物象代替抽象讚嘆（「四柱寶臺，四面嚴飾，不相障蔽」）

## 直接對應 SN 56.11 的例證

- 諸天宣告：羅什「若沙門、婆羅門，若天、魔、梵及**餘世間所不能轉**」（T09n0262_p0025a02）
  ↔ 長安 baseline「非沙門、婆羅門、天、魔、梵天，及世間餘眾所能逆轉」
- 四諦：「是苦，是苦集，是苦滅，是苦滅道」（T09n0262_p0025a04）↔ baseline「此是苦聖諦」
- 法眼：「遠塵離垢，得法眼淨」（T09n0262_p0061a03）↔ baseline「遠塵離垢法眼生」（lexicon v0.3 已改）

---

## 對長安的建議（rules v0.4 草案）

| 規則 | 依據 | 內容 |
|---|---|---|
| R7 刪冗字不刪命題 | K1 | 刪去巴利格位、同位重述、尊號串造成的冗字；命題全數保留 |
| R8 承前省略 | K3 | 主語、受詞、說話者標記已明確時省略；不確定時保留 |
| R9 話題先行 | K4 | 改寫「於＋受事＋動詞」等格位語序為漢語話題—評論語序 |
| R10 節奏貼合功能 | K5 | 描寫、勸誡、排比收束用四字；說理、敘事長短自由；不追求四字比例 |
| R11 公式固定、非公式求變 | K6 | 公式一字不改；非公式的近義重複換詞 |
| R12 輕連接 | K7 | 少用「雖」「若……則」框架；問答直接推進 |
| R13 指示詞與虛詞 | K8 + 計量 | 指示詞優先用「是」；「於」「此」不堆疊；少用「之」「也」作裝飾 |
| R14 不夾注 | K8 | 維持現行（譯注在 notes） |
| Q1 重複壓縮 | K2 | 見下 |

### Q1 現況（2026-11-28）

Honk 決定暫時維持 C（不寫死政策），但研究方向明確偏向壓縮，並要求區分 semantic compression（不允許）與
formulaic / oral-formula compression（可研究）。詳見 docs/phase0-kumarajiva-corpus.md「Q1 補充」。
以下為 coordinator 先前的建議，保留作為研究起點。

### Q1 建議（coordinator 原提案）

羅什的作法是 K2 所說的「保留框架，壓縮框架內的機械性重複」。建議長安採 **B 的受限版**：

- **正式譯本**保留所有結構性重複（例如四聖諦各自的三轉，每一轉都是獨立命題）。
- **可壓縮的**只有：同一公式在**同一段內**連續套用到並列項時，第二項以後用「亦復如是」或「乃至」；
  以及每項都重複的引導句與結句。
- 每處壓縮都標記，並能還原成完整版（spec §4 的 provenance 要求不變）。
- 底本自己已用 `…pe…` 省略的地方，依 R1 展開後，才適用上述判斷。

以 SN 56.11 為例：三轉十二行相是十二個不同命題，**不壓縮**；諸天傳聲的宣告詞是同一句話逐層重複，
可依羅什作法只在第一層與最後一層寫全，中間「乃至」帶過。


========== 羅什句型庫（遇到這些公式時的預設寫法） ==========

# 羅什句型庫 v0.1（style profile v0.2 附錄）

> 長安計畫 Phase 0（2026-11-28）。SN 56.11 盲測顯示，效果最好的修改幾乎都是「羅什在同一情境怎麼寫，我們就怎麼寫」。
> 本句型庫把早期佛典常見公式對應到羅什譯典的實際寫法，供 worker 直接參照。
>
> - 頻率：每十萬字出現次數，來自 `scripts/corpus_patterns.py`（`corpus/stats/patterns.json`）。「羅什」= 核心語料；阿含 = 長／中／雜。
> - 出處：CBETA 行號。
> - **doctrine firewall**：例句多出自大乘經論，只取句式，不取內容（spec §0.2）。
> - **術語換字仍走 lexicon 送審**：句型庫只管句式；牽涉譯名改變的（如 vitakka／vicāra 的「覺／觀」）列在文末待審。
> - 句型是**預設寫法**，不是硬性規定。上下文不合時可以不用，但要在 deviations 或 notes 說明。

## 敘事框架

### P01　開經
- **巴利**：Evaṁ me sutaṁ—ekaṁ samayaṁ bhagavā X viharati Y.
- **長安寫法**：「如是我聞：一時，佛住 Y。」（有同行大眾時接「與……俱」）
- **證據**：「如是我聞：一時，佛住王舍城耆闍崛山中，與大比丘眾萬二千人俱」（T09n0262_p0001c19）；
  「如是我聞：一時，佛在毘耶離菴羅樹園」（T14n0475_p0537a07）。中阿含作「聞如是：一時，佛遊……」，羅什不用。
- **注意**：主語用「佛」或「世尊」皆可，同一經內統一。

### P02　告比丘與應諾
- **巴利**：Tatra kho bhagavā bhikkhū āmantesi: “bhikkhavo”ti. “Bhadante”ti te bhikkhū bhagavato paccassosuṁ. Bhagavā etadavoca—
- **長安寫法**：「佛告諸比丘：……」；比丘應諾作「唯然，世尊！」
- **證據**：「佛告諸比丘：『乃往過去……』」（T09n0262_p0022a19）；「唯然，世尊！願樂欲聞」（T09n0262_p0007a14）。
  羅什核心語料幾乎不用阿含常見的「爾時世尊告諸比丘」（雜阿含每十萬字 113 次，羅什 0）。
- **注意**：「bhikkhavo—bhadante」的呼應若只是程序性的，可依 R7 併入「佛告諸比丘」，不必逐字譯出應諾；有敘事意義時保留「唯然，世尊」。

### P03　來詣、禮足、坐一面
- **巴利**：upasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ekamantaṁ nisīdi.
- **長安寫法**：「往詣佛所，頭面禮足，却坐一面。」（站立用「却住一面」）
- **證據**：「到於佛前，頭面禮足，却住一面」（T09n0262_p0027b21）；「頭面禮足，却坐一面」（T08n0227_p0586a04）。
  雜阿含的「稽首禮足，退坐一面」（每十萬字 42 次）羅什不用。
- **注意**：四字一拍，三拍完成整個動作，不必譯出 upasaṅkamitvā 的分詞結構。

### P04　發問
- **巴利**：Ekamantaṁ nisinno kho … bhagavantaṁ etadavoca—
- **長安寫法**：「而白佛言：『世尊！……』」
- **證據**：「舍利弗知四眾心疑，自亦未了，而白佛言：『世尊！何因何緣……』」（T09n0262_p0006b07）。羅什核心每十萬字「白佛言世尊」75 次。
- **注意**：坐定的動作已在 P03 交代時，「坐一面已」不必重複（R7、R8）。

### P05　經末歡喜
- **巴利**：Idamavoca bhagavā. Attamanā te bhikkhū bhagavato bhāsitaṁ abhinandun.
- **長安寫法**：「佛說是經已，諸比丘聞佛所說，皆大歡喜。」（Honk 2026-11-28 審定）
- **證據**：「聞佛所說，皆大歡喜」（T09n0262_p0053a03）；「聞佛所說，皆大歡喜，信受奉行」（T08n0235_p0752c02）；
  「皆大歡喜，受持佛語，作禮而去」（T09n0262_p0062a29）。阿含常見的「歡喜奉行」羅什核心一次也沒用。
- **注意**：「皆大」「奉行」都略強於 attamanā／abhinandun。命題上是「心生歡喜、欣受所說」，
  Honk 選「皆大歡喜」：它本來就是中文常用語，讀起來順；也因為常用，強度在文化上早已降級，不會讀成加強。

### P06　設問與應答
- **巴利**：Taṁ kiṁ maññatha, bhikkhave … “No hetaṁ, bhante.” / “Evaṁ, bhante.”
- **長安寫法**：「於意云何？」答「不也，世尊！」「如是，世尊！」
- **證據**：「舍利弗！於汝意云何……寧有虛妄不？」舍利弗言：「不也，世尊！」（T09n0262_p0013a02–03）。
  羅什核心「於意云何」每十萬字 33 次、「不也，世尊」19 次；金剛經全經以此推進。
- **注意**：密集問答時，省去「舍利弗言」「佛言」，直接以引語交替（profile K3）。

### P07　無常、苦、無我
- **巴利**：Rūpaṁ niccaṁ vā aniccaṁ vā? Aniccaṁ, bhante. Yaṁ panāniccaṁ dukkhaṁ vā taṁ sukhaṁ vā? Dukkhaṁ, bhante. …
- **長安寫法**（結合 P06）：「於意云何？色為常、為無常？」「無常，世尊！」「若無常，是苦、是樂？」「苦，世尊！」……
  論說時用「若無常即是苦，若苦即是無我」。
- **證據**：「佛常自說：若無常即是苦，若苦即是無我」（T32n1646_p0335b24）；「無常故苦，苦故不自在」（T15n0614_p0279a15）。
- **注意**：羅什語料**沒有**這組問答的直接例證；問答句型由 P06 推得，屬建構，使用時在 notes 標明。

### P08　證悟宣言
- **巴利**：Khīṇā jāti, vusitaṁ brahmacariyaṁ, kataṁ karaṇīyaṁ, nāparaṁ itthattāyā.
- **長安寫法**：「我生已盡，梵行已立，所作已辦，不受後有。」
- **證據**：「我生已盡、梵行已立、所作已辦」（T23n1435_p0129a25）；「從是身更不受後有」（T23n1435_p0241c28）；
  大品作「我生已盡、梵行已作，從今世不復見後世」（T08n0223_p0255b21）。
- **注意**：四個四字句，也是現代讀者最熟悉的版本；SN 56.11 的「此是最後生，今無後有」是另一個公式（antimā jāti），不要混用。

### P09　法眼淨
- **巴利**：virajaṁ vītamalaṁ dhammacakkhuṁ udapādi
- **長安寫法**：「遠塵離垢，得法眼淨。」（lexicon v0.3，Honk 已審定）
- **證據**：T09n0262_p0061a03、T14n0475_p0539a05。

### P10　默然許可
- **巴利**：Adhivāsesi bhagavā tuṇhībhāvena.
- **長安寫法**：「默然許之。」受供時「佛默然受請。」
- **證據**：「爾時大通智勝如來默然許之」（T09n0262_p0023b22）；「佛默然受請」（T23n1435_p0049b12）。

### P11　起座禮繞而去
- **巴利**：uṭṭhāyāsanā bhagavantaṁ abhivādetvā padakkhiṇaṁ katvā pakkāmi
- **長安寫法**：「即從座起，頭面禮足，繞佛三匝而去。」（簡作「禮佛而退」）
- **證據**：「頭面禮足，繞佛三匝」（T09n0262_p0060b12）；「即從座起，禮佛而退」（T09n0262_p0007a08）。

### P12　思惟
- **巴利**：rahogatassa paṭisallīnassa evaṁ cetaso parivitakko udapādi
- **長安寫法**：「獨坐思惟：『……』」；一般心念用「作是念：『……』」
- **證據**：「獨坐思惟：『寧有供養殊過此者？』」（T14n0475_p0556b13）；「爾時彌勒菩薩作是念」（T09n0262_p0002b24）。

### P13　天人傳聲
- **巴利**：devā saddamanussāvesuṁ
- **長安寫法**：「唱言」；聲勢大時「高聲唱言」
- **證據**：「是時地神高聲大聲唱言」（T23n1435_p0448c20）。

## 說法框架

### P14　諦聽
- **巴利**：Taṁ suṇātha, sādhukaṁ manasi karotha, bhāsissāmi.
- **長安寫法**：「諦聽，諦聽！善思念之，當為汝說。」
- **證據**：T14n0475_p0538a19。

### P15　列舉設問
- **巴利**：Pañcime, bhikkhave, … Katame pañca?
- **長安寫法**：「有五法……何等為五？」；解釋單一概念用「何謂為 X？」
- **證據**：「此室常現八未曾有難得之法。何等為八？」（T14n0475_p0548b04）；「何謂為悲？」（T14n0475_p0547c04）。

### P16　譬喻
- **巴利**：Seyyathāpi, bhikkhave, …
- **長安寫法**：「譬如……」，結合用「……亦復如是」
- **證據**：羅什核心「譬如」每十萬字 46 次、「猶如」10 次；長阿含、中阿含反之（「猶如」54、61 次）。
  「譬如優曇花，一切皆愛樂」（T09n0262_p0010a28）。

### P17　讚歎
- **巴利**：Acchariyaṁ, bhante, abbhutaṁ, bhante. / Sādhu sādhu.
- **長安寫法**：「希有，世尊！」「得未曾有」「善哉，善哉！」
- **證據**：「希有世尊！」（T08n0235_p0748c26）；「得未曾有」（T09n0262_p0002b15）；「善哉，善哉！如汝所言」（T09n0262_p0013a11）。

### P18　四禪
- **巴利**：vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ vivekajaṁ pītisukhaṁ paṭhamaṁ jhānaṁ upasampajja viharati …
- **長安寫法**：「離欲、離惡不善法，有思有察，離生喜樂，入初禪。思察止息，內心清淨，一心無思無察，定生喜樂，入第二禪……」（句式依羅什，譯名依 lexicon v0.4）
- **證據**：T08n0223_p0243a12–13（大品），T25n1509_p0381b15（大智度論）。
- **注意**：羅什作「有覺有觀」。vitakka／vicāra 已由 Honk 審定為「思／察」（lexicon v0.4），首次出現附譯注說明經文定義與另一派解讀。

### P19　皈依
- **巴利**：Esāhaṁ bhagavantaṁ saraṇaṁ gacchāmi dhammañca bhikkhusaṅghañca. Upāsakaṁ maṁ bhagavā dhāretu ajjatagge pāṇupetaṁ saraṇaṁ gataṁ.
- **長安寫法**：「我今歸依佛、歸依法、歸依僧，願佛聽我為優婆塞，從今日始，盡形壽歸依。」
- **證據**：「歸依佛、歸依法、歸依僧」（T08n0223_p0394a18）；「盡形壽」（T08n0227_p0543a10）。

### P20　善來出家
- **巴利**：Ehi bhikkhū
- **長安寫法**：「善來，比丘！」
- **證據**：T32n1646_p0241c25。

## 待 Honk 選擇

| 項目 | 選項 | coordinator 建議 |
|---|---|---|
| P05 經末歡喜 | **已審定：B「聞佛所說，皆大歡喜」**（Honk：常用語強度已在文化上降級，閱讀較順） | — |
| P18 vitakka／vicāra | **已審定：「思／察」**（有思有察；依經文定義，譯注交代另一派讀法） | — |

## 尚無羅什證據的公式（之後補）

- 善說法（svākkhāto bhagavatā dhammo …）
- 無常苦無我問答的完整問答形式（P07 為建構）
- 緣起公式（imasmiṁ sati idaṁ hoti …）——可從大智度論引文補查


========== 底本 dhp1-20（巴利，segment id<TAB>原文） ==========

dhp1:0.1	Khuddakanikāya
dhp1:0.2	Dhammapada
dhp1:0.3	Yamakavagga
dhp1:0.4	Cakkhupālattheravatthu
dhp1:1	Manopubbaṅgamā dhammā,
dhp1:2	manoseṭṭhā manomayā;
dhp1:3	Manasā ce paduṭṭhena,
dhp1:4	bhāsati vā karoti vā;
dhp1:5	Tato naṁ dukkhamanveti,
dhp1:6	cakkaṁva vahato padaṁ.
dhp2:0	Maṭṭhakuṇḍalīvatthu
dhp2:1	Manopubbaṅgamā dhammā,
dhp2:2	manoseṭṭhā manomayā;
dhp2:3	Manasā ce pasannena,
dhp2:4	bhāsati vā karoti vā;
dhp2:5	Tato naṁ sukhamanveti,
dhp2:6	chāyāva anapāyinī.
    [異讀] anapāyinī → anupāyinī (sya-all, mr)
dhp3:0	Tissattheravatthu
dhp3:1	Akkocchi maṁ avadhi maṁ,
dhp3:2	ajini maṁ ahāsi me;
    [異讀] ajini → ajinī (?)
dhp3:3	Ye ca taṁ upanayhanti,
dhp3:4	veraṁ tesaṁ na sammati.
dhp4:1	Akkocchi maṁ avadhi maṁ,
dhp4:2	ajini maṁ ahāsi me;
dhp4:3	Ye ca taṁ nupanayhanti,
dhp4:4	veraṁ tesūpasammati.
dhp5:0	Kāḷayakkhinīvatthu
dhp5:1	Na hi verena verāni,
dhp5:2	sammantīdha kudācanaṁ;
dhp5:3	Averena ca sammanti,
dhp5:4	esa dhammo sanantano.
dhp6:0	Kosambakavatthu
dhp6:1	Pare ca na vijānanti,
dhp6:2	mayamettha yamāmase;
dhp6:3	Ye ca tattha vijānanti,
dhp6:4	tato sammanti medhagā.
dhp7:0	Mahākāḷattheravatthu
dhp7:1	Subhānupassiṁ viharantaṁ,
dhp7:2	indriyesu asaṁvutaṁ;
dhp7:3	Bhojanamhi cāmattaññuṁ,
dhp7:4	kusītaṁ hīnavīriyaṁ;
dhp7:5	Taṁ ve pasahati māro,
dhp7:6	vāto rukkhaṁva dubbalaṁ.
dhp8:1	Asubhānupassiṁ viharantaṁ,
dhp8:2	Indriyesu susaṁvutaṁ;
dhp8:3	Bhojanamhi ca mattaññuṁ,
dhp8:4	Saddhaṁ āraddhavīriyaṁ;
dhp8:5	Taṁ ve nappasahati māro,
dhp8:6	Vāto selaṁva pabbataṁ.
dhp9:0	Devadattavatthu
dhp9:1	Anikkasāvo kāsāvaṁ,
dhp9:2	yo vatthaṁ paridahissati;
dhp9:3	Apeto damasaccena,
dhp9:4	na so kāsāvamarahati.
dhp10:1	Yo ca vantakasāvassa,
dhp10:2	sīlesu susamāhito;
dhp10:3	Upeto damasaccena,
dhp10:4	sa ve kāsāvamarahati.
dhp11:0	Sāriputtattheravatthu
dhp11:1	Asāre sāramatino,
dhp11:2	sāre cāsāradassino;
dhp11:3	Te sāraṁ nādhigacchanti,
dhp11:4	micchāsaṅkappagocarā.
dhp12:1	Sārañca sārato ñatvā,
dhp12:2	asārañca asārato;
dhp12:3	Te sāraṁ adhigacchanti,
dhp12:4	sammāsaṅkappagocarā.
dhp13:0	Nandattheravatthu
dhp13:1	Yathā agāraṁ ducchannaṁ,
dhp13:2	vuṭṭhī samativijjhati;
dhp13:3	Evaṁ abhāvitaṁ cittaṁ,
dhp13:4	rāgo samativijjhati.
dhp14:1	Yathā agāraṁ suchannaṁ,
dhp14:2	vuṭṭhī na samativijjhati;
dhp14:3	Evaṁ subhāvitaṁ cittaṁ,
dhp14:4	rāgo na samativijjhati.
dhp15:0	Cundasūkarikavatthu
dhp15:1	Idha socati pecca socati,
dhp15:2	Pāpakārī ubhayattha socati;
dhp15:3	So socati so vihaññati,
dhp15:4	Disvā kammakiliṭṭhamattano.
dhp16:0	Dhammikaupāsakavatthu
dhp16:1	Idha modati pecca modati,
dhp16:2	Katapuñño ubhayattha modati;
dhp16:3	So modati so pamodati,
dhp16:4	Disvā kammavisuddhimattano.
dhp17:0	Devadattavatthu
dhp17:1	Idha tappati pecca tappati,
dhp17:2	Pāpakārī ubhayattha tappati;
    [異讀] Pāpakārī → pāpakāri (?)
dhp17:3	“Pāpaṁ me katan”ti tappati,
dhp17:4	Bhiyyo tappati duggatiṁ gato.
dhp18:0	Sumanadevīvatthu
dhp18:1	Idha nandati pecca nandati,
dhp18:2	Katapuñño ubhayattha nandati;
dhp18:3	“Puññaṁ me katan”ti nandati,
dhp18:4	Bhiyyo nandati suggatiṁ gato.
dhp19:0	Dvesahāyakabhikkhuvatthu
dhp19:1	Bahumpi ce saṁhita bhāsamāno,
    [異讀] saṁhita → sahitaṁ (bj, sya-all, km, pts1ed, pts2ed)
dhp19:2	Na takkaro hoti naro pamatto;
dhp19:3	Gopova gāvo gaṇayaṁ paresaṁ,
dhp19:4	Na bhāgavā sāmaññassa hoti.
dhp20:1	Appampi ce saṁhita bhāsamāno,
dhp20:2	Dhammassa hoti anudhammacārī;
dhp20:3	Rāgañca dosañca pahāya mohaṁ,
dhp20:4	Sammappajāno suvimuttacitto;
dhp20:5	Anupādiyāno idha vā huraṁ vā,
dhp20:6	Sa bhāgavā sāmaññassa hoti.
dhp20:7	Yamakavaggo paṭhamo.


========== Layer B 語義基線（run 20261128T145804Z_literal_gemini-4-hydrogen-high_x1） ==========

segments:
- id: dhp1:0.1
  text: 小部
- id: dhp1:0.2
  text: 法句
  notes: 依字面譯 Dhammapada（dhamma＋pada），不依漢譯習慣增「經」字。
- id: dhp1:0.3
  text: 雙品
- id: dhp1:0.4
  text: 眼護長老故事
  notes: Cakkhupāla 直譯為「眼護」（亦可音譯遮俱波羅）；thera 為「長老」，vatthu 為「故事／因緣」。
- id: dhp1:1
  text: 諸法以意為先導，
  notes: mano 譯「意」以區別於 dhp13-14 之 citta（心）；dhammā 暫譯「諸法」以保留多義性。
- id: dhp1:2
  text: 以意為最勝、由意所成；
- id: dhp1:3
  text: 若以染壞之意，
  notes: ce 表條件「若」；paduṭṭha（pa-duṭṭha）指敗壞、染污、懷惡。
- id: dhp1:4
  text: 或言說、或造作；
- id: dhp1:5
  text: 由此，苦隨逐彼，
  notes: dukkha 依 lexicon 作「苦」；tato 作「由此」，顯式保留指示受詞 naṁ（彼）。
- id: dhp1:6
  text: 猶如車輪隨逐負載者之足。
  notes: vahato 為 vahati 之現在分詞屬格單數「負載者／拉車者」，傳統注釋指挽車之牛；句中補出承前省略之動詞「隨逐」。
- id: dhp2:0
  text: 摩吒軍荼利故事
  notes: Maṭṭhakuṇḍalī 字面義為「戴磨光耳環者」。
- id: dhp2:1
  text: 諸法以意為先導，
- id: dhp2:2
  text: 以意為最勝、由意所成；
- id: dhp2:3
  text: 若以澄淨之意，
  notes: pasannena 為 pasīdati 之過去分詞具格，指清淨、澄明、信悅。
- id: dhp2:4
  text: 或言說、或造作；
- id: dhp2:5
  text: 由此，樂隨逐彼，
- id: dhp2:6
  text: 猶如不相離之影隨逐。
  notes: 依底本 anapāyinī（不離去）譯「不相離」；句末「隨逐」承前 dhp2:5 動詞。
- id: dhp3:0
  text: 帝須長老故事
- id: dhp3:1
  text: 「彼罵我、彼打我，
  notes: 原文無引號與 ti，然上下文（taṁ）顯示此二句為所懷念頭之直接引述；avadhi 指擊打、傷害。
- id: dhp3:2
  text: 彼勝我、彼奪我物」；
  notes: 異讀 ajini → ajinī 為韻律母音長短之別，義不變；me 表「我的／從我（處）」。
- id: dhp3:3
  text: 凡對彼事懷結怨恨者，
- id: dhp3:4
  text: 彼等之怨恨不息滅。
- id: dhp4:1
  text: 「彼罵我、彼打我，
- id: dhp4:2
  text: 彼勝我、彼奪我物」；
- id: dhp4:3
  text: 凡對彼事不懷結怨恨者，
- id: dhp4:4
  text: 於彼等之中，怨恨息滅。
  notes: 保留 tesu 之處格「於彼等之中」，以與 dhp3:4 之屬格 tesaṁ（彼等之）區分。
- id: dhp5:0
  text: 黑夜叉女故事
  notes: Kāḷayakkhinī 直譯「黑夜叉女」。
- id: dhp5:1
  text: 誠然，諸怨恨不以怨恨
  notes: hi 作「誠然」；保留 verena（具格，以怨恨）與 verāni（主格複數，諸怨恨）。
- id: dhp5:2
  text: 而於此世任何時候息滅；
  notes: sammantīdha kudācanaṁ = sammanti + idha（於此世）+ kudācanaṁ（任何時候），與上句 na 構成「從不息滅」。
- id: dhp5:3
  text: 而以無怨恨息滅，
- id: dhp5:4
  text: 此乃恆久之法。
  notes: sanantano 為「恆久、古老、永恆」；dhammo 暫譯「法（法則）」。
- id: dhp6:0
  text: 憍賞彌人故事
  notes: Kosambaka 為「憍賞彌（城）之人」，注釋指憍賞彌諸諍論比丘。
- id: dhp6:1
  text: 他人不知：
- id: dhp6:2
  text: 「我們於此終將滅盡」；
  notes: yamāmase 為詞義與語法歧義處，詳見 uncertainties。
- id: dhp6:3
  text: 而凡於彼處了知者，
- id: dhp6:4
  text: 由此，諸爭鬥息滅。
- id: dhp7:0
  text: 大黑長老故事
  notes: Mahākāḷa 直譯「大黑」（亦可音譯摩訶迦羅）。
- id: dhp7:1
  text: 隨觀淨而住者、
  notes: subha 在修行觀想脈絡作「淨（美妙、可意）」；viharantaṁ 為「安住／生活者」。
- id: dhp7:2
  text: 於諸根不防護者、
- id: dhp7:3
  text: 且於飲食不知節量者、
- id: dhp7:4
  text: 懈怠而精進劣弱者，
- id: dhp7:5
  text: 魔實摧伏彼，
  notes: māro 依 lexicon 作「魔」。
- id: dhp7:6
  text: 猶如風摧伏弱樹。
  notes: 承前 dhp7:5 動詞「摧伏」。
- id: dhp8:1
  text: 隨觀不淨而住者、
- id: dhp8:2
  text: 於諸根善防護者、
- id: dhp8:3
  text: 且於飲食知節量者、
- id: dhp8:4
  text: 具信而發起精進者，
- id: dhp8:5
  text: 魔實不摧伏彼，
- id: dhp8:6
  text: 猶如風不摧伏石山。
  notes: selaṁ pabbataṁ 為「岩石山／石山」；承前 dhp8:5 否定動詞「不摧伏」。
- id: dhp9:0
  text: 提婆達多故事
- id: dhp9:1
  text: 未離垢穢者，袈裟
  notes: 巴利語以 anikkasāva（未離垢穢，kasāva）與 kāsāva（袈裟／染黃衣）構成雙關；kāsāvaṁ 為修飾下句 vatthaṁ（衣）之受格形容詞。
- id: dhp9:2
  text: 凡將披著此衣者，
- id: dhp9:3
  text: 遠離調伏與諦實者，
- id: dhp9:4
  text: 彼不配受袈裟。
- id: dhp10:1
  text: 而凡成為已吐棄垢穢者、
  notes: vantakasāvassa = vantakasāvo + assa（siyā，願望語氣「若成為」），非屬格語尾。
- id: dhp10:2
  text: 於諸戒行善安住者、
- id: dhp10:3
  text: 具足調伏與諦實者，
- id: dhp10:4
  text: 彼實配受袈裟。
- id: dhp11:0
  text: 舍利弗長老故事
- id: dhp11:1
  text: 於非實質作實質想者、
  notes: sāra 意為心髓、實質、真要；asāra 為非實質。
- id: dhp11:2
  text: 且於實質見為非實質者，
- id: dhp11:3
  text: 彼等不得實質，
- id: dhp11:4
  text: 彼等乃以邪思惟為行境者。
  notes: micchāsaṅkappa 對應 lexicon 之 sammāsaṅkappa（正思惟）作「邪思惟」。
- id: dhp12:1
  text: 知實質為實質，
- id: dhp12:2
  text: 亦知非實質為非實質者，
- id: dhp12:3
  text: 彼等證得實質，
- id: dhp12:4
  text: 以正思惟為行境。
  notes: sammāsaṅkappa 依 lexicon 作「正思惟」。
- id: dhp13:0
  text: 難陀長老故事
- id: dhp13:1
  text: 猶如覆蓋不善之屋舍，
- id: dhp13:2
  text: 雨水穿透之；
- id: dhp13:3
  text: 如是，未修之心，
  notes: abhāvitaṁ 對應 lexicon 之 bhāvita（已修）作「未修」；citta 譯「心」。
- id: dhp13:4
  text: 貪穿透之。
- id: dhp14:1
  text: 猶如覆蓋善密之屋舍，
- id: dhp14:2
  text: 雨水不穿透之；
- id: dhp14:3
  text: 如是，善修之心，
- id: dhp14:4
  text: 貪不穿透之。
- id: dhp15:0
  text: 屠豬者準陀故事
  notes: Cunda 為人名準陀，sūkarika 為屠豬者／養豬者。
- id: dhp15:1
  text: 於此世憂愁，逝後憂愁，
  notes: pecca 為 pa-eti 之絕對分詞，字面義「（從此世）逝去後」，即後世／死後。
- id: dhp15:2
  text: 作惡者於二處皆憂愁；
- id: dhp15:3
  text: 彼憂愁、彼受苦惱，
- id: dhp15:4
  text: 既見自身染污之業。
  notes: disvā 為絕對分詞「見……後／因見」。
- id: dhp16:0
  text: 達彌迦優婆塞故事
  notes: Dhammika 音譯達彌迦（意為「法／如法者」）；upāsaka 為「優婆塞」。
- id: dhp16:1
  text: 於此世歡喜，逝後歡喜，
- id: dhp16:2
  text: 作福者於二處皆歡喜；
- id: dhp16:3
  text: 彼歡喜、彼極歡喜，
- id: dhp16:4
  text: 既見自身業之清淨。
- id: dhp17:0
  text: 提婆達多故事
- id: dhp17:1
  text: 於此世受熱惱，逝後受熱惱，
  notes: tappati 兼有「受燒炙／煎熬」與「懊悔」義，譯「受熱惱」以保留灼熱意象。
- id: dhp17:2
  text: 作惡者於二處皆受熱惱；
  notes: 異讀 Pāpakārī → pāpakāri 為韻律母音長短之別，義不變。
- id: dhp17:3
  text: 念「惡為我所作」而受熱惱，
  notes: 保留被動結構 pāpaṁ me kataṁ（惡為我所作）。
- id: dhp17:4
  text: 往至惡趣後，受熱惱更甚。
  notes: gato 為「去至／往至」；duggati 為「惡趣」。
- id: dhp18:0
  text: 須摩那女故事
  notes: Sumanadevī 音譯須摩那，devī 為女性尊稱（字面「天女／夫人」）。
- id: dhp18:1
  text: 於此世欣悅，逝後欣悅，
  notes: nandati 譯「欣悅」，以別於 dhp16 之 modati（歡喜）。
- id: dhp18:2
  text: 作福者於二處皆欣悅；
- id: dhp18:3
  text: 念「福為我所作」而欣悅，
- id: dhp18:4
  text: 往至善趣後，欣悅更甚。
- id: dhp19:0
  text: 二友比丘故事
  notes: bhikkhu 依 lexicon 作「比丘」。
- id: dhp19:1
  text: 若雖多說集錄之言，
  notes: 底本作 saṁhita（集錄、經典匯編），異讀為 sahitaṁ（有益／合義之語，或亦指集錄經典），詳見 uncertainties。
- id: dhp19:2
  text: 然放逸之人非依彼而行者；
  notes: takkaro = taṁ-kara（依彼而行者／實行者）。
- id: dhp19:3
  text: 猶如牧牛者計算他人之諸牛，
- id: dhp19:4
  text: 彼非沙門性之有分者。
  notes: bhāgavā sāmaññassa 字面為「沙門性（沙門身分／成果）之分享者／有分者」。
- id: dhp20:1
  text: 若雖少說集錄之言，
- id: dhp20:2
  text: 然為法之隨法行者；
- id: dhp20:3
  text: 斷除貪、瞋與癡後，
  notes: pahāya 對應 lexicon 之 pahātabba / pahīna（應斷 / 已斷）譯「斷除」。
- id: dhp20:4
  text: 正了知而心善解脫者，
  notes: mutti 依 lexicon 作「解脫」，故 suvimuttacitto 作「心善解脫者」。
- id: dhp20:5
  text: 於此世或彼世皆不執取者，
  notes: anupādiyāno 依 lexicon 之 upādāna 譯「不執取者」；idha vā huraṁ vā 亦可作「內外（處）」，詳見 uncertainties。
- id: dhp20:6
  text: 彼乃沙門性之有分者。
- id: dhp20:7
  text: 雙品第一。
uncertainties:
- type: lexical
  segment: dhp1:1
  source_span: dhammā
  candidates:
  - 諸法
  - 諸心法／心理狀態
  - 諸事象
  preferred: 諸法
  confidence: 0.65
  reason: Dhp 1-2 之 dhammā 在巴利注釋指心所／心理狀態（cetasika），亦有指一切事象或善惡諸行之解讀；譯「諸法」能保留原詞多義，不預先縮窄。
- type: variant
  segment: dhp2:6
  source_span: anapāyinī
  candidates:
  - 不相離之（anapāyinī）
  - 緊隨之（anupāyinī）
  preferred: 不相離之（anapāyinī）
  confidence: 0.75
  reason: 緬版等底本作 anapāyinī（不離去），暹羅版與異讀（sya-all, mr）作 anupāyinī（隨行）；兩者意象相近，依底本作「不相離」。
- type: lexical
  segment: dhp5:4
  source_span: dhammo
  candidates:
  - 法
  - 法則／常理
  preferred: 法
  confidence: 0.7
  reason: 此處 dhammo 指普遍原則／法則，而非個別心理現象（dhp1:1）或教法（dhp20:2）；譯「法」保留一詞多義與後續討論空間。
- type: grammatical
  segment: dhp6:2
  source_span: yamāmase
  candidates:
  - 我們終將滅盡（走向死亡）
  - 我們當自制／克己
  preferred: 我們終將滅盡（走向死亡）
  confidence: 0.6
  reason: yamāmase 可解為「走向滅盡／死去」（《法句經譬喻》注釋：māraṇa，與上句「不自覺」及下句「息滅爭鬥」最為呼應），亦可作為 yamati（自制）第一人稱複數為他／命令式「當克己」。
- type: variant
  segment: dhp19:1
  source_span: saṁhita
  candidates:
  - 集錄之言／聖典（saṁhita）
  - 合義之語／有益之語（sahitaṁ）
  preferred: 集錄之言／聖典（saṁhita）
  confidence: 0.55
  reason: 底本作 saṁhita（集錄、經典匯編），bj、sya-all、km、pts1ed、pts2ed 均作 sahitaṁ（有益／合義之語，注釋亦訓為三藏佛語）。支謙譯作「巧言」近於文辭義，義理差異顯著，需裁決。
- type: lexical
  segment: dhp19:4
  source_span: sāmaññassa
  candidates:
  - 沙門性
  - 沙門果（四沙門果）
  - 沙門之分
  preferred: 沙門性
  confidence: 0.7
  reason: sāmañña 字面為抽象名詞「沙門性／沙門身分」，注釋（Dhp-a）則解為四種沙門果；Layer B 不混入注釋義，故譯「沙門性」。
- type: lexical
  segment: dhp20:5
  source_span: idha vā huraṁ vā
  candidates:
  - 此世或彼世
  - 於內（自身）或於外（他物）
  preferred: 此世或彼世
  confidence: 0.75
  reason: 字面通常指「此世或他世（彼岸／來世）」；注釋亦解為「內處或外處」。字面譯「此世或彼世」較忠於語詞原義。
new_terms:
- lemma: dhamma
  provisional_rendering: 法／諸法
  segment: dhp1:1
  reason: lexicon 僅收 samudayadhamma、dhammacakka 等複合詞，未收單詞 dhamma；且在本篇兼具心理狀態（1:1）、法則（5:4）、教法（20:2）等義。
- lemma: mano
  provisional_rendering: 意
  segment: dhp1:1
  reason: lexicon 未收 mano，暫譯「意」以與 dhp13-14 之 citta（心）區分。
- lemma: sukha
  provisional_rendering: 樂
  segment: dhp2:5
  reason: lexicon 已收 dukkha（苦），未收對舉之 sukha。
- lemma: vera
  provisional_rendering: 怨恨
  segment: dhp3:4
  reason: lexicon 未收 vera／avera（無怨恨）。
- lemma: subha / asubha
  provisional_rendering: 淨 / 不淨
  segment: dhp7:1
  reason: lexicon 未收禪觀術語「淨／不淨」。
- lemma: indriya
  provisional_rendering: 根／諸根
  segment: dhp7:2
  reason: lexicon 未收感官／根門術語 indriya。
- lemma: vīriya
  provisional_rendering: 精進
  segment: dhp7:4
  reason: lexicon 已收 sammāvāyāma（正精進），未單列 vīriya（出現於 hīnavīriya、āraddhavīriya）。
- lemma: saddha
  provisional_rendering: 具信
  segment: dhp8:4
  reason: lexicon 未收 saddha／saddhā（信）。
- lemma: kāsāva
  provisional_rendering: 袈裟
  segment: dhp9:1
  reason: lexicon 未收出家服色 kāsāva 及雙關詞 anikkasāva／vantakasāva（未離／已吐垢穢）。
- lemma: sīla
  provisional_rendering: 戒行
  segment: dhp10:2
  reason: lexicon 未收 sīla（戒／戒行）。
- lemma: micchāsaṅkappa
  provisional_rendering: 邪思惟
  segment: dhp11:4
  reason: lexicon 僅收 sammāsaṅkappa（正思惟），未收反義 micchāsaṅkappa。
- lemma: citta
  provisional_rendering: 心
  segment: dhp13:3
  reason: lexicon 未收 citta。
- lemma: rāga
  provisional_rendering: 貪
  segment: dhp13:4
  reason: lexicon 僅收 nandirāga 與 virāga，未單列 rāga（及 dhp20:3 之 dosa 瞋、moha 癡）。
- lemma: kamma
  provisional_rendering: 業
  segment: dhp15:4
  reason: lexicon 未單列 kamma（僅見於 sammākammanta 正業）。
- lemma: pāpa / puñña
  provisional_rendering: 惡 / 福
  segment: dhp15:2
  reason: lexicon 未收道德業行基本對舉詞 pāpa 與 puñña。
- lemma: duggati / suggati
  provisional_rendering: 惡趣 / 善趣
  segment: dhp17:4
  reason: lexicon 未收死後去處術語 duggati／suggati。
- lemma: sāmañña
  provisional_rendering: 沙門性
  segment: dhp19:4
  reason: lexicon 已收 samaṇa（沙門），未收其抽象名詞 sāmañña。
- lemma: thera
  provisional_rendering: 長老
  segment: dhp1:0.4
  reason: lexicon 未收稱謂詞 thera（見於經題），亦未收 upāsaka（優婆塞，dhp16:0）。


========== 待修潤的 Layer C（20261128T150648Z_revise_gemini-4-hydrogen-high_x1） ==========

passages:
- segments:
  - dhp1:0.1
  text: 小部
- segments:
  - dhp1:0.2
  text: 法句
- segments:
  - dhp1:0.3
  text: 雙品
- segments:
  - dhp1:0.4
  text: 眼護長老因緣
- segments:
  - dhp1:1
  - dhp1:2
  - dhp1:3
  - dhp1:4
  - dhp1:5
  - dhp1:6
  text: '諸法意為先，

    意勝由意成；

    若以染污意，

    或說或造作，

    由此苦隨彼，

    如輪隨負足。'
- segments:
  - dhp2:0
  text: 摩吒軍荼利因緣
- segments:
  - dhp2:1
  - dhp2:2
  - dhp2:3
  - dhp2:4
  - dhp2:5
  - dhp2:6
  text: '諸法意為先，

    意勝由意成；

    若以澄淨意，

    或說或造作，

    由此樂隨彼，

    如影不相離。'
- segments:
  - dhp3:0
  text: 帝須長老因緣
- segments:
  - dhp3:1
  - dhp3:2
  - dhp3:3
  - dhp3:4
  text: '「彼罵我打我，

    彼勝我奪物。」

    凡結此怨者，

    其怨不息滅。'
- segments:
  - dhp4:1
  - dhp4:2
  - dhp4:3
  - dhp4:4
  text: '「彼罵我打我，

    彼勝我奪物。」

    不結此怨者，

    其怨乃息滅。'
- segments:
  - dhp5:0
  text: 黑夜叉女因緣
- segments:
  - dhp5:1
  - dhp5:2
  - dhp5:3
  - dhp5:4
  text: '諸怨於此世，

    以怨終不息；

    以無怨而息，

    此乃恆久法。'
- segments:
  - dhp6:0
  text: 憍賞彌人因緣
- segments:
  - dhp6:1
  - dhp6:2
  - dhp6:3
  - dhp6:4
  text: '餘人不了知：

    「我等於此滅。」

    於此了知者，

    由此諸爭息。'
- segments:
  - dhp7:0
  text: 大黑長老因緣
- segments:
  - dhp7:1
  - dhp7:2
  - dhp7:3
  - dhp7:4
  - dhp7:5
  - dhp7:6
  text: '隨觀淨而住，

    諸根不防護，

    飲食不知節，

    懈怠精進劣，

    魔實摧伏彼，

    如風摧弱樹。'
- segments:
  - dhp8:1
  - dhp8:2
  - dhp8:3
  - dhp8:4
  - dhp8:5
  - dhp8:6
  text: '隨觀不淨住，

    諸根善防護，

    飲食知節量，

    具信發精進，

    魔不摧伏彼，

    如風不動山。'
- segments:
  - dhp9:0
  text: 提婆達多因緣
- segments:
  - dhp9:1
  - dhp9:2
  - dhp9:3
  - dhp9:4
  text: '若未離垢穢，

    而披袈裟衣，

    無調伏誠諦，

    不堪受袈裟。'
- segments:
  - dhp10:1
  - dhp10:2
  - dhp10:3
  - dhp10:4
  text: '若吐棄垢穢，

    善住於戒行，

    具調伏誠諦，

    實堪受袈裟。'
- segments:
  - dhp11:0
  text: 舍利弗長老因緣
- segments:
  - dhp11:1
  - dhp11:2
  - dhp11:3
  - dhp11:4
  text: '非實作實想，

    於實見非實，

    彼不得真實，

    行於邪思惟。'
- segments:
  - dhp12:1
  - dhp12:2
  - dhp12:3
  - dhp12:4
  text: '真實知為實，

    非實知非實，

    彼證得真實，

    行於正思惟。'
- segments:
  - dhp13:0
  text: 難陀長老因緣
- segments:
  - dhp13:1
  - dhp13:2
  - dhp13:3
  - dhp13:4
  text: '如屋覆疏漏，

    雨水穿透之；

    如是未修心，

    貪欲穿透之。'
- segments:
  - dhp14:1
  - dhp14:2
  - dhp14:3
  - dhp14:4
  text: '如屋覆善密，

    雨水不穿透；

    如是善修心，

    貪欲不穿透。'
- segments:
  - dhp15:0
  text: 屠豬者準陀因緣
- segments:
  - dhp15:1
  - dhp15:2
  - dhp15:3
  - dhp15:4
  text: '此世憂愁逝後憂，

    作惡之人二處憂；

    彼既憂愁復苦惱，

    以見自身染污業。'
- segments:
  - dhp16:0
  text: 達彌迦優婆塞因緣
- segments:
  - dhp16:1
  - dhp16:2
  - dhp16:3
  - dhp16:4
  text: '此世歡喜逝後喜，

    作福之人二處喜；

    彼既歡喜復極喜，

    以見自身清淨業。'
- segments:
  - dhp17:0
  text: 提婆達多因緣
- segments:
  - dhp17:1
  - dhp17:2
  - dhp17:3
  - dhp17:4
  text: '此世熱惱逝後惱，

    作惡之人二處惱；

    自念作惡而熱惱，

    往至惡趣更熱惱。'
- segments:
  - dhp18:0
  text: 須摩那女因緣
- segments:
  - dhp18:1
  - dhp18:2
  - dhp18:3
  - dhp18:4
  text: '此世欣悅逝後悅，

    作福之人二處悅；

    自念作福而欣悅，

    往至善趣更欣悅。'
- segments:
  - dhp19:0
  text: 二友比丘因緣
- segments:
  - dhp19:1
  - dhp19:2
  - dhp19:3
  - dhp19:4
  text: '雖復多說諸經典，

    放逸之人不依行；

    猶如牧者數他牛，

    彼人無有沙門分。'
- segments:
  - dhp20:1
  - dhp20:2
  - dhp20:3
  - dhp20:4
  - dhp20:5
  - dhp20:6
  text: '雖復少說諸經典，

    而隨順法以修行；

    既已斷除貪瞋癡，

    心善解脫且正知，

    此世他世皆不取，

    彼人乃有沙門分。'
- segments:
  - dhp20:7
  text: 雙品第一
notes:
- segments:
  - dhp1:0.4
  note: 品目下各標題原為 vatthu（事／緣起），依漢譯佛典體例譯作「因緣」（以下 dhp2:0 至 dhp19:0 同）。
- segments:
  - dhp1:1
  note: 「諸法」（dhammā）保留原文多義，於「意為先導」之脈絡指心所起之諸現象與行作；「意」（mano）用以別於 dhp13–14 之「心」（citta）。
- segments:
  - dhp1:6
  note: 「負足」（vahato padaṁ）指負重拉車者之足，巴利注釋指挽車之牛。
- segments:
  - dhp9:1
  - dhp9:4
  - dhp10:1
  - dhp10:4
  note: 巴利原文以 anikkasāva（未離垢穢）／vantakasāva（已吐棄垢穢）與 kāsāva（袈裟／染黃衣）構成語音雙關，漢文不強造雙關，依義直譯。
- segments:
  - dhp11:1
  - dhp11:2
  - dhp11:3
  - dhp11:4
  - dhp12:1
  - dhp12:2
  - dhp12:3
  - dhp12:4
  note: 「真實／實」譯巴利 sāra（心髓、實質），「非實」譯 asāra；「行於……」（gocara）指心行所遊履之行境。
- segments:
  - dhp13:4
  - dhp14:4
  note: 「貪欲」譯 rāga（貪、愛染），依五言句長作雙音節，與 dhp20:3 之「貪」同源。
- segments:
  - dhp17:1
  - dhp17:2
  - dhp17:3
  - dhp17:4
  note: 「熱惱」譯 tappati，兼具「受灼燒煎熬」與「懊悔」之意象；第二、四句首字韻律節縮為「惱」，實指同義。
- segments:
  - dhp19:1
  - dhp20:1
  note: 「諸經典」依底本 saṁhita（集錄聖典）；多數版本作 sahitaṁ（有益／合義之語）。
- segments:
  - dhp19:4
  - dhp20:6
  note: 「沙門分」（sāmañña）指沙門之身分與實質，不混入注釋所解之「四沙門果」。
deviations:
- segments:
  - dhp2:6
  change: 「如影不相離」承前句省略動詞「隨」，未重複寫出。
  reason: 巴利原文第二句亦共享前句動詞 anveti，漢語承前省略（R8）後命題與譬喻關係完全不變。
- segments:
  - dhp7:5
  - dhp8:5
  - dhp8:6
  change: dhp8:5 省略語氣詞 ve（「實」）；dhp8:6「如風不動山」將 selaṁ pabbataṁ（石山）簡作「山」，並補出否定動詞「不動」。
  reason: 依 R15 省略不帶命題的語氣詞 ve；為兼顧五言句長、顯式喻詞「如」與完整否定動詞「不動」，將「石山」壓縮為「山」，山嶽堅固之喻意不失。
- segments:
  - dhp9:4
  - dhp10:4
  change: 省略句首代詞「彼」（so / sa）。
  reason: 主語承前句「若……」（yo）而來（R8），省略後主體指涉明確且合五言節奏。
- segments:
  - dhp19:2
  change: 「放逸之人不依行」承前句省略受詞「彼」（依彼經典）。
  reason: 依 R8 承前省略已明確的受詞，命題不變。
review_responses:
- finding: dhp1:6「如輪負者足」承前省動詞致句意晦澀
  action: fixed
  detail: 改為「如輪隨負足」，補出動詞「隨」以明譬喻關係，同時保留「負（負載者）」與「足」，不混入注釋「牛」字，並更新 notes 與 deviations。
- finding: dhp3:3–4、dhp4:3–4 省去關係代名詞 ye 致「彼」指涉混淆，且「對此」偏白話
  action: fixed
  detail: 改為「凡結此怨者，其怨不息滅」／「不結此怨者，其怨乃息滅」，保留主體「者」與領屬「其怨」以避免與「彼罵我」之「彼」混淆，並刪去「對此」。
- finding: dhp6:1、dhp6:3「知覺」「他人」語意失準生硬，且「於彼」指涉不明
  action: fixed
  detail: 改為「餘人不了知：『我等於此滅。』於此了知者，由此諸爭息」，以「餘人」「了知」替代「他人」「知覺」，並以「於此了知者」明示主體與語境指涉。
- finding: dhp7:3「飲食不知量」易誤讀且與 dhp8:3 不呼應
  action: fixed
  detail: 改為「飲食不知節」，與 dhp8:3「飲食知節量」明確呼應。
- finding: dhp8:6「如風於石山」省去否定動詞顯得殘缺生硬
  action: fixed
  detail: 依建議改為「如風不動山」，補出否定動詞「不動」使譬喻完整，並於 deviations 記明五言下將「石山」簡作「山」之取捨。
- finding: dhp9:1、dhp9:3 隔句重用「離」字而方向相反，且「諦實」略生硬
  action: fixed
  detail: 將 dhp9:3 改為「無調伏誠諦」，並將對應之 dhp10:3 一併改為「具調伏誠諦」，避免「離」字衝突並使兩偈詞彙對稱。
- finding: dhp11:4、dhp12:4「邪／正思惟為境」過於壓縮孤懸
  action: fixed
  detail: 改為「行於邪思惟」／「行於正思惟」，直接以動詞「行於」表達 gocara（行境）之義，不依賴注釋即可明白。
- finding: dhp15:3–4、dhp16:3–4 第三句三四頓挫違七言常規，「既見……」置末為翻譯腔
  action: fixed
  detail: 改為「彼既憂愁復苦惱，以見自身染污業」／「彼既歡喜復極喜，以見自身清淨業」，將第三句調整為四三節奏，第四句以「以見……」作因果收束，保留原句序並消除翻譯腔。
- finding: dhp17:3、dhp18:3 省去心念動詞致引號直連「而」字語法不通
  action: fixed
  detail: 改為「自念作惡而熱惱」／「自念作福而欣悅」，補出心念動詞「自念」且維持七言四三節拍。
- finding: dhp19:1、dhp20:1「若雖」機械並譯且缺轉折呼應
  action: fixed
  detail: 依 R12 輕連接原則改為「雖復多說諸經典」／「雖復少說諸經典」。
- finding: dhp20:4「正知而心善解脫」三四斷句破義
  action: fixed
  detail: 改為「心善解脫且正知」，調整為四三節拍且不改變修飾關係。
- finding: dhp19:4、dhp20:6「彼於沙門性無／有分」帶現代抽象詞綴且沿襲「於＋受事」語序
  action: fixed
  detail: 改為「彼人無有沙門分」／「彼人乃有沙門分」，去除「-性」字與「於」字格位語序，合乎七言四三節拍，並於 notes 與 new_terms 標明對應 sāmañña。
formula_design: null
uncertainties:
- type: lexical
  segment: dhp1:1
  source_span: dhammā
  candidates:
  - 諸法
  - 諸心法／心理狀態
  - 諸事象
  preferred: 諸法
  confidence: 0.65
  reason: Dhp 1-2 之 dhammā 在巴利注釋指心所／心理狀態（cetasika），亦有指一切事象或善惡諸行之解讀；譯「諸法」能保留原詞多義，不預先縮窄。
- type: variant
  segment: dhp2:6
  source_span: anapāyinī
  candidates:
  - 不相離
  - 緊隨
  preferred: 不相離
  confidence: 0.75
  reason: 緬版等底本作 anapāyinī（不離去），暹羅版與異讀（sya-all, mr）作 anupāyinī（隨行）；兩者意象相近，依底本作「不相離」。
- type: lexical
  segment: dhp5:4
  source_span: dhammo
  candidates:
  - 法
  - 法則／常理
  preferred: 法
  confidence: 0.7
  reason: 此處 dhammo 指普遍原則／法則，而非個別心理現象（dhp1:1）或教法（dhp20:2）；譯「法」保留一詞多義。
- type: grammatical
  segment: dhp6:2
  source_span: yamāmase
  candidates:
  - 滅（終將滅盡）
  - 當自制／克己
  preferred: 滅（終將滅盡）
  confidence: 0.6
  reason: yamāmase 可解為「走向滅盡／死去」（《法句經譬喻》注釋：māraṇa，與上句「不了知」及下句「諸爭息」呼應），亦可作為 yamati（自制）第一人稱複數為他／命令式「當克己」。
- type: variant
  segment: dhp19:1
  source_span: saṁhita
  candidates:
  - 諸經典（saṁhita）
  - 合義／有益之語（sahitaṁ）
  preferred: 諸經典（saṁhita）
  confidence: 0.55
  reason: 底本作 saṁhita（集錄、經典匯編），bj、sya-all、km、pts1ed、pts2ed 均作 sahitaṁ（有益／合義之語）。義理差異顯著，需裁決。
- type: lexical
  segment: dhp19:4
  source_span: sāmaññassa
  candidates:
  - 沙門分／沙門性
  - 沙門果（四沙門果）
  preferred: 沙門分／沙門性
  confidence: 0.7
  reason: sāmañña 字面為抽象名詞「沙門性／沙門身分」，注釋（Dhp-a）則解為四種沙門果；不混入注釋義，Layer C 譯為「沙門分」。
- type: lexical
  segment: dhp20:5
  source_span: idha vā huraṁ vā
  candidates:
  - 此世他世
  - 於內或於外
  preferred: 此世他世
  confidence: 0.75
  reason: 字面通常指「此世或他世（來世）」；注釋亦解為「內處或外處」。依字面譯「此世他世」。
new_terms:
- lemma: dhamma
  provisional_rendering: 法／諸法
  segment: dhp1:1
  reason: lexicon 僅收複合詞，未收單詞 dhamma；本篇兼具心理現象（1:1）、法則（5:4）、教法（20:2）等義。
- lemma: mano
  provisional_rendering: 意
  segment: dhp1:1
  reason: lexicon 未收 mano，暫譯「意」以與 citta（心）區分。
- lemma: sukha
  provisional_rendering: 樂
  segment: dhp2:5
  reason: lexicon 已收 dukkha（苦），未收對舉之 sukha。
- lemma: vera / avera
  provisional_rendering: 怨／怨恨／無怨
  segment: dhp3:4
  reason: lexicon 未收 vera／avera。
- lemma: subha / asubha
  provisional_rendering: 淨 / 不淨
  segment: dhp7:1
  reason: lexicon 未收禪觀術語「淨／不淨」。
- lemma: indriya
  provisional_rendering: 諸根
  segment: dhp7:2
  reason: lexicon 未收感官／根門術語 indriya。
- lemma: vīriya
  provisional_rendering: 精進
  segment: dhp7:4
  reason: lexicon 已收 sammāvāyāma（正精進），未單列 vīriya。
- lemma: saddha
  provisional_rendering: 具信
  segment: dhp8:4
  reason: lexicon 未收 saddha／saddhā（信）。
- lemma: kāsāva
  provisional_rendering: 袈裟
  segment: dhp9:1
  reason: lexicon 未收出家服色 kāsāva 及雙關詞 anikkasāva／vantakasāva。
- lemma: sīla
  provisional_rendering: 戒行
  segment: dhp10:2
  reason: lexicon 未收 sīla（戒／戒行）。
- lemma: micchāsaṅkappa
  provisional_rendering: 邪思惟
  segment: dhp11:4
  reason: lexicon 僅收 sammāsaṅkappa（正思惟），未收反義 micchāsaṅkappa。
- lemma: sāra / asāra
  provisional_rendering: 真實（實） / 非實
  segment: dhp11:1
  reason: lexicon 未收對舉術語 sāra／asāra；Layer C 依偈頌節奏作「真實／實」與「非實」。
- lemma: citta
  provisional_rendering: 心
  segment: dhp13:3
  reason: lexicon 未收 citta。
- lemma: rāga
  provisional_rendering: 貪欲 / 貪
  segment: dhp13:4
  reason: lexicon 僅收 nandirāga 與 virāga，未單列 rāga（及 dhp20:3 之 dosa 瞋、moha 癡）。
- lemma: kamma
  provisional_rendering: 業
  segment: dhp15:4
  reason: lexicon 未單列 kamma。
- lemma: pāpa / puñña
  provisional_rendering: 惡 / 福
  segment: dhp15:2
  reason: lexicon 未收業行基本對舉詞 pāpa 與 puñña。
- lemma: duggati / suggati
  provisional_rendering: 惡趣 / 善趣
  segment: dhp17:4
  reason: lexicon 未收死後去處術語 duggati／suggati。
- lemma: sāmañña
  provisional_rendering: 沙門分（Layer B 暫譯「沙門性」）
  segment: dhp19:4
  reason: lexicon 已收 samaṇa（沙門），未收抽象名詞 sāmañña；Layer C 依七言自然漢語作「沙門分」。
- lemma: thera / upāsaka
  provisional_rendering: 長老 / 優婆塞
  segment: dhp1:0.4
  reason: lexicon 未收稱謂詞 thera（dhp1:0.4）與 upāsaka（dhp16:0）。


========== 審查報告（run 20261128T151228Z_critic_gemini-4-hydrogen-high_x1r2） ==========

findings:
- severity: style
  category: style
  segments:
  - dhp1:6
  quote: 如輪隨負足
  issue: 底本為 cakkaṁva vahato padaṁ（猶如車輪隨負載者之足）。為遷就五言而將 vahato 壓縮為單字「負」，形成「負足」一詞，在漢語中語意晦澀，不看譯注無法理解其指負重拉車者之足，違反 spec §3.3「不得為追求古雅而製造晦澀」。
  suggestion: 避免將「負者／負重者」硬縮為「負」，可改作七言（全偈調為七言，如「猶如車輪隨負者」或「如輪隨逐負者足」），或在五言內另覓可獨立成詞的動詞／名詞搭配（如「如輪隨挽足」雖略偏「牽挽」，或重新調整整偈句式）。
- severity: style
  category: style
  segments:
  - dhp6:2
  - dhp6:3
  - dhp6:4
  quote: 「我等於此滅。」／於此了知者，／由此諸爭息。
  issue: 三句內連用「於此」「於此」「由此」，違反 rules R13「於」「此」不堆疊原則；且底本 dhp6:2 為 ettha（此處／於此），dhp6:3 為 tattha（彼處／於彼事），兩處同譯「於此」，使「於此了知者」容易誤讀為「在這個地方了知的人」，指涉不如前清朗。
  suggestion: 區分 ettha 與 tattha 的指涉並減少「於此」重出，例如將 dhp6:3 改為「於彼了知者」或「彼中了知者」。
- severity: style
  category: style
  segments:
  - dhp7:1
  - dhp8:1
  quote: 隨觀淨而住 / 隨觀不淨住
  issue: 「隨觀」是貼近巴利詞素 anupassin 的現代直譯腔（spec §0.1）；且 dhp8:1「隨觀不淨住」為二二一節奏，句末孤懸單字「住」，讀來生硬，不如傳統「觀……不淨」自然。
  suggestion: 捨去逐詞對應 anupassin + viharantaṁ 的結構，以自然漢語表達「常觀淨／不淨而安住」之意，例如「常觀淨而住／常觀不淨者」或「心常觀於淨／心常觀不淨」（注意需配合 dhp7–8 整段主語與節奏調整）。
- severity: style
  category: style
  segments:
  - dhp8:6
  quote: 如風不動山
  issue: 對應底本 Vāto selaṁva pabbataṁ（如風不摧伏石山）。「不動山」在漢傳佛典中慣作名詞詞組（「不動之山」），置於「如風」之後極易斷讀為「如風［與］不動山」而缺動詞；以「不動」作及物動詞支配「山」亦較生硬。此外，為保「如」字而刪去 selaṁ（石），也略微削弱了與 dhp7:6「弱樹」的堅脆對比。
  suggestion: 若維持五言，宜改用明確的及物否定動詞避免誤讀，如「如風不搖山」或「如風不傾山」；若欲保留「石山」意象，則可改採「風不摧石山」（或評估整偈改作七言）。
- severity: style
  category: style
  segments:
  - dhp9:3
  - dhp10:3
  quote: 無調伏誠諦 / 具調伏誠諦
  issue: 對應 Apeto / Upeto damasaccena。五言內「無／調伏／誠諦」與「具／調伏／誠諦」呈一二二結構，朗讀時易斷成「無調伏／誠諦」（彷彿沒有調伏卻誠諦），破壞「調伏」與「諦實」的並列關係，不符合 R15「句內二三或二一二停頓自然」的要求；「誠諦」亦略顯生硬。
  suggestion: 調整停頓使「調伏」與「諦實／實語」並列清楚，例如改為「既無調伏實」（仍偏緊）或將整句調為自然二三頓挫，如「不具調與實／具足調與實」或重組詞序。
- severity: minor
  category: drift
  segments:
  - dhp11:1
  - dhp11:3
  - dhp12:1
  - dhp12:3
  quote: 非實作實想……彼不得真實 / 真實知為實……彼證得真實
  issue: 巴利 sāra 指「心髓、實質、精要」，與「非實（asāra）」對舉，並非指知識論或形上學意義的「真理／真實（sacca）」。待審譯文將 sāra 兼譯為「實」與「真實」，在 dhp11:3、12:3「不得真實／證得真實」容易帶出「證得宇宙真理／實相」的玄學聯想（spec §3.4），且 dhp12:1「真實知為實」將同一詞 sāra 拆成二詞，破壞與 dhp12:2「非實知非實」的工整對稱。
  suggestion: 避免使用「真實」，改用貼近 sāra「實質／真要」義的詞彙（如「實要」「實義」「真精」），或調整句式使 dhp12:1–2 保持嚴格對仗（如「是實知為實，非實知非實」或「真要知為要」）。
- severity: style
  category: style
  segments:
  - dhp13:2
  - dhp13:4
  quote: 雨水穿透之 / 貪欲穿透之
  issue: 兩句皆在句末加「之」以湊足五言，違反 rules R15「句末避免虛字」；與 dhp14「雨水不穿透／貪欲不穿透」並列時，更顯出「之」字純為補字數的痕跡。此外，「穿透」語氣偏現代書面語，欠缺古典漢語的簡練質感。
  suggestion: 換用三字動詞短語或自然古典動詞以取代「穿透之」，例如「雨水穿而入／貪欲穿而入」（對應 dhp14「雨水不穿入／貪欲不穿入」），或「雨水皆滲入／貪欲皆滲入」。
- severity: minor
  category: drift
  segments:
  - dhp17:3
  - dhp18:3
  quote: 自念作惡而熱惱 / 自念作福而欣悅
  issue: 底本為 “Pāpaṁ me katan”ti tappati / “Puññaṁ me katan”ti nandati（「惡為我所作／福為我所作」），kataṁ 為過去被動分詞，強調對「已作之業」的追悔或欣喜。譯作「自念作惡／自念作福」省去已完成與施事者標記，在漢語中易讀成「自己想著要作惡／行善」，時體與語氣不如底本明確。
  suggestion: 補出已然或己身所作的標記，在維持七言四三節拍下改為「念己作惡而熱惱／念己作福而欣悅」或「念曾作惡而熱惱／念曾作福而欣悅」。
- severity: style
  category: style
  segments:
  - dhp20:4
  quote: 心善解脫且正知
  issue: 底本為 Sammappajāno suvimuttacitto（正了知而心善解脫者）。譯文為遷就七言四三頓挫而倒置兩詞次序並以「且」連接，一則「且正知」在古典偈頌中顯得生硬湊數，二則把「正了知」置於終極成就「心善解脫」之後，令全句收束失去氣勢，也模糊了認知清明與心解脫之間的先後／伴隨層次。
  suggestion: 恢復巴利「先正知、後解脫」的語序與氣勢，例如「正了知已心解脫」或「既正了知心解脫」（若需完整保留 su-「善」字義，可重新調配 dhp20:3–4 的字數分配）。
scores:
  fidelity: 4
  doctrine: 5
  terminology: 4
  style: 3
verdict: revise
summary: 全篇覆蓋完整、義理純淨，多處對仗與七言偈（如 dhp3–5、15–16）流暢可誦；但部分五言偈為湊字數出現晦澀壓縮（「負足」）、語法歧義（「不動山」）、句末虛字（「穿透之」）、詞彙重疊（「於此……於此……由此」）及詞序反轉（「心善解脫且正知」），建議修訂文字品質與少數時體／詞義偏差後再行審定。


========== 人類審閱與 coordinator 裁定（decisions.yaml） ==========

# dhp1-20 決策紀錄（spec §10、§13）
# by: coordinator（Claude Opus 5.5）| human（Honk）

- date: 2026-11-28
  by: coordinator
  stage: adjudication of critic x1r2
  refs: [20261128T150648Z_revise_gemini-4-hydrogen-high_x1, 20261128T151228Z_critic_gemini-4-hydrogen-high_x1r2]
  decision: critic 所列全數成立，交第二輪修潤。共同原因是為湊五言而過度壓縮。
  notes:
    - "原則：清楚優先於字數。五言放不下時，整偈改用七言（rules R15 允許，同偈句長一致）；不可為湊字數造出「負足」「穿透之」這類只看正文讀不懂的詞。"
    - "1:6「如輪隨負足」：要讓讀者看得出是「車輪隨著拉車者（牛）的腳」。支謙譯作「車轢于轍」（T04n0210，雙要品），可參考其意象的清楚程度，但不可抄句。"
    - "6:2–6:3：「於此……於此……由此」堆疊（R13）；ettha 與 tattha 指涉不同。"
    - "7:1、8:1「隨觀」直譯腔；8:6「如風不動山」缺動詞且易斷讀，並恢復 selaṁ（石山）與 7:6「弱樹」的對比。"
    - "9:3、10:3「無／具調伏誠諦」斷讀歧義。"
    - "11–12：sāra 是「心髓、實質」，不是形上學的「真實」；避免「證得真實」的玄學聯想（spec §3.4）。"
    - "13:2、13:4「穿透之」句末虛字（R15）；17:3、18:3 須保留「已作」的時體（kataṁ）；20:4 不要為七言倒置「正知」與「心善解脫」。"

- date: 2026-11-28
  by: coordinator
  stage: adjudication of revise x2 / critic x2r
  decision: 不採用 x2；以 x1（五言／七言依格律）為底，處理 critic x1r2 的具體問題，跑第三輪修潤。
  notes:
    - "格律分析：Dhp 1–14 為 śloka（8 音節）→ 五言；Dhp 15–20 為 triṣṭubh（11 音節）→ 七言。x1 本已符合，x2 把 1–2、7–12 撐成七言，造成大量湊字（critic x2r 所列「而將」「亦復」「彼實」「彼等」）。rules R15 已據此修訂。"
    - "第三輪：Dhp 1–14 維持五言、Dhp 15–20 維持七言；逐條處理 critic x1r2 的問題（見前一則裁定），可參考 critic x2r 對 15–20 的意見（「而」字造成二一四斷拍、20:4–20:5 語序）。"
    - "五言放不下時，先刪語氣詞與可承前省略的成分，不得造出只看正文讀不懂的詞。"


請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具，不要讀寫檔案。
