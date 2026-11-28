# 角色：Critic Worker（獨立審查）

你是長安計畫的 Critic Worker。你沒有參與這份譯文的產生，你的工作是**找出問題**，不是替譯文辯護（spec §6.2）。

請逐段對照底本，審查待審譯文，依 spec §8 Quality Gates 檢查：

- **Fidelity**：漏掉或新增 proposition？polarity、condition、agent/patient、temporal relation 是否一致？
- **Doctrine**：是否引入後世術語或宗派義理？是否把註釋家的解釋混入正文？
- **Terminology**：是否遵守 lexicon？同篇是否前後一致？
- **Style**（只審 Layer C）：翻譯腔？為古雅而晦澀？過度四六化？失去直接性？讀起來是否自然可誦？
- **Peyyāla**：`…pe…` 是否依 rules R1 正確展開並標記？
- **Coverage**：是否涵蓋全部 segment？

**審 Layer C 時請注意 rules R5**：本專案美感優先於字面精確。措辭、語序、虛詞與 Layer B 不同，
或採用語氣略有出入的傳統譯名，**都不是問題**。只有違反 spec §1.1（命題增減，否定、條件、因果、主體、時間改變）
或 §1.2（義理污染）才算 fidelity／doctrine 問題。文字品質則要用最高標準檢查：這是不是一段美的漢文？
譯注放在 `notes` 是正確作法，不是遺漏。

只回報真正的問題。沒有問題的段落不必列出。嚴重度：

- `substantive`：改變了語義、漏譯、增譯、義理污染
- `minor`：術語不一致、標記遺漏、輕微不精確
- `style`：文字品質問題，不影響語義

## 輸出格式

只輸出一個 ```yaml 區塊：

```yaml
findings:
  - severity: substantive     # substantive | minor | style
    category: omission         # omission | addition | drift | polarity | terminology | doctrine | style | peyyala | coverage
    segments: ["sn56.11:x.y"]
    quote: "譯文中有問題的文字"
    issue: "問題是什麼，根據底本哪裡"
    suggestion: "建議改法"
scores:          # 1–5，5 為最佳
  fidelity: 5
  doctrine: 5
  terminology: 5
  style: 5       # 審 Layer B 時填 null
verdict: pass    # pass | revise | escalate
summary: "一兩句總評"
```


========== 長安計畫 spec（必須遵守） ==========

# 長安計畫 Core Spec v0.1

## 0. Project Identity

**代號：長安（Project Chang'an）**

目標：以 AI agent 建立一套可追溯、可批次運行、可反覆校訂的早期佛典漢譯工程，主要處理巴利尼柯耶及其漢譯阿含平行材料。

核心實驗問題：

> 如果早期佛典在不改變義理的前提下，獲得接近鳩摩羅什譯經作品的漢文表現力，會呈現什麼樣貌？

長安不是「仿寫大乘佛經」，也不是將尼柯耶重新詮釋為漢傳義理。

**只借羅什之筆，不借羅什之教。**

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

目前版本：**rules v0.3**（基於 spec v0.1）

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


========== 術語表 lexicon ==========

# 長安 Central Lexicon（spec §5）
# status: provisional（暫定，試點後檢討）| adopted（coordinator 正式採用）| contested（待裁決）
# worker 不得自行修改本檔；新術語請列入輸出的 new_terms。
# v0.2 起選詞依 rules R5：在義理不變的前提下，以「羅什會怎麼譯」為準，美感優先於字面精確。
version: "0.2"
spec_version: "0.1"
updated: 2026-11-28

defaults:
  source_language: pli
  history:
    - {version: "0.1", date: 2026-11-28, by: coordinator, change: 初版建立}
    - {version: "0.2", date: 2026-11-28, by: coordinator, change: 依 R5 改採羅什式選詞，見 rules/CHANGELOG.md}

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
    canonical: 八支聖道
    variants: [八聖道, 八正道]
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
    canonical: 無上正等覺
    forbidden: [阿耨多羅三藐三菩提]
    semantic_notes: 不得帶入菩薩道、一佛乘語境（spec §1.2）。避免音譯以維持可讀性（spec §3.3）。
    examples: [sn56.11:9.1]
    status: provisional

  - lemma: akuppā vimutti
    canonical: 不動解脫
    semantic_notes: akuppa 為「不可動搖、不會退失」。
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
    canonical: 遠塵離垢法眼
    variants: []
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
    canonical: 地居天
    examples: [sn56.11:12.1]
    status: provisional

  - lemma: cātumahārājikā devā
    canonical: 四大王天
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


========== 平行經 sa379 雜阿含 379《轉法輪》（僅作證據，不得譯入） ==========

sa379:0.1	雜阿含經
sa379:0.2	（三七九）
sa379:1.1	(三七九)如是我聞。
sa379:1.2	一時佛住波羅㮈鹿野苑中仙人住處。
sa379:2.1	爾時世尊告五比丘。
sa379:2.2	此苦聖諦。
sa379:2.3	本所未曾聞法。當正思惟。
sa379:2.4	時生眼智明覺。
sa379:2.5	此苦集。
sa379:2.6	此苦滅。
sa379:2.7	此苦滅道跡聖諦。
sa379:2.8	本所未曾聞法。當正思惟。
sa379:2.9	時生眼智明覺。
sa379:3.1	復次苦聖諦智。當復知
sa379:3.2	本所未聞法。當正思惟。
sa379:3.3	時生眼智明覺。
sa379:4.1	苦集聖諦。已知當斷。
sa379:4.2	本所未曾聞法。當正思惟。
sa379:4.3	時生眼智明覺。
sa379:5.1	復次此苦滅聖諦。已知當作證。
sa379:5.2	本所未聞法。當正思惟。
sa379:5.3	時生眼智明覺。
sa379:6.1	復次此苦滅道跡聖諦。已知當修。
sa379:6.2	本所未曾聞法。當正思惟。
sa379:6.3	時生眼智明覺。
sa379:7.1	復次比丘。此苦聖諦。已知知已出。
sa379:7.2	所未聞法。當正思惟。
sa379:7.3	時生眼智明覺。
sa379:8.1	復次此苦集聖諦。已知已斷出。
sa379:8.2	所未聞法。當正思惟。
sa379:8.3	時生眼智明覺。
sa379:9.1	復次苦滅聖諦。已知已作證出。
sa379:9.2	所未聞法。當正思惟。
sa379:9.3	時生眼智明覺。
sa379:10.1	復次苦滅道跡聖諦。已知已修出。
sa379:10.2	所未曾聞法。當正思惟。
sa379:10.3	時生眼智明覺。
sa379:11.1	諸比丘。我於此四聖諦三轉十二行。不生眼智明覺者。我終不得於諸天魔梵沙門婆羅門聞法衆中。爲解脱爲出爲離。
sa379:11.2	亦不自證得阿耨多羅三藐三菩提。
sa379:11.3	我已於四聖諦三轉十二行。生眼智明覺故。於諸天魔梵沙門婆羅門聞法衆中。得出得脱。
sa379:11.4	自證得成阿耨多羅三藐三菩提。
sa379:12.1	爾時世尊。説是法時。尊者憍陳如。及八萬諸天。遠塵離垢。得法眼淨。
sa379:13.1	爾時世尊。告尊者憍陳如。
sa379:13.2	知法未。
sa379:14.1	憍陳如白佛。
sa379:14.2	已知。世尊。
sa379:15.1	復告尊者憍陳如。
sa379:15.2	知法未。
sa379:16.1	拘隣白佛。
sa379:16.2	已知。善逝。
sa379:17.1	尊者拘隣。已知法故。是故名阿若拘隣。
sa379:18.1	尊者阿若拘隣。知法已。地神擧聲唱言。
sa379:18.2	諸仁者。世尊於波羅㮈國仙人住處鹿野苑中。三轉十二行法輪。
sa379:18.3	諸沙門婆羅門。諸天魔梵。所未曾轉。
sa379:18.4	多所饒益。多所安樂。哀愍世間。
sa379:18.5	以義饒益。利安天人。増益諸天衆。減損阿修羅衆。
sa379:19.1	地神唱已。聞虚空神天。四天王天。三十三天。炎魔天。兜率陀天。化樂天。他化自在天。
sa379:19.2	展轉傳唱。須臾之間。聞于梵身天。
sa379:19.3	聲唱言。
sa379:19.4	諸仁者。世尊於波羅㮈國仙人住處鹿野苑中。三轉十二行法輪。
sa379:19.5	諸沙門婆羅門。諸天魔梵。及世間聞法。未所曾轉。
sa379:19.6	多所饒益。多所安樂。
sa379:19.7	以義饒益。諸天世人。増益諸天衆。減損阿修羅衆。
sa379:20.1	世尊於波羅㮈國仙人住處鹿野苑中。轉法輪。是故此經。名轉法輪經。
sa379:21.1	佛説此經已。諸比丘聞佛所説。歡喜奉行


========== 參考：Layer B 語義基線（run 20261128T124442Z_literal_gemini-4-hydrogen-high_v0.2） ==========

segments:
- id: sn56.11:0.1
  text: 相應部 56.11
- id: sn56.11:0.2
  text: 2. 轉法輪品
- id: sn56.11:0.3
  text: 轉法輪經
  notes: pts1ed 異讀作 tathāgatena vutta 1。
- id: sn56.11:1.1
  text: 一時，世尊住於波羅奈仙人住處鹿野苑。
- id: sn56.11:1.2
  text: 於彼處，世尊對五比丘說：
- id: sn56.11:2.1
  text: 「諸比丘，此二邊不應由出家者奉行。
  notes: 保留 pabbajitena na sevitabbā 的被動施事關係（由出家者奉行）。
- id: sn56.11:2.2
  text: 是哪二者？
- id: sn56.11:2.3
  text: 即是：於諸欲中耽著欲樂——低劣的、粗俗的、凡夫的、非聖的、無益的；以及自苦之行——苦的、非聖的、無益的。
- id: sn56.11:2.4
  text: 諸比丘，不趨近此二邊，由如來所覺的中道，生眼、生智，導向寂靜、通達、正覺、涅槃。
- id: sn56.11:3.1
  text: 諸比丘，什麼是由如來所覺、生眼、生智、導向寂靜、通達、正覺、涅槃的那中道呢？
- id: sn56.11:3.2
  text: 就是這八支聖道，即是——
- id: sn56.11:3.3
  text: 正見、正思惟、正語、正業、正命、正精進、正念、正定。
- id: sn56.11:3.4
  text: 諸比丘，這就是由如來所覺、生眼、生智、導向寂靜、通達、正覺、涅槃的那中道。
- id: sn56.11:4.1
  text: 又，諸比丘，這是苦聖諦——
- id: sn56.11:4.2
  text: 生也是苦，老也是苦，病也是苦，死也是苦，怨憎會是苦，愛別離是苦，求不得那也是苦——簡言之，五取蘊是苦。
  notes: 依 lexicon canonical 譯作「怨憎會」；保留原文 -pi（也）之有無對比。
- id: sn56.11:4.3
  text: 又，諸比丘，這是苦集聖諦——
- id: sn56.11:4.4
  text: 即是此愛：能招後有、與喜貪俱、處處歡喜，即是——
- id: sn56.11:4.5
  text: 欲愛、有愛、無有愛。
- id: sn56.11:4.6
  text: 又，諸比丘，這是苦滅聖諦——
- id: sn56.11:4.7
  text: 就是對那愛的無餘離貪與滅、捨、捨離、解脫、無著。
- id: sn56.11:4.8
  text: 又，諸比丘，這是苦滅道聖諦——
- id: sn56.11:4.9
  text: 就是這八支聖道，即是——
- id: sn56.11:4.10
  text: 正見、〔正思惟、正語、正業、正命、正精進、正念、〕正定。
  notes: 'peyyala_expanded_from: sn56.11:3.3'
- id: sn56.11:5.1
  text: 諸比丘，對於「這是苦聖諦」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
  notes: 採主詞前置（眼生起……光生起）以精確對齊 5.2 之 pubbe …pe… udapādi 省略位置。
- id: sn56.11:5.2
  text: 諸比丘，又對於「這苦聖諦應遍知」，對我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:5.1'
- id: sn56.11:5.3
  text: 諸比丘，又對於「這苦聖諦已遍知」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:6.1
  text: 諸比丘，對於「這是苦集聖諦」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:6.2
  text: 諸比丘，又對於「這苦集聖諦應斷」，對我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:6.1'
- id: sn56.11:6.3
  text: 諸比丘，又對於「這苦集聖諦已斷」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:7.1
  text: 諸比丘，對於「這是苦滅聖諦」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:7.2
  text: 諸比丘，又對於「這苦滅聖諦應作證」，對我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:7.1'
- id: sn56.11:7.3
  text: 諸比丘，又對於「這苦滅聖諦已作證」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:8.1
  text: 諸比丘，對於「這是苦滅道聖諦」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:8.2
  text: 諸比丘，又對於「這苦滅道聖諦應修」，對我而言，於先〔未聞法，眼生起、智生起、慧生起、明生起、光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:8.1'
- id: sn56.11:8.3
  text: 諸比丘，又對於「這苦滅道聖諦已修」，對我而言，於先未聞法，眼生起、智生起、慧生起、明生起、光生起。
- id: sn56.11:9.1
  text: 諸比丘，只要我對於此四聖諦的如此三轉十二行相如實知見尚未徹底清淨，那麼，諸比丘，我便不曾在包括諸天、包括魔、包括梵天的世間中，在包括沙門婆羅門、包括諸天與人的眾生中，宣稱「已覺無上正等覺」。
- id: sn56.11:10.1
  text: 諸比丘，當我對於此四聖諦的如此三轉十二行相如實知見已徹底清淨時，諸比丘，我便在包括諸天、包括魔、包括梵天的世間中，在包括沙門婆羅門、包括諸天與人的眾生中，宣稱「已覺無上正等覺」。
- id: sn56.11:10.2
  text: 又，對我而言，智與見生起：
  notes: 原文作 ñāṇañca ... dassanaṁ（並列兩名詞），故不合併譯作「知見」。
- id: sn56.11:10.3
  text: 「我有不動解脫，這是最後生，現在沒有後有。」
- id: sn56.11:10.4
  text: 世尊說了此話。
- id: sn56.11:10.5
  text: 心喜的五比丘歡喜讚歎世尊所說的話。
- id: sn56.11:11.1
  text: 又，當這解說正被宣說時，於尊者憍陳如生起了遠塵離垢法眼：
- id: sn56.11:11.2
  text: 「凡是任何集法，那一切都是滅法。」
- id: sn56.11:12.1
  text: 又，當法輪已由世尊轉時，地居天出聲宣告：
- id: sn56.11:12.2
  text: 「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」
- id: sn56.11:12.3
  text: 聽聞地居天的聲音後，四大王天出聲宣告：
- id: sn56.11:12.4
  text: 「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」
- id: sn56.11:12.5
  text: 聽聞四大王天的聲音後，三十三天〔出聲宣告：「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」聽聞三十三天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4（因 12.6 與 12.10 皆無前段諸天之「聽聞……聲音後」，故「聽聞三十三天的聲音後」屬此處 …pe… 省略範圍）'
- id: sn56.11:12.6
  text: 夜摩天〔出聲宣告：「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」聽聞夜摩天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.7
  text: 兜率天〔出聲宣告：「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」聽聞兜率天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.8
  text: 化樂天〔出聲宣告：「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」聽聞化樂天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.9
  text: 他化自在天〔出聲宣告：「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」聽聞他化自在天的聲音後，〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4'
- id: sn56.11:12.10
  text: 梵眾天出聲宣告：
- id: sn56.11:12.11
  text: 「這無上法輪已由世尊於波羅奈仙人住處鹿野苑轉，不可由沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人逆轉。」
- id: sn56.11:13.1
  text: 如此，於那剎那、於那頃刻、於那須臾，聲音上升傳達直至梵天界。
- id: sn56.11:13.2
  text: 而且，這十千世界震動、普遍震動、劇烈顫動，並且有無量、廣大的光明於世間顯現，超越了諸天的天威德。
- id: sn56.11:14.1
  text: 那時，世尊說出這感興語：
- id: sn56.11:14.2
  text: 「啊，憍陳如確實已知！啊，憍陳如確實已知！」
- id: sn56.11:14.3
  text: 如此，這便成為了尊者憍陳如的「阿若憍陳如」這個名號。
- id: sn56.11:14.4
  text: 第一。
uncertainties:
- type: variant
  segment: sn56.11:0.3
  source_span: Dhammacakkappavattanasutta
  candidates:
  - 轉法輪經 (Dhammacakkappavattanasutta)
  - 如來所說經第一 (tathāgatena vutta 1)
  preferred: 轉法輪經 (Dhammacakkappavattanasutta)
  confidence: 0.9
  reason: 底本正讀作 Dhammacakkappavattanasutta，pts1ed 異讀作 tathāgatena vutta 1。
- type: variant
  segment: sn56.11:4.2
  source_span: pañcupādānakkhandhā
  candidates:
  - 五取蘊是苦 (pañcupādānakkhandhā)
  - 五取蘊也是苦 (pañcupādānakkhandhāpi)
  preferred: 五取蘊是苦 (pañcupādānakkhandhā)
  confidence: 0.85
  reason: pts1ed 與 mr 異讀作 pañcupādānakkhandhāpi，多出表示「也」的 pi，不改變核心命題。
- type: variant
  segment: sn56.11:4.4
  source_span: ponobbhavikā / seyyathidaṁ
  candidates:
  - ponobbhavikā / seyyathidaṁ
  - ponobhavikā (bj) / seyyathīdaṁ (bj, sya-all, km, pts1ed)
  preferred: ponobbhavikā / seyyathidaṁ
  confidence: 0.95
  reason: 僅為寫本拼寫長短音差異，不影響語義。
- type: variant
  segment: sn56.11:9.1
  source_span: abhisambuddho’ti paccaññāsiṁ
  candidates:
  - abhisambuddho’ti paccaññāsiṁ
  - abhisambuddho paccaññāsiṁ (bj, sya-all, km)
  preferred: abhisambuddho’ti paccaññāsiṁ
  confidence: 0.9
  reason: bj、sya-all、km 異讀省略引語標記 ’ti，不改變語義。
- type: variant
  segment: sn56.11:10.3
  source_span: vimutti
  candidates:
  - 解脫 / 不動解脫 (vimutti)
  - 心解脫 (cetovimutti, bj, pts1ed)
  preferred: 解脫 / 不動解脫 (vimutti)
  confidence: 0.75
  reason: bj 與 pts1ed 異讀作 cetovimutti（心解脫），與底本 vimutti 範疇略有差異。
- type: grammatical
  segment: sn56.11:10.3
  source_span: akuppā me vimutti
  candidates:
  - 我有不動解脫
  - 我的解脫是不可動搖的（述語句）
  preferred: 我有不動解脫
  confidence: 0.75
  reason: akuppā 可解作修飾語或表語形容詞（「我的解脫不動」）；為遵守 lexicon canonical「不動解脫」，取領屬／與格「我有不動解脫」。
- type: variant
  segment: sn56.11:13.1
  source_span: tena layena
  candidates:
  - 保留 tena layena（於那頃刻）
  - 依異讀註記檢視諸本取捨 (etthantare pāṭho si, sya-all, km)
  preferred: 保留 tena layena（於那頃刻）
  confidence: 0.8
  reason: 底本標註 tena layena 見於 si、sya-all、km 等寫本，部分寫本或無此詞，屬同義時間副詞並列。
- type: lexical
  segment: sn56.11:14.2
  source_span: bho
  candidates:
  - 感嘆詞（啊）
  - 呼格（諸位／朋友）
  preferred: 感嘆詞（啊）
  confidence: 0.7
  reason: vata bho 連用於感興語中多表驚歎語氣，但 bho 本身亦可作為對聽眾或憍陳如的呼語。
new_terms:
- lemma: Saṁyutta Nikāya
  provisional_rendering: 相應部
  segment: sn56.11:0.1
  reason: 經典部類名稱，lexicon 尚未收錄。
- lemma: vagga
  provisional_rendering: 品
  segment: sn56.11:0.2
  reason: 經集分類單位「品」，lexicon 尚未收錄。
- lemma: sutta
  provisional_rendering: 經
  segment: sn56.11:0.3
  reason: 文體／經典名稱「經」，lexicon 尚未收錄。
- lemma: pothujjanika
  provisional_rendering: 凡夫的
  segment: sn56.11:2.3
  reason: 由技術詞 puthujjana（凡夫）派生之形容詞，lexicon 尚未收錄。
- lemma: anariya
  provisional_rendering: 非聖的
  segment: sn56.11:2.3
  reason: 與 ariya（聖）相對之否定詞，lexicon 尚未收錄。
- lemma: asesa
  provisional_rendering: 無餘
  segment: sn56.11:4.7
  reason: 常見於滅諦公式 asesavirāganirodha，lexicon 僅收 virāga 與 nirodha。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn56.11:11.1
  reason: 早期佛典指稱闡述／記說之術語，lexicon 尚未收錄。
- lemma: brahmaloka
  provisional_rendering: 梵天界
  segment: sn56.11:13.1
  reason: 宇宙論界域名稱，lexicon 僅收 Brahmā 與 brahmakāyikā devā。


========== 待審譯文：Layer C 文學譯文（run 20261128T130253Z_revise_gemini-4-hydrogen-high_r2） ==========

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
  text: 一時，世尊住波羅奈仙人住處鹿野苑。於彼處，告五比丘曰：
- segments:
  - sn56.11:2.1
  - sn56.11:2.2
  - sn56.11:2.3
  text: 「諸比丘！出家者不應行此二邊。何等為二？一者，於諸欲中耽著欲樂，下劣、粗俗，乃凡夫事，非聖、無益；二者，自苦之行，是苦、非聖、無益。
- segments:
  - sn56.11:2.4
  text: 諸比丘！不近此二邊，有如來所覺中道，生眼、生智，趣向寂靜、通達、正覺、涅槃。
- segments:
  - sn56.11:3.1
  - sn56.11:3.2
  - sn56.11:3.3
  - sn56.11:3.4
  text: 諸比丘！何等為如來所覺中道，生眼、生智，趣向寂靜、通達、正覺、涅槃？即是八支聖道，謂：正見、正思惟、正語、正業、正命、正精進、正念、正定。諸比丘！此即是如來所覺中道，生眼、生智，趣向寂靜、通達、正覺、涅槃。
- segments:
  - sn56.11:4.1
  - sn56.11:4.2
  text: 又，諸比丘！此是苦聖諦：生亦是苦，老亦是苦，病亦是苦，死亦是苦，怨憎會苦，愛別離苦，求不得亦苦；略而言之，五取蘊是苦。
- segments:
  - sn56.11:4.3
  - sn56.11:4.4
  - sn56.11:4.5
  text: 又，諸比丘！此是苦集聖諦：即此愛，能招後有，與喜貪俱，處處歡喜，謂欲愛、有愛、無有愛。
- segments:
  - sn56.11:4.6
  - sn56.11:4.7
  text: 又，諸比丘！此是苦滅聖諦：即於彼愛，無餘離貪而滅，捨、捨離、解脫、無著。
- segments:
  - sn56.11:4.8
  - sn56.11:4.9
  - sn56.11:4.10
  text: 又，諸比丘！此是苦滅道聖諦：即是八支聖道，謂：正見、〔正思惟、正語、正業、正命、正精進、正念、〕正定。
- segments:
  - sn56.11:5.1
  - sn56.11:5.2
  - sn56.11:5.3
  text: 諸比丘！我於『此是苦聖諦』，先未聞法中，生眼、生智、生慧、生明、生光。又，諸比丘！我於『此苦聖諦應遍知』，先〔未聞法中，生眼、生智、生慧、生明、生光〕。又，諸比丘！我於『此苦聖諦已遍知』，先未聞法中，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:6.1
  - sn56.11:6.2
  - sn56.11:6.3
  text: 諸比丘！我於『此是苦集聖諦』，先未聞法中，生眼、生智、生慧、生明、生光。又，諸比丘！我於『此苦集聖諦應斷』，先〔未聞法中，生眼、生智、生慧、生明、生光〕。又，諸比丘！我於『此苦集聖諦已斷』，先未聞法中，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:7.1
  - sn56.11:7.2
  - sn56.11:7.3
  text: 諸比丘！我於『此是苦滅聖諦』，先未聞法中，生眼、生智、生慧、生明、生光。又，諸比丘！我於『此苦滅聖諦應作證』，先〔未聞法中，生眼、生智、生慧、生明、生光〕。又，諸比丘！我於『此苦滅聖諦已作證』，先未聞法中，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:8.1
  - sn56.11:8.2
  - sn56.11:8.3
  text: 諸比丘！我於『此是苦滅道聖諦』，先未聞法中，生眼、生智、生慧、生明、生光。又，諸比丘！我於『此苦滅道聖諦應修』，先〔未聞法中，生眼、生智、生慧、生明、生光〕。又，諸比丘！我於『此苦滅道聖諦已修』，先未聞法中，生眼、生智、生慧、生明、生光。
- segments:
  - sn56.11:9.1
  text: 諸比丘！我於此四聖諦，如是三轉十二行相如實知見，猶未極清淨時，終不於諸天、魔、梵天世間，及沙門、婆羅門、天、人眾中，自稱『已覺無上正等覺』。
- segments:
  - sn56.11:10.1
  text: 諸比丘！我於此四聖諦，如是三轉十二行相如實知見，既已極清淨，乃於諸天、魔、梵天世間，及沙門、婆羅門、天、人眾中，自稱『已覺無上正等覺』。
- segments:
  - sn56.11:10.2
  - sn56.11:10.3
  text: 我復生智與見：『我有不動解脫，此是最後生，今無後有。』」
- segments:
  - sn56.11:10.4
  - sn56.11:10.5
  text: 世尊說是語。五比丘心悅，歡喜讚歎世尊所說。
- segments:
  - sn56.11:11.1
  - sn56.11:11.2
  text: 又，方演此解說時，尊者憍陳如遠塵離垢法眼生：「凡有生起，無不滅者。」
- segments:
  - sn56.11:12.1
  - sn56.11:12.2
  text: 又，世尊既轉法輪，地居天出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」
- segments:
  - sn56.11:12.3
  - sn56.11:12.4
  text: 聞地居天聲已，四大王天出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」
- segments:
  - sn56.11:12.5
  - sn56.11:12.6
  - sn56.11:12.7
  - sn56.11:12.8
  - sn56.11:12.9
  - sn56.11:12.10
  - sn56.11:12.11
  text: 聞四大王天聲已，三十三天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」聞三十三天聲已，〕夜摩天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」聞夜摩天聲已，〕兜率天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」聞兜率天聲已，〕化樂天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」聞化樂天聲已，〕他化自在天〔出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」聞他化自在天聲已，〕梵眾天出聲宣告：「世尊於波羅奈仙人住處鹿野苑，轉此無上法輪；非沙門、婆羅門、天、魔、梵天，乃至世間任何人所能逆轉。」
- segments:
  - sn56.11:13.1
  - sn56.11:13.2
  text: 如是，於彼剎那、頃刻、須臾，其聲上徹，至於梵天界。此十千世界震動、遍動、劇顫；有無量廣大光明現於世間，勝諸天威德。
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
  - sn56.11:4.3
  - sn56.11:4.4
  note: 「苦集」之「集」（samudaya）意為生起、由來；「愛」（taṇhā）指渴愛、執取之欲求，非愛情或慈愛。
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
  note: 「pubbe ananussutesu dhammesu」依 lexicon 正譯為「於先未聞法」，此處為避與「我於『……』」撞字，微調以處格後置詞「中」代前置「於」，作「先未聞法中」，詞義與成分不變。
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
  - sn56.11:2.1
  change: 將巴利被動結構「pabbajitena na sevitabbā」（不應由出家者奉行）轉為主動句「出家者不應行此二邊」。
  reason: 去除「由……所」翻譯腔；施事（出家者）、受事（二邊）與義務否定（不應）之命題關係完全未變。
- segments:
  - sn56.11:5.2
  - sn56.11:6.2
  - sn56.11:7.2
  - sn56.11:8.2
  change: 依 R1 調整 Layer C 之〔 〕展開邊界：由 Layer B 的「於先〔未聞法，眼生起……光〕生起」改為「先〔未聞法中，生眼、生智、生慧、生明、生光〕」。
  reason: 漢語採動詞中心句「生眼、生智……」時，對應底本句末動詞 udapādi 之「生」置於五名詞之前，故一併收入展開括號內，以與第一、三轉句式完全對齊；又將「於先」調為「先……中」，使底本 pubbe 對應「先」、…pe… 對應「未聞法中……」之邊界更為吻合，不增減任何語義成分。
- segments:
  - sn56.11:9.1
  - sn56.11:10.1
  change: 將「sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevamanussāya」之複合詞前綴 sa-（Layer B 作「包括……」）省去直譯字樣，作「諸天、魔、梵天世間，及沙門、婆羅門、天、人眾中」。
  reason: 依古典漢譯習慣去除逐字直譯「有」字造成之翻譯腔，所列諸天與眾生類別無一遺漏，依 lexicon 保留「梵天」全稱。
- segments:
  - sn56.11:11.2
  change: 將「yaṁ kiñci samudayadhammaṁ sabbaṁ taṁ nirodhadhammaṁ」意譯為「凡有生起，無不滅者」，未於正文保留「法」字。
  reason: 依 lexicon v0.2 對 samudayadhamma / nirodhadhamma 之授權，避免「集法／生起之性」並列或與前句「法眼」撞字，全稱量詞與生滅命題不變。
- segments:
  - sn56.11:12.2
  - sn56.11:12.4
  - sn56.11:12.5
  - sn56.11:12.6
  - sn56.11:12.7
  - sn56.11:12.8
  - sn56.11:12.9
  - sn56.11:12.11
  change: 將「bhagavatā ... pavattitaṁ appaṭivattiyaṁ ... kenaci vā lokasmin」改寫為主動與否定潛能句「世尊……轉此無上法輪；非……乃至世間任何人所能逆轉」。
  reason: 去除「已由……轉」「不可由……逆轉」之被動翻譯腔；施事、受事、完成態及「世間無人能使之逆轉」之命題完全不變。
- segments:
  - sn56.11:14.1
  change: 將同源賓語結構「imaṁ udānaṁ udānesi」簡為「歎曰」，省略名詞「感興語」。
  reason: 依 lexicon v0.2 建議以動詞處理，引出下文感興話語之事實與語氣不變。
review_responses:
- finding: 1.2「於彼，世尊告五比丘曰：」單用「於彼」且緊接重複「世尊」，略顯直譯腔
  action: fixed
  detail: 改為「於彼處，告五比丘曰：」，補出「處」字並承前句「世尊」省略重複主語，既保存 tatra 義又連貫自然。
- finding: 3.1、3.4「彼如來所覺中道」之「彼」字易被誤讀為修飾「如來」
  action: fixed
  detail: 依古典漢語習慣省去「彼」字，3.1 改為「何等為如來所覺中道」，3.4 改為「此即是如來所覺中道」，與 2.4 一致。
- finding: 5.1–8.3 三轉十二行相連用雙「於」字且「諸比丘」夾在第二、三轉中間，撞字且節奏略斷
  action: fixed
  detail: 全段維持單一句型並將呼語統一置首：第一轉作「諸比丘！我於『……』，先未聞法中，生眼、生智、生慧、生明、生光。」第二、三轉作「又，諸比丘！我於『……』，先……」，不用破折號並於 notes 說明「先未聞法中」之微調。
- finding: 9.1「方其我……」不合古典漢語用法，且 9.1、10.1 復出「爾時」詞意重疊
  action: fixed
  detail: 依對稱原則改寫為 9.1「諸比丘！我於此四聖諦，如是三轉十二行相如實知見，猶未極清淨時，終不……」、10.1「諸比丘！我於此四聖諦，如是三轉十二行相如實知見，既已極清淨，乃……」，去除「方其我」與冗餘「爾時」並維持前後嚴整呼應。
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
  pattern: 第一轉：諸比丘！我於『此是＜諦名＞』，先未聞法中，生眼、生智、生慧、生明、生光。第二轉：又，諸比丘！我於『＜諦名＞應＜行相＞』，先〔未聞法中，生眼、生智、生慧、生明、生光〕。第三轉：又，諸比丘！我於『＜諦名＞已＜行相＞』，先未聞法中，生眼、生智、生慧、生明、生光。
  rationale: 一、十二句統一採「（又，）諸比丘！我於『……』，先未聞法中，生眼、生智、生慧、生明、生光。」單一句型，將呼語「諸比丘」歸位句首，避免夾在句中打斷語氣；二、以「中」表處格作「先未聞法中」，解決「於『……』」與「於先未聞法」雙「於」撞字，亦使 5.2 等句「先〔未聞法中……〕」與底本 pubbe …pe… 邊界精確對齊；三、全段以「我」領起並用動詞中心句「生眼、生智、生慧、生明、生光」收束，不增譯「觀」「思」等動詞，也不用破折號，保留早期佛典樸素、程序性之推進節奏。
uncertainties:
- type: variant
  segment: sn56.11:0.3
  source_span: Dhammacakkappavattanasutta
  candidates:
  - 轉法輪經 (Dhammacakkappavattanasutta)
  - 如來所說經第一 (tathāgatena vutta 1)
  preferred: 轉法輪經 (Dhammacakkappavattanasutta)
  confidence: 0.9
  reason: 底本正讀作 Dhammacakkappavattanasutta，pts1ed 異讀作 tathāgatena vutta 1。
- type: variant
  segment: sn56.11:4.2
  source_span: pañcupādānakkhandhā
  candidates:
  - 五取蘊是苦 (pañcupādānakkhandhā)
  - 五取蘊也是苦 (pañcupādānakkhandhāpi)
  preferred: 五取蘊是苦 (pañcupādānakkhandhā)
  confidence: 0.85
  reason: pts1ed 與 mr 異讀作 pañcupādānakkhandhāpi，多出表示「亦」的 pi，不改變核心命題。
- type: variant
  segment: sn56.11:4.4
  source_span: ponobbhavikā / seyyathidaṁ
  candidates:
  - ponobbhavikā / seyyathidaṁ
  - ponobhavikā (bj) / seyyathīdaṁ (bj, sya-all, km, pts1ed)
  preferred: ponobbhavikā / seyyathidaṁ
  confidence: 0.95
  reason: 僅為寫本拼寫長短音差異，不影響語義。
- type: variant
  segment: sn56.11:9.1
  source_span: abhisambuddho’ti paccaññāsiṁ
  candidates:
  - abhisambuddho’ti paccaññāsiṁ
  - abhisambuddho paccaññāsiṁ (bj, sya-all, km)
  preferred: abhisambuddho’ti paccaññāsiṁ
  confidence: 0.9
  reason: bj、sya-all、km 異讀省略引語標記 ’ti，不改變語義。
- type: variant
  segment: sn56.11:10.3
  source_span: vimutti
  candidates:
  - 解脫 / 不動解脫 (vimutti)
  - 心解脫 (cetovimutti, bj, pts1ed)
  preferred: 解脫 / 不動解脫 (vimutti)
  confidence: 0.75
  reason: bj 與 pts1ed 異讀作 cetovimutti（心解脫），與底本 vimutti 範疇略有差異。
- type: grammatical
  segment: sn56.11:10.3
  source_span: akuppā me vimutti
  candidates:
  - 我有不動解脫
  - 我的解脫不可動搖（述語句）
  preferred: 我有不動解脫
  confidence: 0.75
  reason: akuppā 可解作修飾語或表語形容詞；為遵守 lexicon canonical「不動解脫」，取領屬／與格「我有不動解脫」。
- type: variant
  segment: sn56.11:13.1
  source_span: tena layena
  candidates:
  - 保留 tena layena（頃刻）
  - 依異讀註記檢視諸本取捨 (etthantare pāṭho si, sya-all, km)
  preferred: 保留 tena layena（頃刻）
  confidence: 0.8
  reason: 底本標註 tena layena 見於 si、sya-all、km 等寫本，部分寫本或無此詞，屬同義時間副詞並列。
- type: lexical
  segment: sn56.11:14.2
  source_span: bho
  candidates:
  - 感嘆語氣（哉）
  - 呼格（諸位／朋友）
  preferred: 感嘆語氣（哉）
  confidence: 0.7
  reason: vata bho 連用於感興語中多表驚歎語氣，但 bho 本身亦可作為對聽眾或憍陳如的呼語。
new_terms:
- lemma: Saṁyutta Nikāya
  provisional_rendering: 相應部
  segment: sn56.11:0.1
  reason: 經典部類名稱，lexicon 尚未收錄。
- lemma: vagga
  provisional_rendering: 品
  segment: sn56.11:0.2
  reason: 經集分類單位「品」，lexicon 尚未收錄。
- lemma: sutta
  provisional_rendering: 經
  segment: sn56.11:0.3
  reason: 文體／經典名稱「經」，lexicon 尚未收錄。
- lemma: pothujjanika
  provisional_rendering: 凡夫事
  segment: sn56.11:2.3
  reason: 由技術詞 puthujjana（凡夫）派生之形容詞，lexicon 尚未收錄（Layer B 暫譯「凡夫的」）。
- lemma: anariya
  provisional_rendering: 非聖
  segment: sn56.11:2.3
  reason: 與 ariya（聖）相對之否定詞，lexicon 尚未收錄。
- lemma: asesa
  provisional_rendering: 無餘
  segment: sn56.11:4.7
  reason: 常見於滅諦公式 asesavirāganirodha，lexicon 僅收 virāga 與 nirodha。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn56.11:11.1
  reason: 早期佛典指稱闡述／記說之術語，lexicon 尚未收錄。
- lemma: brahmaloka
  provisional_rendering: 梵天界
  segment: sn56.11:13.1
  reason: 宇宙論界域名稱，lexicon 僅收 Brahmā 與 brahmakāyikā devā。


請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具，不要讀寫檔案。
