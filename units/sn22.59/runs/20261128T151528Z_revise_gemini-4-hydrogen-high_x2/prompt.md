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
- 巴利 śloka 的每個 pāda 對應一句，一偈通常四句；內容放不進五言時可用七言，但同一偈內句長一致。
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
    status: contested
    pending_honk: true
  - lemma: Sahampati
    canonical: 娑婆世界主梵天
    variants: [梵天]
    forbidden: [娑漢波提]
    historical_notes: "羅什作「娑婆世界主梵天王」（T09n0262_p0002a18）。worker 自造「娑漢波提」不見於任何語料。首次出現用全稱，其後可簡稱「梵天」。"
    status: contested
    pending_honk: true
  - lemma: bhante（稱呼佛陀）
    canonical: 世尊
    variants: []
    forbidden: [大德]
    semantic_notes: "比丘、天人直接稱呼佛陀時作「世尊」；「大德」在羅什譯典中用於稱呼比丘（如「大德須菩提」），不用於佛陀。比丘之間的 bhante／āvuso 另議。"
    status: contested
    pending_honk: true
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


========== 底本 sn22.59（巴利，segment id<TAB>原文） ==========

sn22.59:0.1	Saṁyutta Nikāya 22.59
sn22.59:0.2	6. Upayavagga
    [異讀] Upayavagga → pañcavaggiyasuttaṁ (bj); pañca (pts1ed)
sn22.59:0.3	Anattalakkhaṇasutta
sn22.59:1.1	Ekaṁ samayaṁ bhagavā bārāṇasiyaṁ viharati isipatane migadāye.
sn22.59:1.2	Tatra kho bhagavā pañcavaggiye bhikkhū āmantesi:
sn22.59:1.3	“bhikkhavo”ti.
sn22.59:1.4	“Bhadante”ti te bhikkhū bhagavato paccassosuṁ.
sn22.59:1.5	Bhagavā etadavoca:
sn22.59:2.1	“Rūpaṁ, bhikkhave, anattā.
sn22.59:2.2	Rūpañca hidaṁ, bhikkhave, attā abhavissa, nayidaṁ rūpaṁ ābādhāya saṁvatteyya, labbhetha ca rūpe:
sn22.59:2.3	‘evaṁ me rūpaṁ hotu, evaṁ me rūpaṁ mā ahosī’ti.
sn22.59:2.4	Yasmā ca kho, bhikkhave, rūpaṁ anattā, tasmā rūpaṁ ābādhāya saṁvattati, na ca labbhati rūpe:
sn22.59:2.5	‘evaṁ me rūpaṁ hotu, evaṁ me rūpaṁ mā ahosī’ti.
sn22.59:3.1	Vedanā anattā.
sn22.59:3.2	Vedanā ca hidaṁ, bhikkhave, attā abhavissa, nayidaṁ vedanā ābādhāya saṁvatteyya, labbhetha ca vedanāya:
sn22.59:3.3	‘evaṁ me vedanā hotu, evaṁ me vedanā mā ahosī’ti.
sn22.59:3.4	Yasmā ca kho, bhikkhave, vedanā anattā, tasmā vedanā ābādhāya saṁvattati, na ca labbhati vedanāya:
sn22.59:3.5	‘evaṁ me vedanā hotu, evaṁ me vedanā mā ahosī’ti.
sn22.59:4.1	Saññā anattā …pe…
sn22.59:4.2	saṅkhārā anattā.
sn22.59:4.3	Saṅkhārā ca hidaṁ, bhikkhave, attā abhavissaṁsu, nayidaṁ saṅkhārā ābādhāya saṁvatteyyuṁ, labbhetha ca saṅkhāresu:
sn22.59:4.4	‘evaṁ me saṅkhārā hontu, evaṁ me saṅkhārā mā ahesun’ti.
sn22.59:4.5	Yasmā ca kho, bhikkhave, saṅkhārā anattā, tasmā saṅkhārā ābādhāya saṁvattanti, na ca labbhati saṅkhāresu:
sn22.59:4.6	‘evaṁ me saṅkhārā hontu, evaṁ me saṅkhārā mā ahesun’ti.
sn22.59:5.1	Viññāṇaṁ anattā.
sn22.59:5.2	Viññāṇañca hidaṁ, bhikkhave, attā abhavissa, nayidaṁ viññāṇaṁ ābādhāya saṁvatteyya, labbhetha ca viññāṇe:
sn22.59:5.3	‘evaṁ me viññāṇaṁ hotu, evaṁ me viññāṇaṁ mā ahosī’ti.
sn22.59:5.4	Yasmā ca kho, bhikkhave, viññāṇaṁ anattā, tasmā viññāṇaṁ ābādhāya saṁvattati, na ca labbhati viññāṇe:
sn22.59:5.5	‘evaṁ me viññāṇaṁ hotu, evaṁ me viññāṇaṁ mā ahosī’ti.
sn22.59:6.1	Taṁ kiṁ maññatha, bhikkhave,
sn22.59:6.2	rūpaṁ niccaṁ vā aniccaṁ vā”ti?
sn22.59:6.3	“Aniccaṁ, bhante”.
sn22.59:6.4	“Yaṁ panāniccaṁ dukkhaṁ vā taṁ sukhaṁ vā”ti?
sn22.59:6.5	“Dukkhaṁ, bhante”.
sn22.59:6.6	“Yaṁ panāniccaṁ dukkhaṁ vipariṇāmadhammaṁ, kallaṁ nu taṁ samanupassituṁ:
sn22.59:6.7	‘etaṁ mama, esohamasmi, eso me attā’”ti?
sn22.59:6.8	“No hetaṁ, bhante”.
sn22.59:6.9	“Vedanā …
sn22.59:6.10	saññā …
sn22.59:6.11	saṅkhārā …
sn22.59:6.12	viññāṇaṁ niccaṁ vā aniccaṁ vā”ti?
sn22.59:6.13	“Aniccaṁ, bhante”.
sn22.59:6.14	“Yaṁ panāniccaṁ dukkhaṁ vā taṁ sukhaṁ vā”ti?
sn22.59:6.15	“Dukkhaṁ, bhante”.
sn22.59:6.16	“Yaṁ panāniccaṁ dukkhaṁ vipariṇāmadhammaṁ, kallaṁ nu taṁ samanupassituṁ:
sn22.59:6.17	‘etaṁ mama, esohamasmi, eso me attā’”ti?
sn22.59:6.18	“No hetaṁ, bhante”.
sn22.59:7.1	“Tasmātiha, bhikkhave, yaṁ kiñci rūpaṁ atītānāgatapaccuppannaṁ ajjhattaṁ vā bahiddhā vā oḷārikaṁ vā sukhumaṁ vā hīnaṁ vā paṇītaṁ vā yaṁ dūre santike vā, sabbaṁ rūpaṁ: ‘netaṁ mama, nesohamasmi, na meso attā’ti evametaṁ yathābhūtaṁ sammappaññāya daṭṭhabbaṁ.
sn22.59:8.1	Yā kāci vedanā atītānāgatapaccuppannā ajjhattā vā bahiddhā vā …pe… yā dūre santike vā, sabbā vedanā: ‘netaṁ mama, nesohamasmi, na meso attā’ti evametaṁ yathābhūtaṁ sammappaññāya daṭṭhabbaṁ.
sn22.59:9.1	Yā kāci saññā …pe…
sn22.59:9.2	ye keci saṅkhārā atītānāgatapaccuppannā ajjhattaṁ vā bahiddhā vā …pe… ye dūre santike vā, sabbe saṅkhārā: ‘netaṁ mama, nesohamasmi, na meso attā’ti evametaṁ yathābhūtaṁ sammappaññāya daṭṭhabbaṁ.
sn22.59:10.1	Yaṁ kiñci viññāṇaṁ atītānāgatapaccuppannaṁ ajjhattaṁ vā bahiddhā vā oḷārikaṁ vā sukhumaṁ vā hīnaṁ vā paṇītaṁ vā yaṁ dūre santike vā, sabbaṁ viññāṇaṁ: ‘netaṁ mama, nesohamasmi, na meso attā’ti evametaṁ yathābhūtaṁ sammappaññāya daṭṭhabbaṁ.
sn22.59:11.1	Evaṁ passaṁ, bhikkhave, sutavā ariyasāvako rūpasmimpi nibbindati, vedanāyapi nibbindati, saññāyapi nibbindati, saṅkhāresupi nibbindati, viññāṇasmimpi nibbindati.
sn22.59:11.2	Nibbindaṁ virajjati; virāgā vimuccati. Vimuttasmiṁ vimuttamiti ñāṇaṁ hoti.
sn22.59:11.3	‘Khīṇā jāti, vusitaṁ brahmacariyaṁ, kataṁ karaṇīyaṁ, nāparaṁ itthattāyā’ti pajānātī”ti.
sn22.59:12.1	Idamavoca bhagavā.
sn22.59:12.2	Attamanā pañcavaggiyā bhikkhū bhagavato bhāsitaṁ abhinanduṁ.
    [異讀] abhinanduṁ → abhinandunti (mr)
sn22.59:12.3	Imasmiñca pana veyyākaraṇasmiṁ bhaññamāne pañcavaggiyānaṁ bhikkhūnaṁ anupādāya āsavehi cittāni vimucciṁsūti.
sn22.59:12.4	Sattamaṁ.


========== Layer B 語義基線（run 20261128T145758Z_literal_gemini-4-hydrogen-high_x1） ==========

segments:
- id: sn22.59:0.1
  text: 相應部 22.59
- id: sn22.59:0.2
  text: 6. 執著品
  notes: 底本有異讀：pañcavaggiyasuttaṁ (bj)；pañca (pts1ed)。Upaya 暫譯為「執著」。
- id: sn22.59:0.3
  text: 無我相經
- id: sn22.59:1.1
  text: 一時，世尊住在波羅奈的仙人住處鹿野苑。
- id: sn22.59:1.2
  text: 那時，世尊在那裡呼喚五比丘：
  notes: tatra 可指空間「在那裡」或時間「那時」，此處譯為「在那裡」並以「那時」承接上下文。
- id: sn22.59:1.3
  text: 「比丘們！」
- id: sn22.59:1.4
  text: 那些比丘向世尊應諾說：「大德！」
  notes: bhadante 暫譯為「大德」，以區別於 bhagavant（世尊）。
- id: sn22.59:1.5
  text: 世尊說了以下的話：
- id: sn22.59:2.1
  text: 「比丘們，色是無我。
  notes: anattā 為陽性單數名詞作表語（非形容詞性所有格複合詞），意為「非我／無我」。
- id: sn22.59:2.2
  text: 比丘們，如果這色是自我，這色就不會導致病惱，而且在色上也能夠獲得：
- id: sn22.59:2.3
  text: 『讓我的色如此，不要讓我的色如此。』
- id: sn22.59:2.4
  text: 然而，比丘們，因為色是無我，所以色導致病惱，而且在色上無法獲得：
- id: sn22.59:2.5
  text: 『讓我的色如此，不要讓我的色如此。』
- id: sn22.59:3.1
  text: 受是無我。
- id: sn22.59:3.2
  text: 比丘們，如果這受是自我，這受就不會導致病惱，而且在受上也能夠獲得：
- id: sn22.59:3.3
  text: 『讓我的受如此，不要讓我的受如此。』
- id: sn22.59:3.4
  text: 然而，比丘們，因為受是無我，所以受導致病惱，而且在受上無法獲得：
- id: sn22.59:3.5
  text: 『讓我的受如此，不要讓我的受如此。』
- id: sn22.59:4.1
  text: 想是無我。〔比丘們，如果這想是自我，這想就不會導致病惱，而且在想上也能夠獲得：『讓我的想如此，不要讓我的想如此。』然而，比丘們，因為想是無我，所以想導致病惱，而且在想上無法獲得：『讓我的想如此，不要讓我的想如此。』〕
  notes: 'peyyala_expanded_from: sn22.59:3.2-3.5'
- id: sn22.59:4.2
  text: 行是無我。
  notes: saṅkhārā 原文為陽性複數，依五蘊術語譯作「行」。
- id: sn22.59:4.3
  text: 比丘們，如果這行是自我，這行就不會導致病惱，而且在行上也能夠獲得：
- id: sn22.59:4.4
  text: 『讓我的行如此，不要讓我的行如此。』
- id: sn22.59:4.5
  text: 然而，比丘們，因為行是無我，所以行導致病惱，而且在行上無法獲得：
- id: sn22.59:4.6
  text: 『讓我的行如此，不要讓我的行如此。』
- id: sn22.59:5.1
  text: 識是無我。
- id: sn22.59:5.2
  text: 比丘們，如果這識是自我，這識就不會導致病惱，而且在識上也能夠獲得：
- id: sn22.59:5.3
  text: 『讓我的識如此，不要讓我的識如此。』
- id: sn22.59:5.4
  text: 然而，比丘們，因為識是無我，所以識導致病惱，而且在識上無法獲得：
- id: sn22.59:5.5
  text: 『讓我的識如此，不要讓我的識如此。』
- id: sn22.59:6.1
  text: 比丘們，你們對此如何認為：
- id: sn22.59:6.2
  text: 色是常，還是無常？」
- id: sn22.59:6.3
  text: 「無常，大德。」
- id: sn22.59:6.4
  text: 「然而，凡是無常的，那是苦，還是樂？」
- id: sn22.59:6.5
  text: 「苦，大德。」
- id: sn22.59:6.6
  text: 「然而，凡是無常、苦、屬於變易法的，適宜這樣看待它：
- id: sn22.59:6.7
  text: 『這是我的，我是這，這是我的自我』嗎？」
- id: sn22.59:6.8
  text: 「並非如此，大德。」
- id: sn22.59:6.9
  text: 「受……
  notes: 底本為省略號「…」（非「…pe…」），省略範圍有歧義（見 uncertainties），依 R1 不自行猜測展開。
- id: sn22.59:6.10
  text: 想……
  notes: 底本為省略號「…」（非「…pe…」），省略範圍有歧義（見 uncertainties），依 R1 不自行猜測展開。
- id: sn22.59:6.11
  text: 行……
  notes: 底本為省略號「…」（非「…pe…」），省略範圍有歧義（見 uncertainties），依 R1 不自行猜測展開。
- id: sn22.59:6.12
  text: 識是常，還是無常？」
- id: sn22.59:6.13
  text: 「無常，大德。」
- id: sn22.59:6.14
  text: 「然而，凡是無常的，那是苦，還是樂？」
- id: sn22.59:6.15
  text: 「苦，大德。」
- id: sn22.59:6.16
  text: 「然而，凡是無常、苦、屬於變易法的，適宜這樣看待它：
- id: sn22.59:6.17
  text: 『這是我的，我是這，這是我的自我』嗎？」
- id: sn22.59:6.18
  text: 「並非如此，大德。」
- id: sn22.59:7.1
  text: 「因此，比丘們，凡是任何色——過去、未來、現在的，或內或外，或粗或細，或劣或勝，凡在遠處或近處的——一切色都應當以正慧如實地這樣觀見：『這不是我的，我不是這，這不是我的自我。』
- id: sn22.59:8.1
  text: 凡是任何受——過去、未來、現在的，或內或外，〔或粗或細，或劣或勝，〕凡在遠處或近處的——一切受都應當以正慧如實地這樣觀見：『這不是我的，我不是這，這不是我的自我。』
  notes: 'peyyala_expanded_from: sn22.59:7.1'
- id: sn22.59:9.1
  text: 凡是任何想〔——過去、未來、現在的，或內或外，或粗或細，或劣或勝，凡在遠處或近處的——一切想都應當以正慧如實地這樣觀見：『這不是我的，我不是這，這不是我的自我。』〕
  notes: 'peyyala_expanded_from: sn22.59:7.1'
- id: sn22.59:9.2
  text: 凡是任何行——過去、未來、現在的，或內或外，〔或粗或細，或劣或勝，〕凡在遠處或近處的——一切行都應當以正慧如實地這樣觀見：『這不是我的，我不是這，這不是我的自我。』
  notes: 'peyyala_expanded_from: sn22.59:7.1'
- id: sn22.59:10.1
  text: 凡是任何識——過去、未來、現在的，或內或外，或粗或細，或劣或勝，凡在遠處或近處的——一切識都應當以正慧如實地這樣觀見：『這不是我的，我不是這，這不是我的自我。』
- id: sn22.59:11.1
  text: 比丘們，這樣觀見的多聞聖弟子，於色亦生起厭離，於受亦生起厭離，於想亦生起厭離，於行亦生起厭離，於識亦生起厭離。
- id: sn22.59:11.2
  text: 厭離而離貪；因離貪而解脫。既已解脫時，便生起『已解脫』的智。
  notes: 離貪依 lexicon 之 virāga（離貪）翻譯 virajjati 與 virāgā。
- id: sn22.59:11.3
  text: 他了知：『生已盡，梵行已修畢，應作已作，更不再有此存在狀態。』」
- id: sn22.59:12.1
  text: 世尊說了這些話。
- id: sn22.59:12.2
  text: 五比丘心懷喜悅，歡喜領受世尊所說的話。
  notes: 底本有異讀：abhinanduṁ → abhinandunti (mr)。
- id: sn22.59:12.3
  text: 而且，當這段解說正在被宣說時，五比丘的心不執取而從諸漏中獲得了解脫。
- id: sn22.59:12.4
  text: 第七。
  notes: 指本品第七經。
uncertainties:
- type: variant
  segment: sn22.59:0.2
  source_span: Upayavagga → pañcavaggiyasuttaṁ (bj); pañca (pts1ed)
  candidates:
  - Upayavagga（執著品）
  - pañcavaggiyasuttaṁ（五比丘經）
  - pañca（五）
  preferred: Upayavagga（執著品）
  confidence: 0.8
  reason: 主底本（Mahāsaṅgīti）作品題 6. Upayavagga，與相應部第22相應分品結構一致；bj 與 pts1ed 則列作經題變異。
- type: term
  segment: sn22.59:0.2
  source_span: Upayavagga
  candidates:
  - 執著品
  - 攀緣品
  - 趨著品
  preferred: 執著品
  confidence: 0.65
  reason: upaya（< upa + i）在蘊相應（如 SN 22.53）指對五蘊的趨向、攀緣或執著，暫無 lexicon 定譯。
- type: term
  segment: sn22.59:1.4
  source_span: Bhadante
  candidates:
  - 大德
  - 世尊
  - 尊者
  preferred: 大德
  confidence: 0.7
  reason: bhadante（bhante）為對佛陀或上座比丘的敬稱；雜阿含 34 平行經作「世尊」，但 lexicon 已將「世尊」定為 bhagavant、「尊者」定為 āyasmant，為保留語彙區分暫譯「大德」。
- type: term
  segment: sn22.59:2.1
  source_span: anattā
  candidates:
  - 無我
  - 非我
  preferred: 無我
  confidence: 0.75
  reason: anattā 在此為陽性單數持業釋（karmadhāraya）表語，字面義為「非我」（並非自我），而非「沒有自我」；但漢語佛教術語通稱「無我」（亦配經題「無我相經」），配合「是無我」可保留表語結構。
- type: lexical
  segment: sn22.59:2.2
  source_span: ābādhāya
  candidates:
  - 病惱
  - 疾患
  - 逼迫
  preferred: 病惱
  confidence: 0.7
  reason: ābādha 指疾病、苦惱、逼迫；雜阿含 34 作「病苦」，但為避免與 dukkha（苦）混同，暫譯「病惱」。
- type: term
  segment: sn22.59:2.2
  source_span: attā
  candidates:
  - 自我
  - 我
  preferred: 自我
  confidence: 0.75
  reason: 此經同時出現第一人稱代詞 ahaṁ（如 6.7 esohamasmi）與哲學名詞 attā（如 2.2 attā、6.7 eso me attā），用「自我」可避免與「我（ahaṁ）」混讀，惟須與 anattā（無我）之用字協調。
- type: grammatical
  segment: sn22.59:6.9
  source_span: “Vedanā … saññā … saṅkhārā … viññāṇaṁ niccaṁ vā aniccaṁ vā”ti?
  candidates:
  - 保留「……」，因省略範圍有歧義
  - 依 6.2–6.8 為受、想、行各別展開完整問答循環
  - 依 6.1–6.8 各別展開（含 Taṁ kiṁ maññatha, bhikkhave,）
  preferred: 保留「……」，因省略範圍有歧義
  confidence: 0.7
  reason: 6.9–6.11 使用「…」而非「…pe…」，且 6.9 開啟上引號「“」至 6.12 才閉合「”ti?」，6.12 亦未重出「Taṁ kiṁ maññatha, bhikkhave,」。無法確定「…」應僅補問句抑或補全 6.1–6.8（或 6.2–6.8）各段對答，依 rules R1 不自行猜測。
- type: lexical
  segment: sn22.59:7.1
  source_span: hīnaṁ vā paṇītaṁ vā
  candidates:
  - 或劣或勝
  - 或卑劣或殊勝
  - 或醜或好
  preferred: 或劣或勝
  confidence: 0.8
  reason: hīna 指低劣、下劣，paṇīta 指殊勝、精妙；雜阿含 34 作「若好、若醜」，依底本直譯為「或劣或勝」。
- type: lexical
  segment: sn22.59:11.1
  source_span: nibbindati
  candidates:
  - 生起厭離
  - 生厭
  - 感到厭倦
  preferred: 生起厭離
  confidence: 0.75
  reason: nibbindati 義為看透之後的厭倦、抽離、不復迷戀，非情緒性的厭惡，傳統譯「厭」或「厭離」。
- type: grammatical
  segment: sn22.59:11.2
  source_span: Vimuttasmiṁ vimuttamiti ñāṇaṁ hoti.
  candidates:
  - 當已解脫時，便生起『已解脫』的智（事件／狀態處格，心已解脫）
  - 在已解脫者心中，生起『已解脫』的智（人稱處格）
  preferred: 當已解脫時，便生起『已解脫』的智（事件／狀態處格，心已解脫）
  confidence: 0.7
  reason: vimuttasmiṁ 可為中性／狀態處格（當解脫發生時）或陽性人稱處格（在已解脫者之中）；vimuttaṁ 為中性單數（可指心 cittaṁ 已解脫或無人稱『已解脫』）。
- type: parallel
  segment: sn22.59:11.3
  source_span: nāparaṁ itthattāyā
  candidates:
  - 更不再有此存在狀態
  - 沒有更進一步需要為此狀態所作的事
  - 不受後有（平行經義）
  preferred: 更不再有此存在狀態
  confidence: 0.65
  reason: itthatta 字面為「如此存在／此有狀態」；註釋書兼採「不再有此存在輪迴」與「無須再修以證此阿羅漢果位」兩解。雜阿含 34 作「不受後有」（對應巴利 punabbhava），為忠於底本不混入平行經用詞。
- type: variant
  segment: sn22.59:12.2
  source_span: abhinanduṁ → abhinandunti (mr)
  candidates:
  - abhinanduṁ（領受）
  - abhinandunti（加引結詞 ti）
  preferred: abhinanduṁ（領受）
  confidence: 0.95
  reason: 僅為句末結語質詞 ti 之有無，不影響語義。
new_terms:
- lemma: upaya
  provisional_rendering: 執著
  segment: sn22.59:0.2
  reason: lexicon 未收；在蘊相應品題 Upayavagga 中指攀緣、執著。
- lemma: lakkhaṇa
  provisional_rendering: 相
  segment: sn22.59:0.3
  reason: lexicon 未收；指特徵、性相。
- lemma: anattā
  provisional_rendering: 無我
  segment: sn22.59:0.3
  reason: lexicon 未收；本經核心術語，兼具「非我（非自我）」與「無我」義。
- lemma: bhadanta / bhante
  provisional_rendering: 大德
  segment: sn22.59:1.4
  reason: lexicon 未收；僅收 bhagavant（世尊）與 āyasmant（尊者）。
- lemma: rūpa
  provisional_rendering: 色
  segment: sn22.59:2.1
  reason: lexicon 雖收「五取蘊」，但未單獨收錄五蘊各自之譯名。
- lemma: attā
  provisional_rendering: 自我
  segment: sn22.59:2.2
  reason: lexicon 未收；需與第一人稱代詞 ahaṁ（我）區分。
- lemma: ābādha
  provisional_rendering: 病惱
  segment: sn22.59:2.2
  reason: lexicon 未收；指病患、苦惱、逼迫。
- lemma: vedanā
  provisional_rendering: 受
  segment: sn22.59:3.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: saññā
  provisional_rendering: 想
  segment: sn22.59:4.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: saṅkhārā
  provisional_rendering: 行
  segment: sn22.59:4.2
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: viññāṇa
  provisional_rendering: 識
  segment: sn22.59:5.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: nicca / anicca
  provisional_rendering: 常 / 無常
  segment: sn22.59:6.2
  reason: lexicon 未收。
- lemma: sukha
  provisional_rendering: 樂
  segment: sn22.59:6.4
  reason: lexicon 僅收 dukkha（苦），未收 sukha。
- lemma: vipariṇāmadhamma
  provisional_rendering: 變易法
  segment: sn22.59:6.6
  reason: lexicon 未收；指具有變化、變壞性質之法。
- lemma: sammappaññā
  provisional_rendering: 正慧
  segment: sn22.59:7.1
  reason: lexicon 僅收 paññā（慧），未收 sammappaññā。
- lemma: sutavā ariyasāvaka
  provisional_rendering: 多聞聖弟子
  segment: sn22.59:11.1
  reason: lexicon 未收。
- lemma: nibbindati
  provisional_rendering: 生起厭離
  segment: sn22.59:11.1
  reason: lexicon 未收。
- lemma: brahmacariya
  provisional_rendering: 梵行
  segment: sn22.59:11.3
  reason: lexicon 未收。
- lemma: itthatta
  provisional_rendering: 此存在狀態
  segment: sn22.59:11.3
  reason: lexicon 僅收 punabbhava（後有），未收 itthatta。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn22.59:12.3
  reason: lexicon 未收。
- lemma: anupādāya
  provisional_rendering: 不執取
  segment: sn22.59:12.3
  reason: lexicon 僅於複合詞 pañcupādānakkhandha（五取蘊）收錄 upādāna（取），未單收 anupādāya。
- lemma: āsava
  provisional_rendering: 漏
  segment: sn22.59:12.3
  reason: lexicon 未收。


========== 待修潤的 Layer C（20261128T150620Z_revise_gemini-4-hydrogen-high_x1） ==========

passages:
- segments:
  - sn22.59:0.1
  text: 相應部 22.59
- segments:
  - sn22.59:0.2
  text: 6. 執著品
- segments:
  - sn22.59:0.3
  text: 無我相經
- segments:
  - sn22.59:1.1
  - sn22.59:1.2
  - sn22.59:1.3
  - sn22.59:1.4
  - sn22.59:1.5
  text: 一時，佛住波羅奈仙人住處鹿野苑。佛告五比丘：
- segments:
  - sn22.59:2.1
  - sn22.59:2.2
  - sn22.59:2.3
  - sn22.59:2.4
  - sn22.59:2.5
  text: 「色無我。若色是我，則不應致病惱，色亦可得如願：『令我色如是，莫令我色如是。』以色無我故，色致病惱，色亦不得如願：『令我色如是，莫令我色如是。』
- segments:
  - sn22.59:3.1
  - sn22.59:3.2
  - sn22.59:3.3
  - sn22.59:3.4
  - sn22.59:3.5
  text: 受無我。若受是我，則不應致病惱，受亦可得如願：『令我受如是，莫令我受如是。』以受無我故，受致病惱，受亦不得如願：『令我受如是，莫令我受如是。』
- segments:
  - sn22.59:4.1
  text: 想無我。〔若想是我，則不應致病惱，想亦可得如願：『令我想如是，莫令我想如是。』以想無我故，想致病惱，想亦不得如願：『令我想如是，莫令我想如是。』〕
- segments:
  - sn22.59:4.2
  - sn22.59:4.3
  - sn22.59:4.4
  - sn22.59:4.5
  - sn22.59:4.6
  text: 行無我。若行是我，則不應致病惱，行亦可得如願：『令我行如是，莫令我行如是。』以行無我故，行致病惱，行亦不得如願：『令我行如是，莫令我行如是。』
- segments:
  - sn22.59:5.1
  - sn22.59:5.2
  - sn22.59:5.3
  - sn22.59:5.4
  - sn22.59:5.5
  text: 識無我。若識是我，則不應致病惱，識亦可得如願：『令我識如是，莫令我識如是。』以識無我故，識致病惱，識亦不得如願：『令我識如是，莫令我識如是。』」
- segments:
  - sn22.59:6.1
  - sn22.59:6.2
  - sn22.59:6.3
  - sn22.59:6.4
  - sn22.59:6.5
  - sn22.59:6.6
  - sn22.59:6.7
  - sn22.59:6.8
  text: '「於意云何？色為常、為無常？」

    「無常，世尊！」

    「若無常，是苦、是樂？」

    「苦，世尊！」

    「若無常、苦，是變易法，寧可作是觀：『此是我所，我即是此，此即是我』不？」

    「不也，世尊！」'
- segments:
  - sn22.59:6.9
  - sn22.59:6.10
  - sn22.59:6.11
  - sn22.59:6.12
  - sn22.59:6.13
  - sn22.59:6.14
  - sn22.59:6.15
  - sn22.59:6.16
  - sn22.59:6.17
  - sn22.59:6.18
  text: '「受……想……行……識為常、為無常？」

    「無常，世尊！」

    「若無常，是苦、是樂？」

    「苦，世尊！」

    「若無常、苦，是變易法，寧可作是觀：『此是我所，我即是此，此即是我』不？」

    「不也，世尊！」'
- segments:
  - sn22.59:7.1
  text: 「是故，諸比丘！凡所有色，若過去、未來、現在，若內、若外，若粗、若細，若劣、若勝，若遠、若近，一切色皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』
- segments:
  - sn22.59:8.1
  text: 凡所有受，若過去、未來、現在，若內、若外，〔若粗、若細，若劣、若勝，〕若遠、若近，一切受皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』
- segments:
  - sn22.59:9.1
  text: 凡所有想，〔若過去、未來、現在，若內、若外，若粗、若細，若劣、若勝，若遠、若近，一切想皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』〕
- segments:
  - sn22.59:9.2
  text: 凡所有行，若過去、未來、現在，若內、若外，〔若粗、若細，若劣、若勝，〕若遠、若近，一切行皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』
- segments:
  - sn22.59:10.1
  text: 凡所有識，若過去、未來、現在，若內、若外，若粗、若細，若劣、若勝，若遠、若近，一切識皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』
- segments:
  - sn22.59:11.1
  - sn22.59:11.2
  - sn22.59:11.3
  text: 諸比丘！多聞聖弟子如是觀時，於色生厭，於受生厭，於想生厭，於行生厭，於識生厭。厭而離貪，離貪故解脫。既解脫已，便生智知『已解脫』，了知：『我生已盡，梵行已立，所作已辦，不受後有。』」
- segments:
  - sn22.59:12.1
  - sn22.59:12.2
  text: 佛說是經已，五比丘聞佛所說，皆大歡喜。
- segments:
  - sn22.59:12.3
  text: 當說此法時，五比丘心不執取，於諸漏得解脫。
- segments:
  - sn22.59:12.4
  text: 第七。
notes:
- segments:
  - sn22.59:1.1
  - sn22.59:1.2
  - sn22.59:12.1
  - sn22.59:12.2
  note: 依羅什句型庫 P01、P02、P05，敘事主語 bhagavant 全經統一作「佛」（lexicon 原定 canonical「世尊」）；對話中比丘稱佛 bhante 則依 P06、P07 作「世尊」。
- segments:
  - sn22.59:2.1
  - sn22.59:2.2
  note: 巴利 anattā 於此作名詞表語，字面義為「非我」，經文亦依「我／無我」之對比推論；為兼顧漢語通稱與經題「無我相經」，譯作「無我」。
- segments:
  - sn22.59:6.1
  - sn22.59:6.2
  - sn22.59:6.3
  - sn22.59:6.4
  - sn22.59:6.5
  - sn22.59:6.6
  - sn22.59:6.7
  - sn22.59:6.8
  note: 無常、苦、無我問答依句型庫 P07 建構（羅什語料未見此段問答之直接例證，由 P06 推得）。「世尊」對應巴利 bhante（Layer B 暫譯「大德」）。
- segments:
  - sn22.59:6.7
  - sn22.59:7.1
  note: 「此是我所，我即是此，此即是我」及否定式「此非我所，我非是此，此亦非我」分別對應巴利 etaṁ mama（所有）、esohamasmi（同一）、eso me attā（我），全篇統一以「我」譯 attā。
- segments:
  - sn22.59:6.9
  - sn22.59:6.10
  - sn22.59:6.11
  note: 底本此處為省略號「…」（非「…pe…」），省略範圍存在歧義，依 R1 沿用 Layer B 保留省略，不自行猜測展開。
- segments:
  - sn22.59:11.1
  note: 「生厭」（nibbindati）指以慧觀照後不再迷戀、抽離而不復執著，非情緒性的厭惡。
- segments:
  - sn22.59:11.3
  note: 依句型庫 P08 證悟宣言預設寫法譯為「我生已盡，梵行已立，所作已辦，不受後有」。末句巴利 nāparaṁ itthattāyā 字面為「更不再有此存在狀態」，義通「不受後有」。
deviations:
- segments:
  - sn22.59:1.1
  - sn22.59:1.2
  - sn22.59:12.1
  - sn22.59:12.2
  change: 依羅什句型庫 P01、P02、P05，將敘事主語 bhagavant 譯為「佛」（偏離 lexicon 之 canonical「世尊」），並將對話敬稱 bhante 依 P06、P07 譯為「世尊」。
  reason: 遵照羅什句型庫既定敘事與對話慣例，維持敘事用「佛」、對話稱「世尊」之漢語節奏與清晰度；命題主體完全一致，並送 coordinator 裁定 lexicon 是否增列變體與詞條。
- segments:
  - sn22.59:1.2
  - sn22.59:1.3
  - sn22.59:1.4
  - sn22.59:1.5
  change: 依 P02 句型庫與 R7，將程序性的呼召應諾（「比丘們！」「大德！」）併入「佛告五比丘：」。
  reason: 巴利 bhikkhavo—bhadante 在此為開講前之程序性呼應，無獨立敘事或教義命題，省略不改變經文主張。
- segments:
  - sn22.59:2.1
  - sn22.59:2.2
  - sn22.59:2.4
  - sn22.59:3.2
  - sn22.59:3.4
  - sn22.59:4.3
  - sn22.59:4.5
  - sn22.59:5.2
  - sn22.59:5.4
  - sn22.59:6.1
  change: 依 R7 省略論證段落內重複出現之聽眾呼格「比丘們」（bhikkhave），僅保留開經「佛告五比丘：」及重要轉折處之「諸比丘！」。
  reason: 段內反覆呼格屬口傳提示，非命題成分，省略不影響任何主張或推理結構。
- segments:
  - sn22.59:6.3
  - sn22.59:6.4
  - sn22.59:6.5
  - sn22.59:6.6
  - sn22.59:6.8
  - sn22.59:6.13
  - sn22.59:6.14
  - sn22.59:6.15
  - sn22.59:6.16
  - sn22.59:6.18
  change: 依 P06 句型庫與 R8，密集問答時省略「佛言」「五比丘言」等說話者標記，直接以引語推進。
  reason: 對話雙方依上下文及答語敬稱「世尊」已明確無誤，省略不影響命題主體。
- segments:
  - sn22.59:11.3
  change: 依 P08 句型庫，將 nāparaṁ itthattāyā 譯為「不受後有」。
  reason: 「不受後有」為羅什證悟公式預設譯法，於阿羅漢究竟解脫脈絡下命題等效於「更不再有此輪迴存在狀態」。
review_responses:
- finding: attā 譯名不一致（「我」與「自我」混用），且「自我」「我是此／我非此」偏現代直譯腔（sn22.59:2.2, 6.7–10.1）
  action: fixed
  detail: 全篇統一以「我」譯 attā，將 6.7/6.17 改為「此是我所，我即是此，此即是我」，將 7.1–10.1 改為「此非我所，我非是此，此亦非我」，並同步更新 notes、uncertainties 與 new_terms。
- finding: bhagavant 依句型庫譯「佛」而 bhante 譯「世尊」，與 lexicon 詞目對調且未列入 deviations（sn22.59:1.1–1.2, 6.3, 12.1–12.2）
  action: fixed
  detail: 維持依 P01–P07 敘事用「佛」、對話稱「世尊」的句型庫寫法，於 deviations 補入偏離 lexicon 之說明，並透過 uncertainties／new_terms 送 coordinator 裁定。
- finding: sn22.59:6.1 前漏上引號「「」，且 5.5 末未收束長引語（sn22.59:5.5, 6.1–6.2）
  action: fixed
  detail: 於 sn22.59:5.5 末尾補下引號「」」收束五蘊無我論證段，並於 sn22.59:6.1「於意云何？」前補上引號「「」，使全篇引號層次對齊。
- finding: 反事實推論欠缺連結與情態（「若色是我，不致病惱」）、保留「於＋受事」格位語序（「於色亦得」），以及「莫令如是」句法殘缺（sn22.59:2.2–5.5）
  action: fixed
  detail: 整段重整 2.1–5.5 公式句型為「X無我。若X是我，則不應致病惱，X亦可得如願：『令我X如是，莫令我X如是。』以X無我故，X致病惱，X亦不得如願：『令我X如是，莫令我X如是。』」，兼顧話題先行、反事實語氣與對稱完整（保留『莫令我X如是』以避免雙重否定『莫不如是』改動原命題極性）。
- finding: 「若無常、苦、變易法」欠判斷動詞，且 6.6–10.1「觀之：『……』」欠謂詞連接帶翻譯腔（sn22.59:6.6, 6.16, 7.1–10.1）
  action: fixed
  detail: 6.6 與 6.16 改為「若無常、苦，是變易法，寧可作是觀：『此是我所，我即是此，此即是我』不？」；7.1–10.1 統一改為「一切X皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』」。
- finding: sn22.59:11.2「便生『已解脫』智」將引語嵌入名詞定語，不易朗讀
  action: fixed
  detail: 改為「便生智知『已解脫』」，並以「了知：『……』」承接後句 pajānāti，保持動詞中心且不重複用「知」。
- finding: sn22.59:12.3「方演此解說時」夾雜現代白話「解說」，且與「佛說是經已」時間關係易生誤讀
  action: fixed
  detail: 改為「當說此法時」，貼合巴利進行分詞 bhaññamāne 並使全經語體統一。
formula_design:
  segments:
  - sn22.59:2.1
  - sn22.59:2.2
  - sn22.59:2.3
  - sn22.59:2.4
  - sn22.59:2.5
  - sn22.59:3.1
  - sn22.59:3.2
  - sn22.59:3.3
  - sn22.59:3.4
  - sn22.59:3.5
  - sn22.59:4.1
  - sn22.59:4.2
  - sn22.59:4.3
  - sn22.59:4.4
  - sn22.59:4.5
  - sn22.59:4.6
  - sn22.59:5.1
  - sn22.59:5.2
  - sn22.59:5.3
  - sn22.59:5.4
  - sn22.59:5.5
  - sn22.59:6.6
  - sn22.59:6.7
  - sn22.59:6.16
  - sn22.59:6.17
  - sn22.59:7.1
  - sn22.59:8.1
  - sn22.59:9.1
  - sn22.59:9.2
  - sn22.59:10.1
  pattern: "1) 五蘊無我推論公式（2.1–5.5）：\n   「X無我。若X是我，則不應致病惱，X亦可得如願：『令我X如是，莫令我X如是。』以X無我故，X致病惱，X亦不得如願：『令我X如是，莫令我X如是。』」\n2) 觀照三句公式（6.6–10.1）：\n   問答作「寧可作是觀：『此是我所，我即是此，此即是我』不？」；\n   正觀作「一切X皆當以正慧如實作是觀：『此非我所，我非是此，此亦非我。』」\n"
  rationale: '1) 2.1–5.5 以「若……則不應……」明確標示反事實假設，與「以……故……」形成整齊正反對比；以「X亦可得／不得如願」落實話題先行（R9），取代巴利格位「於X亦得」；引語「令我X如是，莫令我X如是」補齊賓語「我X」，兼顧四蘊反覆推進的對稱與忠實度。

    2) 6.6–10.1 以羅什習見的「作是觀：『……』」統一承接引語，並以四字三拍「此是我所，我即是此，此即是我／此非我所，我非是此，此亦非我」取代現代直譯腔，符合 R10 與 R13。

    '
uncertainties:
- type: variant
  segment: sn22.59:0.2
  source_span: Upayavagga → pañcavaggiyasuttaṁ (bj); pañca (pts1ed)
  candidates:
  - Upayavagga（執著品）
  - pañcavaggiyasuttaṁ（五比丘經）
  - pañca（五）
  preferred: Upayavagga（執著品）
  confidence: 0.8
  reason: 主底本（Mahāsaṅgīti）作品題 6. Upayavagga，與相應部第22相應分品結構一致；bj 與 pts1ed 則列作經題變異。
- type: term
  segment: sn22.59:0.2
  source_span: Upayavagga
  candidates:
  - 執著品
  - 攀緣品
  - 趨著品
  preferred: 執著品
  confidence: 0.65
  reason: upaya（< upa + i）在蘊相應指對五蘊的趨向、攀緣或執著，暫無 lexicon 定譯。
- type: term
  segment: sn22.59:6.3
  source_span: bhante
  candidates:
  - 世尊
  - 大德
  preferred: 世尊
  confidence: 0.85
  reason: 依句型庫 P06、P07 採「世尊」；惟 lexicon 原將「世尊」定為 bhagavant，兩者之區分或統一須由 coordinator 裁定。
- type: term
  segment: sn22.59:2.1
  source_span: anattā
  candidates:
  - 無我
  - 非我
  preferred: 無我
  confidence: 0.75
  reason: anattā 在此為陽性單數名詞表語，字面義為「非我」（並非自我）；選用漢譯通稱「無我」以配合經題，惟須注意與「沒有自我」區分。
- type: lexical
  segment: sn22.59:2.2
  source_span: ābādhāya
  candidates:
  - 病惱
  - 疾患
  - 逼迫
  preferred: 病惱
  confidence: 0.7
  reason: ābādha 指疾病、苦惱、逼迫；平行經作「病苦」，為避免與 dukkha（苦）混同而暫譯「病惱」。
- type: term
  segment: sn22.59:2.2
  source_span: attā
  candidates:
  - 我
  - 自我
  preferred: 我
  confidence: 0.9
  reason: 本經並見第一人稱代詞 ahaṁ 與名詞 attā；為求全篇術語一致並合於古典漢語語感，統一譯為「我」（並以「此是我所，我即是此，此即是我」區分三種關係）。
- type: grammatical
  segment: sn22.59:6.9
  source_span: “Vedanā … saññā … saṅkhārā … viññāṇaṁ niccaṁ vā aniccaṁ vā”ti?
  candidates:
  - 保留「……」，因省略範圍有歧義
  - 依 6.2–6.8 為受、想、行各別展開完整問答循環
  - 依 6.1–6.8 各別展開（含 Taṁ kiṁ maññatha, bhikkhave,）
  preferred: 保留「……」，因省略範圍有歧義
  confidence: 0.7
  reason: 6.9–6.11 使用「…」而非「…pe…」，且引號自 6.9 開啟至 6.12 始閉合，無法確定應僅補問句抑或補全各段對答，依 R1 不自行猜測。
- type: lexical
  segment: sn22.59:11.1
  source_span: nibbindati
  candidates:
  - 生厭
  - 厭離
  - 生起厭離
  preferred: 生厭
  confidence: 0.75
  reason: nibbindati 義為觀照透徹後之抽離與不復迷戀，非情緒厭惡；Layer C 採古典四字節奏作「於……生厭」。
- type: grammatical
  segment: sn22.59:11.2
  source_span: Vimuttasmiṁ vimuttamiti ñāṇaṁ hoti.
  candidates:
  - 既解脫已，便生智知『已解脫』（狀態處格，心已解脫）
  - 在已解脫者心中，生起『已解脫』的智（人稱處格）
  preferred: 既解脫已，便生智知『已解脫』（狀態處格，心已解脫）
  confidence: 0.75
  reason: vimuttasmiṁ 可為中性／狀態處格或陽性人稱處格；vimuttaṁ 為中性單數（無人稱「已解脫」）。
- type: parallel
  segment: sn22.59:11.3
  source_span: nāparaṁ itthattāyā
  candidates:
  - 不受後有（依 P08 證悟公式）
  - 更不再有此存在狀態（字面義）
  preferred: 不受後有（依 P08 證悟公式）
  confidence: 0.75
  reason: itthatta 字面為「此存在狀態」，平行經多作對應 punabbhava 之「不受後有」；Layer C 依句型庫 P08 採「不受後有」。
new_terms:
- lemma: upaya
  provisional_rendering: 執著
  segment: sn22.59:0.2
  reason: lexicon 未收；在蘊相應品題 Upayavagga 中指攀緣、執著。
- lemma: lakkhaṇa
  provisional_rendering: 相
  segment: sn22.59:0.3
  reason: lexicon 未收；指特徵、性相。
- lemma: anattā
  provisional_rendering: 無我
  segment: sn22.59:0.3
  reason: lexicon 未收；本經核心術語，兼有表語「非我」與通稱「無我」義。
- lemma: bhadanta / bhante
  provisional_rendering: 世尊
  segment: sn22.59:6.3
  reason: lexicon 未收；依句型庫 P06、P07 暫用「世尊」，須與 bhagavant 之譯名協調。
- lemma: rūpa
  provisional_rendering: 色
  segment: sn22.59:2.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: attā
  provisional_rendering: 我
  segment: sn22.59:2.2
  reason: lexicon 未收；全篇統一譯「我」，無須混用現代「自我」。
- lemma: ābādha
  provisional_rendering: 病惱
  segment: sn22.59:2.2
  reason: lexicon 未收；指病患、苦惱、逼迫。
- lemma: vedanā
  provisional_rendering: 受
  segment: sn22.59:3.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: saññā
  provisional_rendering: 想
  segment: sn22.59:4.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: saṅkhārā
  provisional_rendering: 行
  segment: sn22.59:4.2
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: viññāṇa
  provisional_rendering: 識
  segment: sn22.59:5.1
  reason: lexicon 未單獨收錄五蘊各自之譯名。
- lemma: nicca / anicca
  provisional_rendering: 常 / 無常
  segment: sn22.59:6.2
  reason: lexicon 未收。
- lemma: sukha
  provisional_rendering: 樂
  segment: sn22.59:6.4
  reason: lexicon 僅收 dukkha（苦），未收 sukha。
- lemma: vipariṇāmadhamma
  provisional_rendering: 變易法
  segment: sn22.59:6.6
  reason: lexicon 未收；指具有變化、變壞性質之法。
- lemma: sammappaññā
  provisional_rendering: 正慧
  segment: sn22.59:7.1
  reason: lexicon 僅收 paññā（慧），未收 sammappaññā。
- lemma: sutavā ariyasāvaka
  provisional_rendering: 多聞聖弟子
  segment: sn22.59:11.1
  reason: lexicon 未收。
- lemma: nibbindati
  provisional_rendering: 生厭
  segment: sn22.59:11.1
  reason: lexicon 未收。
- lemma: brahmacariya
  provisional_rendering: 梵行
  segment: sn22.59:11.3
  reason: lexicon 未收。
- lemma: itthatta
  provisional_rendering: 後有
  segment: sn22.59:11.3
  reason: lexicon 僅收 punabbhava（後有），未收 itthatta；本譯依 P08 暫從「不受後有」。
- lemma: veyyākaraṇa
  provisional_rendering: 法（此法）
  segment: sn22.59:12.3
  reason: lexicon 未收；Layer B 作「解說」，Layer C 依古典語體改作「當說此法時」。
- lemma: anupādāya
  provisional_rendering: 不執取
  segment: sn22.59:12.3
  reason: lexicon 僅於五取蘊收錄 upādāna（取），未單收 anupādāya。
- lemma: āsava
  provisional_rendering: 漏
  segment: sn22.59:12.3
  reason: lexicon 未收。


========== 審查報告（run 20261128T150819Z_critic_gemini-4-hydrogen-high_x1r） ==========

findings:
- severity: substantive
  category: drift
  segments:
  - sn22.59:2.2
  - sn22.59:2.4
  - sn22.59:3.2
  - sn22.59:3.4
  - sn22.59:4.1
  - sn22.59:4.3
  - sn22.59:4.5
  - sn22.59:5.2
  - sn22.59:5.4
  quote: 色亦可得如願：『令我色如是，莫令我色如是。』以色無我故，色致病惱，色亦不得如願
  issue: 底本為處格 labbhetha ca rūpe / na ca labbhati rūpe（「於色上可得／不得……」），意指「人對色能否隨其所願」。譯文為避開「於＋受事」（R9）而改以「色」置於句首並配「可得如願／不得如願」，但緊接在「色致病惱」（色為主語）之後，「色亦不得如願」在漢語中會讀成「色自己無法遂願」，造成主體／論元錯位；且「可得如願」二詞疊用亦顯生硬。
  suggestion: R9 不必強套於處格受事（參 11.1「於色生厭」已自然用「於」）。可改為「於色亦得隨意：『令我色如是，莫令我色如是。』……於色亦不得隨意」（或「亦得於色如願／不得於色如願」），明確區分處所對象與主體。
- severity: style
  category: style
  segments:
  - sn22.59:6.6
  - sn22.59:6.16
  quote: 若無常、苦，是變易法，寧可作是觀
  issue: 底本 Yaṁ panāniccaṁ dukkhaṁ vipariṇāmadhammaṁ 中，無常、苦、變易法三者為同一條件子句內之並列謂語。譯文僅在第三項前加判斷詞「是」（受雜阿含 34 獨立斷句「若無常、苦，是變易法。」影響），使「是變易法」夾在「若」與「寧可」之間，讀來易誤拆為「若無常、苦，則其為變易法」的推論句，氣脈略斷。
  suggestion: 將三項條件收束於同一框架，如「若無常、苦、變易之法，寧可作是觀……不？」或「若無常、苦，是變易法者，寧可作是觀……不？」。
- severity: style
  category: style
  segments:
  - sn22.59:11.2
  - sn22.59:11.3
  quote: 既解脫已，便生智知『已解脫』，了知：『我生已盡，梵行已立，所作已辦，不受後有。』
  issue: 底本為 Vimuttasmiṁ vimuttamiti ñāṇaṁ hoti. ‘…’ti pajānātī”ti。「便生智知『已解脫』」將「生智」與「知」直接連用，句法黏滯、不宜朗讀；且「知『已解脫』」緊接後句「了知」，非公式性鄰近重複「知」字（違 R11），反而折損節奏。
  suggestion: 改為「既解脫已，便生『已解脫』之智，了知：『我生已盡，梵行已立，所作已辦，不受後有。』」或「既解脫已，便生智言：『已解脫。』復了知：『……』」。
- severity: style
  category: style
  segments:
  - sn22.59:12.3
  quote: 當說此法時，五比丘心不執取，於諸漏得解脫。
  issue: 承前句「佛說是經已，五比丘聞佛所說，皆大歡喜」之後，底本以 Imasmiñca pana veyyākaraṇasmiṁ bhaññamāne（而且當此解說正被宣說時）回敘講說進行中之證果。「當說此法時」省去承轉詞「又／方」與說法主語「佛」，無主語的「當……時」偏現代翻譯語氣；且以「此法」譯 veyyākaraṇa（解說、記說），易與經中 dhamma（法）混同。
  suggestion: 改為「方佛說是經時，五比丘心不執取，於諸漏得解脫。」或「又說是法時，五比丘心無執取，於諸漏得解脫。」（若用「說是經時」亦與前句「佛說是經已」自然呼應）。
scores:
  fidelity: 4
  doctrine: 5
  terminology: 5
  style: 3
verdict: revise
summary: 全經無義理污染，術語一致且與句型庫之偏差皆已妥善記錄，中後段問答與正觀三拍亦清朗可誦；惟前段為避「於色」強改為「色亦可得／不得如願」導致主體讀感錯位與句式生硬，且「便生智知『已解脫』，了知」「是變易法」「當說此法時」三處尚欠自然流暢，建議修訂後再定稿。


========== 人類審閱與 coordinator 裁定（decisions.yaml） ==========

# sn22.59 決策紀錄（spec §10、§13）
# by: coordinator（Claude Opus 5.5）| human（Honk）

- date: 2026-11-28
  by: coordinator
  stage: adjudication of critic x1r
  refs: [20261128T150620Z_revise_gemini-4-hydrogen-high_x1, 20261128T150819Z_critic_gemini-4-hydrogen-high_x1r]
  decision: critic 四項成立，交第二輪修潤。
  notes:
    - "2.2–2.4（substantive）：「色亦可得如願」主體錯位。labbhetha ca rūpe 是「人能否於色隨其所願」。可參照雜阿含 34「不應於色病、苦生，亦不得於色欲令如是、不令如是」的「於色」句式；R9 話題先行在此不適用。"
    - "6.6 等：「若無常、苦，是變易法」斷句易誤讀；三者是同一條件內的並列謂語。"
    - "11.2–11.3：「便生智知『已解脫』，了知」黏滯；可作「解脫已，知已解脫，自知：『我生已盡……』」（句型庫 P08）。"
    - "12.3：「當說此法時」改「說是法時」（lexicon v0.5 veyyākaraṇa；十誦律 T23n1435_p0448c）。"
    - "五蘊逐一完整重複是 Q1（口傳公式壓縮）的典型例子；本輪依 spec §4 照留，不壓縮。"


請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具，不要讀寫檔案。
