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

目前版本：**rules v0.4**（基於 spec v0.2）

## R1 — Peyyāla（底本省略號 `…pe…`）

- `…pe…` 是底本編者對口傳公式的省略，不是原文沒有那些內容。
- **Layer B 與 Canonical Translation**：依同一經內最近的完整句式展開，展開的文字以〔 〕標出，
  並在該段的 `notes` 記下 `peyyala_expanded_from: <完整句式所在的 segment id>`。
- 若展開方式有歧義（例如無法確定省略的範圍），不得自行猜測，改留 structured uncertainty（spec §9）。
- Layer C 沿用 Layer B 的展開範圍，以〔 〕標出；溯源資訊由 Layer B 的 notes 繼承，Layer C 不必重記。
  若 Layer C 的展開範圍與 Layer B 不同，須列入 `deviations`。
- **Reading Edition** 可再壓縮，但須依 spec §4 留 compression metadata。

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
- **R9 話題先行**（K4）：把「於＋受事＋動詞」等貼近巴利格位的語序，改成漢語「先說話題，再說評論」。
- **R10 節奏貼合功能**（K5）：描寫、勸誡、排比收束用四字；說理、敘事長短自由。不追求四字句比例——羅什的四字節拍低於竺法護與長阿含。
- **R11 公式固定，非公式求變**（K6）：反覆出現的公式一字不改；非公式的近義重複換詞，避免同詞連複。
- **R12 輕連接**（K7）：少用「雖……而……」「若……則……」的完整框架，讓步只留「而」，假設可用頂真；問答直接推進，不加過渡語。
- **R13 指示詞與虛詞**（K8、計量）：指示詞優先用「是」（是人、是法、是苦）；「於」「此」不堆疊；不以「之」「也」「矣」作裝飾。
- **R14 不夾注**（K8）：正文不放任何訓釋，譯注一律在 notes（與 R5 一致）。
- **公式性重複的壓縮（Q1）**：尚待 Honk 決定，見 docs/kumarajiva-style-profile.md 末節；決定前維持 spec §4。


========== 術語表 lexicon ==========

# 長安 Central Lexicon（spec §5）
# status: provisional（暫定，試點後檢討）| adopted（coordinator 正式採用）| contested（待裁決）
# worker 不得自行修改本檔；新術語請列入輸出的 new_terms。
# v0.2 起選詞依 rules R5：在義理不變的前提下，以「羅什會怎麼譯」為準，美感優先於字面精確。
version: "0.3"
spec_version: "0.2"
updated: 2026-11-28

defaults:
  source_language: pli
  history:
    - {version: "0.1", date: 2026-11-28, by: coordinator, change: 初版建立}
    - {version: "0.2", date: 2026-11-28, by: coordinator, change: 依 R5 改採羅什式選詞，見 rules/CHANGELOG.md}
    - {version: "0.3", date: 2026-11-28, by: human, change: Honk 審定羅什 corpus 待審清單 L1–L8，見 docs/lexicon-review-queue.md}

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


========== 底本 sn56.11（巴利，segment id<TAB>原文） ==========

sn56.11:0.1	Saṁyutta Nikāya 56.11
sn56.11:0.2	2. Dhammacakkappavattanavagga
sn56.11:0.3	Dhammacakkappavattanasutta
    [異讀] Dhammacakkappavattanasutta → tathāgatena vutta 1 (pts1ed)
sn56.11:1.1	Ekaṁ samayaṁ bhagavā bārāṇasiyaṁ viharati isipatane migadāye.
sn56.11:1.2	Tatra kho bhagavā pañcavaggiye bhikkhū āmantesi:
sn56.11:2.1	“Dveme, bhikkhave, antā pabbajitena na sevitabbā.
sn56.11:2.2	Katame dve?
sn56.11:2.3	Yo cāyaṁ kāmesu kāmasukhallikānuyogo hīno gammo pothujjaniko anariyo anatthasaṁhito, yo cāyaṁ attakilamathānuyogo dukkho anariyo anatthasaṁhito.
sn56.11:2.4	Ete kho, bhikkhave, ubho ante anupagamma majjhimā paṭipadā tathāgatena abhisambuddhā cakkhukaraṇī ñāṇakaraṇī upasamāya abhiññāya sambodhāya nibbānāya saṁvattati.
sn56.11:3.1	Katamā ca sā, bhikkhave, majjhimā paṭipadā tathāgatena abhisambuddhā cakkhukaraṇī ñāṇakaraṇī upasamāya abhiññāya sambodhāya nibbānāya saṁvattati?
sn56.11:3.2	Ayameva ariyo aṭṭhaṅgiko maggo, seyyathidaṁ—
sn56.11:3.3	sammādiṭṭhi sammāsaṅkappo sammāvācā sammākammanto sammāājīvo sammāvāyāmo sammāsati sammāsamādhi.
sn56.11:3.4	Ayaṁ kho sā, bhikkhave, majjhimā paṭipadā tathāgatena abhisambuddhā cakkhukaraṇī ñāṇakaraṇī upasamāya abhiññāya sambodhāya nibbānāya saṁvattati.
sn56.11:4.1	Idaṁ kho pana, bhikkhave, dukkhaṁ ariyasaccaṁ—
sn56.11:4.2	jātipi dukkhā, jarāpi dukkhā, byādhipi dukkho, maraṇampi dukkhaṁ, appiyehi sampayogo dukkho, piyehi vippayogo dukkho, yampicchaṁ na labhati tampi dukkhaṁ—saṅkhittena pañcupādānakkhandhā dukkhā.
    [異讀] pañcupādānakkhandhā → pañcupādānakkhandhāpi (pts1ed, mr)
sn56.11:4.3	Idaṁ kho pana, bhikkhave, dukkhasamudayaṁ ariyasaccaṁ—
sn56.11:4.4	yāyaṁ taṇhā ponobbhavikā nandirāgasahagatā tatratatrābhinandinī, seyyathidaṁ—
    [異讀] ponobbhavikā → ponobhavikā (bj) | seyyathidaṁ → seyyathīdaṁ (bj, sya-all, km, pts1ed)
sn56.11:4.5	kāmataṇhā, bhavataṇhā, vibhavataṇhā.
sn56.11:4.6	Idaṁ kho pana, bhikkhave, dukkhanirodhaṁ ariyasaccaṁ—
sn56.11:4.7	yo tassāyeva taṇhāya asesavirāganirodho cāgo paṭinissaggo mutti anālayo.
sn56.11:4.8	Idaṁ kho pana, bhikkhave, dukkhanirodhagāminī paṭipadā ariyasaccaṁ—
sn56.11:4.9	ayameva ariyo aṭṭhaṅgiko maggo, seyyathidaṁ—
sn56.11:4.10	sammādiṭṭhi …pe… sammāsamādhi.
sn56.11:5.1	‘Idaṁ dukkhaṁ ariyasaccan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:5.2	‘Taṁ kho panidaṁ dukkhaṁ ariyasaccaṁ pariññeyyan’ti me, bhikkhave, pubbe …pe… udapādi.
sn56.11:5.3	‘Taṁ kho panidaṁ dukkhaṁ ariyasaccaṁ pariññātan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:6.1	‘Idaṁ dukkhasamudayaṁ ariyasaccan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:6.2	‘Taṁ kho panidaṁ dukkhasamudayaṁ ariyasaccaṁ pahātabban’ti me, bhikkhave, pubbe …pe… udapādi.
sn56.11:6.3	‘Taṁ kho panidaṁ dukkhasamudayaṁ ariyasaccaṁ pahīnan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:7.1	‘Idaṁ dukkhanirodhaṁ ariyasaccan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:7.2	‘Taṁ kho panidaṁ dukkhanirodhaṁ ariyasaccaṁ sacchikātabban’ti me, bhikkhave, pubbe …pe… udapādi.
sn56.11:7.3	‘Taṁ kho panidaṁ dukkhanirodhaṁ ariyasaccaṁ sacchikatan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:8.1	‘Idaṁ dukkhanirodhagāminī paṭipadā ariyasaccan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:8.2	‘Taṁ kho panidaṁ dukkhanirodhagāminī paṭipadā ariyasaccaṁ bhāvetabban’ti me, bhikkhave, pubbe …pe… udapādi.
sn56.11:8.3	‘Taṁ kho panidaṁ dukkhanirodhagāminī paṭipadā ariyasaccaṁ bhāvitan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā udapādi, vijjā udapādi, āloko udapādi.
sn56.11:9.1	Yāvakīvañca me, bhikkhave, imesu catūsu ariyasaccesu evaṁ tiparivaṭṭaṁ dvādasākāraṁ yathābhūtaṁ ñāṇadassanaṁ na suvisuddhaṁ ahosi, neva tāvāhaṁ, bhikkhave, sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevamanussāya ‘anuttaraṁ sammāsambodhiṁ abhisambuddho’ti paccaññāsiṁ.
    [異讀] abhisambuddho’ti paccaññāsiṁ → abhisambuddho paccaññāsiṁ (bj, sya-all, km)
sn56.11:10.1	Yato ca kho me, bhikkhave, imesu catūsu ariyasaccesu evaṁ tiparivaṭṭaṁ dvādasākāraṁ yathābhūtaṁ ñāṇadassanaṁ suvisuddhaṁ ahosi, athāhaṁ, bhikkhave, sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevamanussāya ‘anuttaraṁ sammāsambodhiṁ abhisambuddho’ti paccaññāsiṁ.
sn56.11:10.2	Ñāṇañca pana me dassanaṁ udapādi:
sn56.11:10.3	‘akuppā me vimutti, ayamantimā jāti, natthi dāni punabbhavo’”ti.
    [異讀] vimutti → cetovimutti (bj, pts1ed)
sn56.11:10.4	Idamavoca bhagavā.
sn56.11:10.5	Attamanā pañcavaggiyā bhikkhū bhagavato bhāsitaṁ abhinandunti.
sn56.11:11.1	Imasmiñca pana veyyākaraṇasmiṁ bhaññamāne āyasmato koṇḍaññassa virajaṁ vītamalaṁ dhammacakkhuṁ udapādi:
sn56.11:11.2	“yaṁ kiñci samudayadhammaṁ sabbaṁ taṁ nirodhadhamman”ti.
sn56.11:12.1	Pavattite ca pana bhagavatā dhammacakke bhummā devā saddamanussāvesuṁ:
sn56.11:12.2	“etaṁ bhagavatā bārāṇasiyaṁ isipatane migadāye anuttaraṁ dhammacakkaṁ pavattitaṁ appaṭivattiyaṁ samaṇena vā brāhmaṇena vā devena vā mārena vā brahmunā vā kenaci vā lokasmin”ti.
sn56.11:12.3	Bhummānaṁ devānaṁ saddaṁ sutvā cātumahārājikā devā saddamanussāvesuṁ:
sn56.11:12.4	“etaṁ bhagavatā bārāṇasiyaṁ isipatane migadāye anuttaraṁ dhammacakkaṁ pavattitaṁ, appaṭivattiyaṁ samaṇena vā brāhmaṇena vā devena vā mārena vā brahmunā vā kenaci vā lokasmin”ti.
sn56.11:12.5	Cātumahārājikānaṁ devānaṁ saddaṁ sutvā tāvatiṁsā devā …pe…
sn56.11:12.6	yāmā devā …pe…
sn56.11:12.7	tusitā devā …pe…
sn56.11:12.8	nimmānaratī devā …pe…
sn56.11:12.9	paranimmitavasavattī devā …pe…
sn56.11:12.10	brahmakāyikā devā saddamanussāvesuṁ:
sn56.11:12.11	“etaṁ bhagavatā bārāṇasiyaṁ isipatane migadāye anuttaraṁ dhammacakkaṁ pavattitaṁ appaṭivattiyaṁ samaṇena vā brāhmaṇena vā devena vā mārena vā brahmunā vā kenaci vā lokasmin”ti.
sn56.11:13.1	Itiha tena khaṇena tena layena tena muhuttena yāva brahmalokā saddo abbhuggacchi.
    [異讀] tena layena → etthantare pāṭho si, sya-all, km potthakesu
sn56.11:13.2	Ayañca dasasahassilokadhātu saṅkampi sampakampi sampavedhi, appamāṇo ca uḷāro obhāso loke pāturahosi atikkamma devānaṁ devānubhāvanti.
sn56.11:14.1	Atha kho bhagavā imaṁ udānaṁ udānesi:
sn56.11:14.2	“aññāsi vata bho, koṇḍañño, aññāsi vata bho, koṇḍañño”ti.
sn56.11:14.3	Iti hidaṁ āyasmato koṇḍaññassa “aññāsikoṇḍañño” tveva nāmaṁ ahosīti.
sn56.11:14.4	Paṭhamaṁ.


========== Layer B 語義基線（run 20261128T135518Z_literal_gemini-4-hydrogen-high_v0.4） ==========

segments:
- id: sn56.11:0.1
  text: 相應部 56.11
- id: sn56.11:0.2
  text: 2. 轉法輪品
- id: sn56.11:0.3
  text: 轉法輪經
  notes: pts1ed 作 tathāgatena vutta 1。
- id: sn56.11:1.1
  text: 一時，世尊住於波羅奈仙人住處的鹿野苑。
- id: sn56.11:1.2
  text: 在那裡，世尊對五比丘說：
- id: sn56.11:2.1
  text: 「比丘們！此二邊是出家者所不應親近奉行的。
- id: sn56.11:2.2
  text: 是哪兩種呢？
- id: sn56.11:2.3
  text: 即此於諸欲中耽著欲樂，它是低劣的、村野的、凡夫的、非聖的、無益的；與此自苦之行，它是苦的、非聖的、無益的。
  notes: 依 lexicon，kāmasukhallikānuyoga 譯「耽著欲樂」，attakilamathānuyoga 譯「自苦之行」，dukkha 作為形容詞亦譯「苦」。
- id: sn56.11:2.4
  text: 比丘們！不趨近此二邊，為如來所覺的中道，能生眼、生智，導向寂靜、通達、正覺、涅槃。
- id: sn56.11:3.1
  text: 比丘們！什麼是那為如來所覺，能生眼、生智，導向寂靜、通達、正覺、涅槃的中道呢？
- id: sn56.11:3.2
  text: 正是這八正道，即是：
- id: sn56.11:3.3
  text: 正見、正思惟、正語、正業、正命、正精進、正念、正定。
- id: sn56.11:3.4
  text: 比丘們！這就是那為如來所覺，能生眼、生智，導向寂靜、通達、正覺、涅槃的中道。
- id: sn56.11:4.1
  text: 比丘們！復次，這是苦聖諦：
- id: sn56.11:4.2
  text: 生也是苦，老也是苦，病也是苦，死也是苦，怨憎會是苦，愛別離是苦，求不得那也是苦——簡言之，五取蘊是苦。
  notes: 依 lexicon 採用 canonical「怨憎會」「愛別離」「求不得」（appiyehi sampayoga 字面為「與不喜愛者會合」）。pts1ed、mr 於 pañcupādānakkhandhā 後另有 -pi（也）。
- id: sn56.11:4.3
  text: 比丘們！復次，這是苦集聖諦：
- id: sn56.11:4.4
  text: 即是此愛，能招後有、與喜貪俱、處處歡喜，即是：
- id: sn56.11:4.5
  text: 欲愛、有愛、無有愛。
- id: sn56.11:4.6
  text: 比丘們！復次，這是苦滅聖諦：
- id: sn56.11:4.7
  text: 即是正是此愛之無餘離貪與滅、捨、捨離、解脫、無著。
- id: sn56.11:4.8
  text: 比丘們！復次，這是苦滅道聖諦：
- id: sn56.11:4.9
  text: 正是這八正道，即是：
- id: sn56.11:4.10
  text: 正見、〔正思惟、正語、正業、正命、正精進、正念、〕正定。
  notes: 'peyyala_expanded_from: sn56.11:3.3'
- id: sn56.11:5.1
  text: 比丘們！『這是苦聖諦』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:5.2
  text: 比丘們！『而此苦聖諦應遍知』，於我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:5.1'
- id: sn56.11:5.3
  text: 比丘們！『而此苦聖諦已遍知』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:6.1
  text: 比丘們！『這是苦集聖諦』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:6.2
  text: 比丘們！『而此苦集聖諦應斷』，於我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:6.1'
- id: sn56.11:6.3
  text: 比丘們！『而此苦集聖諦已斷』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:7.1
  text: 比丘們！『這是苦滅聖諦』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:7.2
  text: 比丘們！『而此苦滅聖諦應作證』，於我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:7.1'
- id: sn56.11:7.3
  text: 比丘們！『而此苦滅聖諦已作證』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:8.1
  text: 比丘們！『這是苦滅道聖諦』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:8.2
  text: 比丘們！『而此苦滅道聖諦應修』，於我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:8.1'
- id: sn56.11:8.3
  text: 比丘們！『而此苦滅道聖諦已修』，於我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:9.1
  text: 比丘們！只要我對此四聖諦如此三轉十二行相的如實知見尚未充分清淨，比丘們！我在此期間絕不於有天、有魔、有梵天的世間，於有沙門與婆羅門、有天與人的眾生中，宣稱：『我已覺阿耨多羅三藐三菩提』。
- id: sn56.11:10.1
  text: 比丘們！然而當我對此四聖諦如此三轉十二行相的如實知見已充分清淨時，比丘們！那時我才於有天、有魔、有梵天的世間，於有沙門與婆羅門、有天與人的眾生中，宣稱：『我已覺阿耨多羅三藐三菩提』。
- id: sn56.11:10.2
  text: 復次，於我，智與見生起：
- id: sn56.11:10.3
  text: 『我有不壞解脫，這是最後生，如今不再有後有。』」
  notes: bj、pts1ed 作 cetovimutti（心解脫）。
- id: sn56.11:10.4
  text: 世尊說了這些。
- id: sn56.11:10.5
  text: 心意歡喜的五比丘隨喜了世尊所說。
- id: sn56.11:11.1
  text: 而當此解說正被宣說時，尊者憍陳如遠塵離垢，得法眼淨：
  notes: 依 lexicon 採用 canonical「遠塵離垢，得法眼淨」，已含 udapādi（生起）之義。
- id: sn56.11:11.2
  text: 「凡任何是集法者，這一切皆是滅法。」
- id: sn56.11:12.1
  text: 而當法輪被世尊轉動時，地神揚聲宣告：
- id: sn56.11:12.2
  text: 「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」
- id: sn56.11:12.3
  text: 聽聞了地神的聲音後，四天王揚聲宣告：
- id: sn56.11:12.4
  text: 「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」
- id: sn56.11:12.5
  text: 聽聞了四天王的聲音後，三十三天〔揚聲宣告：「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」聽聞了三十三天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4；因 sn56.11:12.6 及 sn56.11:12.10 段首未出「聽聞了……的聲音後」，此處暫將該承接句併入展開範圍，並另列 uncertainty。'
- id: sn56.11:12.6
  text: 夜摩天〔揚聲宣告：「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」聽聞了夜摩天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.7
  text: 兜率天〔揚聲宣告：「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」聽聞了兜率天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.8
  text: 化樂天〔揚聲宣告：「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」聽聞了化樂天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.9
  text: 他化自在天〔揚聲宣告：「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」聽聞了他化自在天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.10
  text: 梵眾天揚聲宣告：
- id: sn56.11:12.11
  text: 「此無上法輪，已被世尊於波羅奈仙人住處鹿野苑轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間任何者所不可逆轉的。」
- id: sn56.11:13.1
  text: 於是，於那一剎那、那一瞬息、那一須臾，聲音上升直達梵天世界。
  notes: 異讀記 tena layena 僅見於 si、sya-all、km 寫本。
- id: sn56.11:13.2
  text: 並且這十千世界震動、極震動、劇烈搖動，且無量、廣大的光明於世間顯現，超越了諸天的天威。
- id: sn56.11:14.1
  text: 那時，世尊發出了此感興語：
- id: sn56.11:14.2
  text: 「啊，憍陳如確實已知！啊，憍陳如確實已知！」
- id: sn56.11:14.3
  text: 於是，尊者憍陳如便有了「阿若憍陳如」這個名字。
  notes: 「阿若憍陳如」為 lexicon canonical，由 aññāsi（已知）與 Koṇḍañña 合成，承接 14.2 解釋名號由來。
- id: sn56.11:14.4
  text: 第一。
  notes: 品中第一經之結尾標記。
uncertainties:
- type: variant
  segment: sn56.11:0.3
  source_span: Dhammacakkappavattanasutta
  candidates:
  - 轉法輪經（Dhammacakkappavattanasutta）
  - 如來所說第一經（tathāgatena vutta 1）
  preferred: 轉法輪經（Dhammacakkappavattanasutta）
  confidence: 0.9
  reason: pts1ed 作 tathāgatena vutta 1；多數版本作 Dhammacakkappavattanasutta，且與 12.1–12.11 核心內容一致。
- type: variant
  segment: sn56.11:4.2
  source_span: pañcupādānakkhandhā dukkhā
  candidates:
  - 五取蘊是苦（無 -pi）
  - 五取蘊也是苦（pañcupādānakkhandhāpi）
  preferred: 五取蘊是苦（無 -pi）
  confidence: 0.75
  reason: pts1ed 與 mr 作 pañcupādānakkhandhāpi；主底本無 -pi，與總結句（saṅkhittena）之結構相符。
- type: grammatical
  segment: sn56.11:4.7
  source_span: asesavirāganirodho
  candidates:
  - 無餘離貪與滅（asesa 修飾 virāga-nirodha 並列複合詞）
  - 由無餘離貪而滅（tatpuruṣa，依離貪而滅）
  - 「無餘」同時修飾後列諸詞（捨、捨離、解脫、無著）
  preferred: 無餘離貪與滅（asesa 修飾 virāga-nirodha 並列複合詞）
  confidence: 0.7
  reason: 巴利複合詞 asesavirāganirodho 可解為無餘的離貪及滅，或由無餘離貪而致的滅；語義接近但句法切分有別。
- type: lexical
  segment: sn56.11:9.1
  source_span: pajāya
  candidates:
  - 眾生
  - 世代／群生
  preferred: 眾生
  confidence: 0.7
  reason: pajā 兼有後代、世代、群生、眾生之義，此處與 sadevamanussāya 連用，漢譯多以「眾生」統攝。
- type: variant
  segment: sn56.11:9.1
  source_span: ‘anuttaraṁ sammāsambodhiṁ abhisambuddho’ti paccaññāsiṁ
  candidates:
  - 帶引語標記 ’ti（直接引述）
  - 不帶 ’ti（abhisambuddho paccaññāsiṁ，bj、sya-all、km）
  preferred: 帶引語標記 ’ti（直接引述）
  confidence: 0.85
  reason: 主底本與 10.1 皆有 ’ti；有無 ’ti 不改變核心命題，僅涉直接／間接引語形式。
- type: variant
  segment: sn56.11:10.3
  source_span: akuppā me vimutti
  candidates:
  - 不壞解脫（vimutti）
  - 不壞心解脫（cetovimutti）
  preferred: 不壞解脫（vimutti）
  confidence: 0.7
  reason: bj 與 pts1ed 作 cetovimutti（心解脫），主底本與 lexicon 所收詞條為 vimutti（不壞解脫）。
- type: grammatical
  segment: sn56.11:12.5
  source_span: tāvatiṁsā devā …pe…
  candidates:
  - 展開範圍包含「揚聲宣告：『此無上法輪……』」及承接下一段的「聽聞了三十三天的聲音後，」（同樣適用於 12.6–12.9）
  - 展開範圍僅止於「揚聲宣告：『此無上法輪……』」，各天段首的「聽聞了……的聲音後」在底本已省略
  preferred: 展開範圍包含「揚聲宣告：『此無上法輪……』」及承接下一段的「聽聞了三十三天的聲音後，」（同樣適用於 12.6–12.9）
  confidence: 0.75
  reason: sn56.11:12.6 與 12.10 段首皆無「聽聞了……的聲音後」，且 12.10 本身無 …pe…；將承接句納入 12.5–12.9 的 …pe… 展開，可完整保留各天遞相傳聲的命題而不致在 12.10 斷裂。
- type: variant
  segment: sn56.11:13.1
  source_span: tena layena
  candidates:
  - 保留 tena layena（那一瞬息）
  - 省略 tena layena（僅保留 tena khaṇena tena muhuttena）
  preferred: 保留 tena layena（那一瞬息）
  confidence: 0.75
  reason: 異讀註明 tena layena 見於 si、sya-all、km 寫本；主底本收錄此詞，故予保留。
new_terms:
- lemma: pothujjanika
  provisional_rendering: 凡夫的
  segment: sn56.11:2.3
  reason: derived from puthujjana（凡夫），與聖者（ariya）相對之技術詞，lexicon 尚未收錄。
- lemma: anariya
  provisional_rendering: 非聖的
  segment: sn56.11:2.3
  reason: 與 ariya 相對之評價性術語，lexicon 僅收 ariyasacca、ariya aṭṭhaṅgika magga 等詞，未單收 ariya / anariya。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn56.11:11.1
  reason: 指經教中之說法、解說或記說（亦為九分／十二分教之一），lexicon 尚未收錄。
- lemma: brahmaloka
  provisional_rendering: 梵天世界
  segment: sn56.11:13.1
  reason: 宇宙論界域專詞，lexicon 僅收 Brahmā（梵天）與 brahmakāyikā devā（梵眾天），未收 brahmaloka。
- lemma: devānubhāva
  provisional_rendering: 天威
  segment: sn56.11:13.2
  reason: 指諸天之威神力（deva + anubhāva），lexicon 尚未收錄。


========== 待修潤的 Layer C（20261128T135756Z_profile_gemini-4-hydrogen-high_p0） ==========

passages:
- segments:
  - sn56.11:0.1
  text: 相應部 56.11
- segments:
  - sn56.11:0.2
  text: 2. 轉法輪品
- segments:
  - sn56.11:0.3
  text: 轉法輪經
- segments:
  - sn56.11:1.1
  - sn56.11:1.2
  text: 一時，世尊住波羅奈仙人住處鹿野苑，告五比丘曰：
- segments:
  - sn56.11:2.1
  - sn56.11:2.2
  - sn56.11:2.3
  text: 「諸比丘！出家者不應行是二邊。何等為二？一者，耽著欲樂，下劣、粗俗，凡夫所行，非聖、無益；二者，自苦之行，是苦、非聖、無益。
- segments:
  - sn56.11:2.4
  text: 諸比丘！不近是二邊，有如來所覺中道，能生眼、生智，趣向寂靜、通達、正覺、涅槃。
- segments:
  - sn56.11:3.1
  - sn56.11:3.2
  - sn56.11:3.3
  - sn56.11:3.4
  text: 何等為如來所覺中道，能生眼、生智，趣向寂靜、通達、正覺、涅槃？即是八正道，謂正見、正思惟、正語、正業、正命、正精進、正念、正定。是即如來所覺中道，能生眼、生智，趣向寂靜、通達、正覺、涅槃。
- segments:
  - sn56.11:4.1
  - sn56.11:4.2
  text: 又，諸比丘！是苦聖諦：生苦，老苦，病苦，死苦，怨憎會苦，愛別離苦，求不得苦；略言之，五取蘊是苦。
- segments:
  - sn56.11:4.3
  - sn56.11:4.4
  - sn56.11:4.5
  text: 是苦集聖諦：即是愛，能招後有，與喜貪俱，處處歡喜，謂欲愛、有愛、無有愛。
- segments:
  - sn56.11:4.6
  - sn56.11:4.7
  text: 是苦滅聖諦：即彼愛無餘離貪而滅，捨、捨離、解脫、無著。
- segments:
  - sn56.11:4.8
  - sn56.11:4.9
  - sn56.11:4.10
  text: 是苦滅道聖諦：即是八正道，謂正見、〔正思惟、正語、正業、正命、正精進、正念、〕正定。
- segments:
  - sn56.11:5.1
  - sn56.11:5.2
  - sn56.11:5.3
  text: 諸比丘！『是苦聖諦』，我於先未聞法，生眼、生智、生慧、生明、生光。『是苦聖諦應遍知』，我於先〔未聞法，生眼、生智、生慧、生明、生光〕。『是苦聖諦已遍知』，我於先未聞法，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:6.1
  - sn56.11:6.2
  - sn56.11:6.3
  text: 『是苦集聖諦』，我於先未聞法，生眼、生智、生慧、生明、生光。『是苦集聖諦應斷』，我於先〔未聞法，生眼、生智、生慧、生明、生光〕。『是苦集聖諦已斷』，我於先未聞法，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:7.1
  - sn56.11:7.2
  - sn56.11:7.3
  text: 『是苦滅聖諦』，我於先未聞法，生眼、生智、生慧、生明、生光。『是苦滅聖諦應作證』，我於先〔未聞法，生眼、生智、生慧、生明、生光〕。『是苦滅聖諦已作證』，我於先未聞法，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:8.1
  - sn56.11:8.2
  - sn56.11:8.3
  text: 『是苦滅道聖諦』，我於先未聞法，生眼、生智、生慧、生明、生光。『是苦滅道聖諦應修』，我於先〔未聞法，生眼、生智、生慧、生明、生光〕。『是苦滅道聖諦已修』，我於先未聞法，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:9.1
  text: 諸比丘！是四聖諦，我如是三轉十二行相如實知見，猶未極清淨時，終不於諸天、魔、梵天世間，及沙門、婆羅門、天、人眾中，自稱『已覺阿耨多羅三藐三菩提』。
- segments:
  - sn56.11:10.1
  text: 諸比丘！是四聖諦，我如是三轉十二行相如實知見，既已極清淨，乃於諸天、魔、梵天世間，及沙門、婆羅門、天、人眾中，自稱『已覺阿耨多羅三藐三菩提』。
- segments:
  - sn56.11:10.2
  - sn56.11:10.3
  text: 我復生知見：『我有不壞解脫，是為最後生，今無後有。』」
- segments:
  - sn56.11:10.4
  - sn56.11:10.5
  text: 世尊說是語，五比丘心悅，歡喜讚歎。
- segments:
  - sn56.11:11.1
  - sn56.11:11.2
  text: 方演是解說時，尊者憍陳如遠塵離垢，得法眼淨：「凡有生起，無不滅者。」
- segments:
  - sn56.11:12.1
  - sn56.11:12.2
  text: 世尊既轉法輪，地神出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」
- segments:
  - sn56.11:12.3
  - sn56.11:12.4
  text: 聞地神聲已，四天王出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」
- segments:
  - sn56.11:12.5
  - sn56.11:12.6
  - sn56.11:12.7
  - sn56.11:12.8
  - sn56.11:12.9
  - sn56.11:12.10
  - sn56.11:12.11
  text: 聞四天王聲已，三十三天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」聞三十三天聲已，〕夜摩天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」聞夜摩天聲已，〕兜率天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」聞兜率天聲已，〕化樂天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」聞化樂天聲已，〕他化自在天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」聞他化自在天聲已，〕梵眾天出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」
- segments:
  - sn56.11:13.1
  - sn56.11:13.2
  text: 如是，於彼剎那、頃刻、須臾，其聲上徹梵天界。是十千世界震動、遍動、普震；無量廣大光明現於世間，勝諸天威德。
- segments:
  - sn56.11:14.1
  - sn56.11:14.2
  - sn56.11:14.3
  text: 爾時，世尊歎曰：「憍陳如已知哉！憍陳如已知哉！」是故尊者憍陳如，名為「阿若憍陳如」。
- segments:
  - sn56.11:14.4
  text: 第一。
notes:
- segments:
  - sn56.11:2.3
  note: 「自苦之行」（attakilamathānuyoga）為致力使自身疲苦之行，不用「苦修」以免誤帶正面褒義。
- segments:
  - sn56.11:3.3
  note: 「正思惟」（sammāsaṅkappa）依 R5 採傳統譯名；其巴利原義為「正意向、正志願」（出離、無瞋、無害之志），非僅思慮活動。
- segments:
  - sn56.11:4.2
  note: 「怨憎會」（appiyehi sampayoga）字面為「與不喜愛者會合」；依 lexicon v0.2 與 R5 採傳統三字名，與「愛別離」「求不得」節奏相配。
- segments:
  - sn56.11:4.2
  note: 「五取蘊」（pañcupādānakkhandha）中之「取」即執取，指被執取之五蘊（非五蘊本身）。
- segments:
  - sn56.11:4.3
  - sn56.11:4.4
  note: 「苦集」之「集」（samudaya）意為生起、由來；「愛」（taṇhā）指渴愛、執取之欲求，非愛情或慈愛。
- segments:
  - sn56.11:11.2
  note: 原文作「samudayadhamma / nirodhadhamma」（lexicon 正譯「集法／滅法」，謂凡有生起之性者皆有滅去之性）。依 lexicon v0.2 語義說明，Layer C 不疊用術語與釋義，直接以簡潔句式「凡有生起，無不滅者」出之。
- segments:
  - sn56.11:14.1
  note: 原文「udāna」（感興語）依 lexicon v0.2 建議，於正文直接化作動詞「歎曰」，不另出名詞。
- segments:
  - sn56.11:14.2
  - sn56.11:14.3
  note: 「阿若憍陳如」（Aññāsikoṇḍañña）中之「阿若」音譯自 aññāsi（他已知），正呼應前句世尊所歎「憍陳如已知哉」，經文於此說明名號由來。
deviations:
- segments:
  - sn56.11:5.2
  - sn56.11:6.2
  - sn56.11:7.2
  - sn56.11:8.2
  description: Layer B 依巴利語序將動詞「生起」置於〔 〕外；Layer C 因漢語動賓結構採「生眼、生智、生慧、生明、生光」，故將首個「生」字併入〔 〕內（沿用 baseline 處理），僅展開界線隨漢語句法微調，未增減命題。
changes:
- segments:
  - sn56.11:1.1
  - sn56.11:1.2
  before: 一時，世尊住波羅奈仙人住處鹿野苑。於彼處，告五比丘曰：
  after: 一時，世尊住波羅奈仙人住處鹿野苑，告五比丘曰：
  rule: R7
  profile: K1
  why_better: 前句已明言「波羅奈仙人住處鹿野苑」，「於彼處」純為翻譯巴利處格指示詞 tatra 的冗字；刪去並連成一句，開場一氣呵成，不再停頓。
- segments:
  - sn56.11:2.1
  before: 不應行此二邊
  after: 不應行是二邊
  rule: R13
  profile: K8
  why_better: 改用「是」承接下文，語氣更為沈穩自然，減少通篇「此」字的生硬書面感。
- segments:
  - sn56.11:2.3
  before: 於諸欲中耽著欲樂，下劣、粗俗，乃凡夫事
  after: 耽著欲樂，下劣、粗俗，凡夫所行
  rule: R7
  profile: K1
  why_better: 「耽著欲樂」已含諸欲義，刪去「於諸欲中」免除「欲」字疊床架屋；「凡夫所行」與前文「不應行」及後句「自苦之行」呼應，讀來較「乃凡夫事」更整飭。
- segments:
  - sn56.11:2.4
  before: 不近此二邊，有如來所覺中道，生眼、生智
  after: 不近是二邊，有如來所覺中道，能生眼、生智
  rule: R13
  profile: K8
  why_better: 「此」改「是」，並補出「能」字使「生眼、生智」明確作謂語推進，與後文「趣向」銜接更順暢。
- segments:
  - sn56.11:3.1
  before: 諸比丘！何等為如來所覺中道，生眼、生智
  after: 何等為如來所覺中道，能生眼、生智
  rule: R8
  profile: K3
  why_better: 2.4 甫稱「諸比丘」，緊接設問省去重複呼語，問答推進緊湊有力。
- segments:
  - sn56.11:3.2
  before: 即是八支聖道，謂：
  after: 即是八正道，謂
  rule: lexicon
  profile: null
  why_better: 依 lexicon v0.3 改用通行之「八正道」，較「八支聖道」更簡潔上口。
- segments:
  - sn56.11:3.4
  before: 諸比丘！此即是如來所覺中道，生眼、生智
  after: 是即如來所覺中道，能生眼、生智
  rule: R8
  profile: K3
  why_better: 承前省去重複呼語，並將「此即是」收束為「是即」，結語乾淨俐落。
- segments:
  - sn56.11:4.1
  - sn56.11:4.2
  before: 又，諸比丘！此是苦聖諦：生亦是苦，老亦是苦，病亦是苦，死亦是苦，怨憎會苦，愛別離苦，求不得亦苦；略而言之，五取蘊是苦。
  after: 又，諸比丘！是苦聖諦：生苦，老苦，病苦，死苦，怨憎會苦，愛別離苦，求不得苦；略言之，五取蘊是苦。
  rule: R7
  profile: K1
  why_better: 「此是」改「是」；「生苦，老苦，病苦，死苦」接「怨憎會苦，愛別離苦，求不得苦」一氣排比下來，免去前四「亦是」與末項「亦」字造成之參差，「略言之」亦較「略而言之」緊湊。
- segments:
  - sn56.11:4.3
  - sn56.11:4.4
  before: 又，諸比丘！此是苦集聖諦：即此愛
  after: 是苦集聖諦：即是愛
  rule: R8
  profile: K3
  why_better: 「又，諸比丘！」已於 4.1 開篇出現，此處省去呼語與轉折詞，與「是苦聖諦」直接對舉，四諦架構更清晰；「此」改「是」亦免重複。
- segments:
  - sn56.11:4.6
  - sn56.11:4.7
  before: 又，諸比丘！此是苦滅聖諦：即於彼愛
  after: 是苦滅聖諦：即彼愛
  rule: R9
  profile: K4
  why_better: 刪去重複呼語，並去掉「於」字讓「彼愛」直接作話題領起「無餘離貪而滅」，文氣不斷。
- segments:
  - sn56.11:4.8
  - sn56.11:4.9
  before: 又，諸比丘！此是苦滅道聖諦：即是八支聖道，謂：
  after: 是苦滅道聖諦：即是八正道，謂
  rule: lexicon
  profile: null
  why_better: 依 lexicon v0.3 改「八正道」，並統一四諦小標題句式（「是苦聖諦……是苦滅道聖諦」），節奏整齊。
- segments:
  - sn56.11:5.1
  - sn56.11:5.2
  - sn56.11:5.3
  - sn56.11:6.1
  - sn56.11:6.2
  - sn56.11:6.3
  - sn56.11:7.1
  - sn56.11:7.2
  - sn56.11:7.3
  - sn56.11:8.1
  - sn56.11:8.2
  - sn56.11:8.3
  before: 諸比丘！我於『此是苦聖諦』，先未聞法中，生眼、生智、生慧、生明、生光。又，諸比丘！我於『此苦聖諦應遍知』，先〔未聞法中，生眼、生智、生慧、生明、生光〕。又，諸比丘！我於『此苦聖諦已遍知』，先未聞法中，生眼、生智、生慧、生明、生光。（下三諦同此）
  after: 諸比丘！『是苦聖諦』，我於先未聞法，生眼、生智、生慧、生明、生光。『是苦聖諦應遍知』，我於先〔未聞法，生眼、生智、生慧、生明、生光〕。『是苦聖諦已遍知』，我於先未聞法，生眼、生智、生慧、生明、生光。（下三諦依此推進）
  rule: R9
  profile: K4
  why_better: 去除貼近巴利格位的「我於『……』」以及兩「於」字避諱造成的「先未聞法中」，改以聖諦命題居首作話題，隨後才說「我於先未聞法，生眼……」，同時刪去句間十一處「又，諸比丘！」，使十二行相如行雲流水般依單一句型推進，朗讀時重心與節奏分明。
- segments:
  - sn56.11:9.1
  before: 我於此四聖諦，如是三轉十二行相如實知見，猶未極清淨時……自稱『已覺無上正等覺』。
  after: 是四聖諦，我如是三轉十二行相如實知見，猶未極清淨時……自稱『已覺阿耨多羅三藐三菩提』。
  rule: R9
  profile: K4
  why_better: 將「此四聖諦」改為「是四聖諦」並置於句首作話題，去掉「於」，同時依 lexicon v0.3 改用「阿耨多羅三藐三菩提」，既有口誦韻律又免「於此」格位腔。
- segments:
  - sn56.11:10.1
  before: 我於此四聖諦，如是三轉十二行相如實知見，既已極清淨……自稱『已覺無上正等覺』。
  after: 是四聖諦，我如是三轉十二行相如實知見，既已極清淨……自稱『已覺阿耨多羅三藐三菩提』。
  rule: R9
  profile: K4
  why_better: 與 9.1 同採話題先行與「阿耨多羅三藐三菩提」，前後對稱呼應，朗讀時氣勢一貫。
- segments:
  - sn56.11:10.2
  - sn56.11:10.3
  before: 我復生智與見：『我有不動解脫，此是最後生，今無後有。』」
  after: 我復生知見：『我有不壞解脫，是為最後生，今無後有。』」
  rule: lexicon
  profile: null
  why_better: 依 lexicon v0.3 改「不壞解脫」；「智與見」簡作「知見」，「此是最後生」改「是為最後生」，避開「此」字且宣告語氣更莊重沉著。
- segments:
  - sn56.11:10.4
  - sn56.11:10.5
  before: 世尊說是語。五比丘心悅，歡喜讚歎世尊所說。
  after: 世尊說是語，五比丘心悅，歡喜讚歎。
  rule: R8
  profile: K3
  why_better: 前四字已言「世尊說是語」，後句承前省去「世尊所說」，免除「世尊……說……世尊所說」同詞複沓，收束更簡淨。
- segments:
  - sn56.11:11.1
  before: 又，方演此解說時，尊者憍陳如遠塵離垢法眼生：
  after: 方演是解說時，尊者憍陳如遠塵離垢，得法眼淨：
  rule: lexicon
  profile: null
  why_better: 依 lexicon v0.3 採兩個四字句「遠塵離垢，得法眼淨」，節奏鏗鏘；同時省去句首「又」字並將「此」改「是」，自然銜接「凡有生起，無不滅者」。
- segments:
  - sn56.11:12.1
  - sn56.11:12.2
  before: 又，世尊既轉法輪，地居天出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，及世間餘眾所能逆轉。」
  after: 世尊既轉法輪，地神出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」
  rule: lexicon
  profile: null
  why_better: 依 lexicon v0.3 改「地神」，並以「是」代「此」；宣告詞改採羅什「若……若……所不能逆轉」句式，將人與天魔分列兩組，誦讀時較長串「非……」列舉更有頓挫感。
- segments:
  - sn56.11:12.3
  - sn56.11:12.4
  - sn56.11:12.5
  - sn56.11:12.6
  - sn56.11:12.7
  - sn56.11:12.8
  - sn56.11:12.9
  - sn56.11:12.10
  - sn56.11:12.11
  before: 聞地居天聲已，四大王天出聲宣告：「……轉此無上法輪；非沙門、婆羅門、天、魔、梵天，及世間餘眾所能逆轉。」（諸天段同此）
  after: 聞地神聲已，四天王出聲宣告：「……轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。」（諸天段依公式同此）
  rule: lexicon
  profile: null
  why_better: 依 lexicon v0.3 改「地神」「四天王」，並使各層諸天宣告詞與 12.2 一字不差（R11 公式固定），層層遞升時音節一致。
- segments:
  - sn56.11:13.1
  - sn56.11:13.2
  before: 其聲上徹，至於梵天界。此十千世界震動、遍動、普震；有無量廣大光明現於世間，勝諸天威德。
  after: 其聲上徹梵天界。是十千世界震動、遍動、普震；無量廣大光明現於世間，勝諸天威德。
  rule: R7
  profile: K1
  why_better: 刪去「至於」與存在動詞「有」，改「此」為「是」，讓「其聲上徹梵天界」與「無量廣大光明現於世間」直截有力，景象更為壯闊。
declined:
- segments:
  - sn56.11:3.4
  rule: R7
  reason: 3.4 複述 2.4 與 3.1「如來所覺中道……」，雖字面重複，但屬中道定義之結構收束（K2 保留框架），刪去或改寫會削弱結尾定論之力度。
- segments:
  - sn56.11:4.2
  rule: R13
  reason: 「略言之」之「之」為實指代詞（「總而言之」），並非無義裝飾；若刪去成「略言」，反顯急促而不合漢語慣用。
- segments:
  - sn56.11:10.1
  rule: R8
  reason: 10.1 緊接 9.1 之後，若依 R8 省去「諸比丘！」，則會破壞 9.1（尚未清淨時終不自稱）與 10.1（既已清淨乃自稱）之間莊嚴對稱的呼告節奏。
- segments:
  - sn56.11:11.2
  rule: R10
  reason: 「凡有生起，無不滅者」為 Honk 明文保留且節奏極佳之句，故不更動。
- segments:
  - sn56.11:13.1
  - sn56.11:13.2
  rule: R7
  reason: 「剎那、頃刻、須臾」與「震動、遍動、普震」雖為近義三疊，但屬巴利經文極具張力的遞進描寫，精簡後反而失去宇宙震動的層次感。
- segments:
  - sn56.11:14.2
  rule: R8
  reason: 「憍陳如已知哉！憍陳如已知哉！」為 Honk 明文保留之歎詞，疊句正表現世尊當下之驚歎，不宜省略。
formula_design:
  segments:
  - sn56.11:5.1
  - sn56.11:5.2
  - sn56.11:5.3
  - sn56.11:6.1
  - sn56.11:6.2
  - sn56.11:6.3
  - sn56.11:7.1
  - sn56.11:7.2
  - sn56.11:7.3
  - sn56.11:8.1
  - sn56.11:8.2
  - sn56.11:8.3
  pattern: （首句加「諸比丘！」）『是〔諦名／應行／已行〕』，我於先未聞法，生眼、生智、生慧、生明、生光。（第二轉展開範圍依 Layer B 標作「我於先〔未聞法，生眼、生智、生慧、生明、生光〕。」）
  rationale: 依 R9（K4）將核心命題置於句首作話題，擺脫 baseline「我於『……』」的巴利格位語序；依 R13（K8）將指示詞統一為「是」；去除「我於『……』」後，亦恢復 lexicon 正譯「於先未聞法」，解決撞字問題；同時依 R8、R7 省去句間重複的「又，諸比丘！」，使十二句僅憑『諦名』→「我於先未聞法」→「生眼、生智、生慧、生明、生光」的三段節拍整齊推進（R6、R11）。
uncertainties: []
new_terms:
- lemma: pothujjanika
  provisional_rendering: 凡夫所行
  segment: sn56.11:2.3
  reason: lexicon 尚未收錄，對應 puthujjana（凡夫）之形容詞，依文脈譯作「凡夫所行」。
- lemma: anariya
  provisional_rendering: 非聖
  segment: sn56.11:2.3
  reason: lexicon 尚未收錄，與聖者（ariya）相對。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn56.11:11.1
  reason: lexicon 尚未收錄，指經教中之解說。
- lemma: brahmaloka
  provisional_rendering: 梵天界
  segment: sn56.11:13.1
  reason: lexicon 僅收 Brahmā 與 brahmakāyikā devā，未單收 brahmaloka。
- lemma: devānubhāva
  provisional_rendering: 威德
  segment: sn56.11:13.2
  reason: lexicon 尚未收錄，指諸天之威神力（於「諸天威德」中已含 deva）。


========== 審查報告（run 20261128T140132Z_critic_gemini-4-hydrogen-high_p0） ==========

findings:
- severity: style
  category: style
  segments:
  - sn56.11:4.1
  - sn56.11:4.3
  - sn56.11:4.6
  - sn56.11:4.8
  quote: 是苦集聖諦：即是愛……是苦滅道聖諦：即是八正道
  issue: 依 R13 將「此是」省作「是」後置於冒號前，使 4.3、4.8 形成「是……：即是……」的「是」字疊用；且單用「是」領起冒號不如羅什「是苦，是苦集」作完整判斷句自然，為機械套用 R13 反而讀來生硬之處（4.1、4.6 亦同此句式）。
  suggestion: 改為話題句「苦聖諦者，生苦……；苦集聖諦者，即是愛……；苦滅聖諦者……；苦滅道聖諦者，即是八正道……」，或恢復指示代詞作「此苦聖諦：」「此苦集聖諦：」。
- severity: minor
  category: drift
  segments:
  - sn56.11:4.7
  quote: 即彼愛無餘離貪而滅，捨、捨離、解脫、無著。
  issue: 一、依 R9 刪去「於」與「之」後，「彼愛」成為「無餘離貪而滅」的主語，其後的「捨、捨離、解脫、無著」遂失去受詞標記，讀來彷彿「愛」在「捨」，或四詞懸空（底本 tassāyeva taṇhāya 為此諸名詞的領格對象）。二、底本 asesavirāganirodho 在 Layer B 已標記語法歧義（首選「無餘離貪與滅」），Layer C 改採次選「無餘離貪而滅」卻清空 uncertainties，未依 spec §9 保留不確定性或說明取捨。
  suggestion: 可改為「即於彼愛無餘離貪、滅、捨、捨離、解脫、無著」或「即彼愛無餘離貪而滅，亦捨、捨離、解脫、無著之」（或改採 Layer B 首選「無餘離貪與滅」），並依 spec §9 於 uncertainties 保留 asesavirāganirodho 之切分歧義。
- severity: style
  category: style
  segments:
  - sn56.11:5.1
  - sn56.11:5.2
  - sn56.11:5.3
  - sn56.11:6.1
  - sn56.11:6.2
  - sn56.11:6.3
  - sn56.11:7.1
  - sn56.11:7.2
  - sn56.11:7.3
  - sn56.11:8.1
  - sn56.11:8.2
  - sn56.11:8.3
  quote: 『是苦聖諦』，我於先未聞法，生眼、生智、生慧、生明、生光。
  issue: 依 R9 將聖諦引語置於句首並去「於」，但緊接的「我於先未聞法」把「於」用在「先未聞法」上，致使句首『是苦聖諦』（及『是苦聖諦應遍知』等十一句）與「生眼、生智……」之間缺乏句法聯繫，引語懸置句端，為套用 R9 而反令文氣斷裂。
  suggestion: 可在引語後以「者」標示話題並維持先聞後生眼之序，或於不添「於」撞字的前提下調整語序，例如「『是苦聖諦』，先未聞法中，我生眼、生智、生慧、生明、生光」，或「我於先未聞法，於『是苦聖諦』生眼、生智、生慧、生明、生光」。
- severity: minor
  category: drift
  segments:
  - sn56.11:9.1
  - sn56.11:10.1
  quote: 是四聖諦，我如是三轉十二行相如實知見，猶未極清淨時，終不於諸天、魔、梵天世間……自稱
  issue: 一、底本主語為 ñāṇadassanaṁ（我的如實知見），依 R9 省去「於」與「之」後，「我如是三轉十二行相如實知見」讀成動賓子句，導致「猶未極清淨時」（10.1「既已極清淨」）失去名詞主語，彷彿指「我」或「四聖諦」未清淨。二、底本 yāvakīvaṁ ... neva tāva 為「只要尚未……在此期間便不……」（時間關聯），譯作「終不」略帶「永遠不」的語氣，與「猶未……時」搭配亦微有時間焦點偏移。
  suggestion: 可改為「是四聖諦，我如是三轉十二行相之如實知見，猶未極清淨時，未嘗於……自稱……（10.1 作：……之如實知見，既已極清淨，乃於……自稱……）」。
- severity: style
  category: style
  segments:
  - sn56.11:11.1
  quote: 方演是解說時
  issue: 底本 veyyākaraṇasmiṁ bhaññamāne 為「當此解說正被宣說時」。「演」字略帶文飾，且與「解說」微嫌重複，較不合 R6「樸素優先於藻飾」。
  suggestion: 改為「方說是解說時」或「正說是解說時」。
- severity: style
  category: style
  segments:
  - sn56.11:12.2
  - sn56.11:12.4
  - sn56.11:12.5
  - sn56.11:12.6
  - sn56.11:12.7
  - sn56.11:12.8
  - sn56.11:12.9
  - sn56.11:12.11
  quote: 轉是無上法輪；若沙門、婆羅門，若天、魔、梵天，及世間餘眾所不能逆轉。
  issue: 以分號「；」切斷前後兩半，使後半「若……所不能逆轉」缺少主語或否定判斷詞（如「此輪」「非」），淪為懸空的「所……」字名詞片語；即便欲仿羅什《法華經》後置修飾句法，亦不應以分號隔斷。
  suggestion: 將分號改為逗號「，」使「若……所不能逆轉」直接承接「是無上法輪」，或維持分號而補出判斷結構，如「；非沙門、婆羅門，若天、魔、梵天，及世間餘眾所能逆轉」。
scores:
  fidelity: 4
  doctrine: 5
  terminology: 5
  style: 4
verdict: revise
summary: 全篇無義理污染，術語嚴守 lexicon v0.3，整體簡潔可誦；惟多處因機械套用 R9、R13 而造成句法懸空或語氣生硬（4.3/4.8、4.7、5.1–8.3、9.1/10.1、12.2 等），且 4.7 採次選譯法而未保留原 uncertainty，建議微調後可臻完善。


========== 人類審閱與 coordinator 裁定（decisions.yaml） ==========

# SN 56.11 決策紀錄（spec §10、§13）
# by: coordinator（Claude Opus 5.5）| human（Honk）

- date: 2026-11-28
  by: human
  stage: human review of round 2 Layer C
  refs: [20261128T124649Z_literary_gemini-4-hydrogen-high_v0.2, 20261128T125035Z_critic_gemini-4-hydrogen-high_v0.2]
  decision: 方向正確，往此版本收斂，不改整體方向。
  notes:
    - 讀起來已有譯經感，不只是直譯加文言虛詞。
    - 認可的處理範例：「凡有生起，無不滅者」「憍陳如已知哉！」——簡潔、自然、有節奏，且未加義。
    - 三轉十二行相（5.1–8.3）要整段重整節奏，不要逐句修補。
    - 不必把每句都修成名句；保留早期佛典直接、樸素、程序性的氣質。
  follow_up: 新增修潤（revise）步驟；以上原則寫入 rules R6 與 literary / revise prompt。

- date: 2026-11-28
  by: coordinator
  stage: adjudication of round 2 critic report
  decision: critic 六項 findings 全數成立，交修潤步驟處理。
  notes:
    - 9.1 漏譯 yāvakīvaṁ 的時間條件關係（minor/omission），修潤時必須補回。
    - 12.x「世間一切」宜回到「任何人」義（kenaci），屬 minor。

- date: 2026-11-28
  by: coordinator
  stage: adjudication of revise r1 critic report
  refs: [20261128T125806Z_revise_gemini-4-hydrogen-high_r1, 20261128T130034Z_critic_gemini-4-hydrogen-high_r1]
  decision: r1 修潤成功（fidelity 5 / doctrine 5 / terminology 5 / style 4），critic 四項 style findings 全數成立，再修潤一輪。
  notes:
    - 三轉十二行相採單一句型的方向正確，保留；只需解決「於……於……」撞字與「諸比丘」夾在中間造成的停頓，十二句仍須同一句型。
    - critic 建議的破折號句式（「——於此生眼」）不採用，破折號不合譯經體。
    - 9.1「方其我」改掉；9.1 與 10.1 須保持前後呼應的對稱句式。
    - 其餘段落（尤其 Honk 點名喜歡的 11.2、14.2）不動。

- date: 2026-11-28
  by: coordinator
  stage: final adjudication (revise r2)
  refs: [20261128T130253Z_revise_gemini-4-hydrogen-high_r2, 20261128T130459Z_critic_gemini-4-hydrogen-high_r2]
  decision: 停止修潤迴圈，以 r2 加兩處 coordinator 小改定稿，標記為 accepted（羅什語料研究前的 baseline）。
  notes:
    - r2 審查 fidelity 5 / doctrine 5 / terminology 5 / style 4，無語義問題。
    - 停止理由：critic 開始擺盪。它對三轉十二行相建議回到引語置首（即 round 2 被它批評「孤懸」的寫法），
      對 12.x 建議回到「世間一切」（即 r1 被它批評「泛化」的寫法）。
    - 不採納：三轉十二行相句型維持 r2（「我於『……』，先未聞法中，生眼、生智、生慧、生明、生光」）。
    - 採納並由 coordinator 直接修改：12.x「乃至世間任何人所能逆轉」→「及世間餘眾所能逆轉」（「任何人」為白話；「餘眾」不窄化為人類）；
      13.2「劇顫」→「普震」。
    - Honk 指示 SN 56.11 保留為語料研究前的 baseline；style profile 完成後再評估是否重潤。
  acceptance_checklist:   # spec §14
    semantic_baseline: done
    literary_version: done
    fidelity_review: passed (critic r2 fidelity 5)
    terminology_validation: passed (critic r2 terminology 5)
    doctrinal_drift_check: passed (critic r2 doctrine 5)
    provenance: complete (final.yaml lineage)
    uncertainties: 見 final.yaml open_uncertainties
    coordinator_approval: yes


請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具，不要讀寫檔案。
