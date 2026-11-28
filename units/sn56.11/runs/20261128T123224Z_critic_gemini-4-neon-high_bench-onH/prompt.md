# 角色：Critic Worker（獨立審查）

你是長安計畫的 Critic Worker。你沒有參與這份譯文的產生，你的工作是**找出問題**，不是替譯文辯護（spec §6.2）。

請逐段對照底本，審查待審譯文，依 spec §8 Quality Gates 檢查：

- **Fidelity**：漏掉或新增 proposition？polarity、condition、agent/patient、temporal relation 是否一致？
- **Doctrine**：是否引入後世術語或宗派義理？是否把註釋家的解釋混入正文？
- **Terminology**：是否遵守 lexicon？同篇是否前後一致？
- **Style**（只審 Layer C）：翻譯腔？為古雅而晦澀？過度四六化？失去直接性？讀起來是否自然可誦？
- **Peyyāla**：`…pe…` 是否依 rules R1 正確展開並標記？
- **Coverage**：是否涵蓋全部 segment？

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

目前版本：**rules v0.1**（基於 spec v0.1）

## R1 — Peyyāla（底本省略號 `…pe…`）

- `…pe…` 是底本編者對口傳公式的省略，不是原文沒有那些內容。
- **Layer B 與 Canonical Translation**：依同一經內最近的完整句式展開，展開的文字以〔 〕標出，
  並在該段的 `notes` 記下 `peyyala_expanded_from: <完整句式所在的 segment id>`。
- 若展開方式有歧義（例如無法確定省略的範圍），不得自行猜測，改留 structured uncertainty（spec §9）。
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


========== 術語表 lexicon ==========

# 長安 Central Lexicon（spec §5）
# status: provisional（暫定，試點後檢討）| adopted（coordinator 正式採用）| contested（待裁決）
# worker 不得自行修改本檔；新術語請列入輸出的 new_terms。
version: "0.1"
spec_version: "0.1"
updated: 2026-11-28

defaults:
  source_language: pli
  history:
    - {version: "0.1", date: 2026-11-28, by: coordinator, change: 初版建立}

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
      Layer C 須讓讀者看得出「了知」與名號的關聯，必要時以譯注說明。
    examples: [sn56.11:14.3]
    status: contested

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
    canonical: 現證覺悟
    variants: [證悟, 現正覺]
    semantic_notes: 如來親自徹底覺知。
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
    canonical: 證知
    variants: [勝智]
    forbidden: [神通]
    semantic_notes: >
      此處為「直接的、親證的了知」。在其他脈絡（六神通）才指超常能力，此處譯作「神通」屬誤譯。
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
    canonical: 正志
    variants: [正思惟]
    semantic_notes: >
      saṅkappa 為意向、意願（出離、無瞋、無害之志），不是一般的「思考」。
      「正思惟」雖最通行，但現代讀者易誤為「正確地思考」；依 spec §1.3（source 先於傳統）暫採「正志」。
    historical_notes: 中阿含多作「正志」，雜阿含多作「正思惟」。
    examples: [sn56.11:3.3]
    status: contested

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
      samudaya 為「生起、來源」。「集」是傳統譯名，但現代讀者不易理解；
      Layer C 可在首次出現處以句法帶出「苦所由起」之意，術語本身仍用「苦集」。
    examples: [sn56.11:4.3]
    status: contested

  - lemma: dukkhanirodha
    canonical: 苦滅
    examples: [sn56.11:4.6]
    status: provisional

  - lemma: dukkhanirodhagāminī paṭipadā
    canonical: 趣苦滅道
    variants: [導向苦滅之道, 苦滅道跡]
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
    canonical: 與不愛者會合
    variants: [怨憎會]
    semantic_notes: 原文是「不喜愛的」，不是「怨恨、憎惡的」；傳統譯名「怨憎會」語氣加重。
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: piyehi vippayoga
    canonical: 與所愛者別離
    variants: [愛別離]
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: yampicchaṁ na labhati
    canonical: 所求不得
    variants: [求不得]
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: pañcupādānakkhandha
    canonical: 五取蘊
    examples: [sn56.11:4.2]
    status: provisional

  - lemma: taṇhā
    canonical: 渴愛
    variants: [愛]
    semantic_notes: 單字「愛」在現代中文多指正面情感，易誤讀；採「渴愛」。
    examples: [sn56.11:4.4]
    status: provisional

  - lemma: ponobbhavika
    canonical: 招致再有
    variants: [導致後有]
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
    canonical: 無執著
    variants: [無所依著]
    examples: [sn56.11:4.7]
    status: provisional

  # ── 三轉十二行相 ──────────────────────────────
  - lemma: pubbe ananussutesu dhammesu
    canonical: 於先前未曾聽聞之法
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
    canonical: 再有
    variants: [後有]
    examples: [sn56.11:10.3]
    status: provisional

  # ── 法眼與法輪 ────────────────────────────────
  - lemma: virajaṁ vītamalaṁ dhammacakkhu
    canonical: 遠塵離垢的法眼
    variants: [遠塵離垢法眼]
    examples: [sn56.11:11.1]
    status: provisional

  - lemma: samudayadhamma / nirodhadhamma
    canonical: 集法 / 滅法
    variants: [有生起之性 / 有滅去之性]
    semantic_notes: 「凡是會生起的，都會滅去」。Layer C 須讓此義一讀即明。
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
    semantic_notes: 有感而發的話。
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


========== 參考：Layer B 語義基線（run 20261128T121640Z_literal_gemini-4-neon-high_bench） ==========

segments:
- id: sn56.11:0.1
  text: 相應部 56.11
- id: sn56.11:0.2
  text: 2. 轉法輪品
- id: sn56.11:0.3
  text: 轉法輪經
  notes: pts1ed 異讀作 tathāgatena vutta 1（如來所說 1）。
- id: sn56.11:1.1
  text: 一時，世尊住於波羅奈的仙人住處鹿野苑。
  notes: 底本無「如是我聞」，不依平行經 sa379 補入。
- id: sn56.11:1.2
  text: 在那裡，世尊對五比丘說：
- id: sn56.11:2.1
  text: 「諸比丘，有這二邊，是出家者不應從事的。
  notes: pabbajitena 為工具格施事者，配合被動義務分詞 na sevitabbā（不應從事／親近）。此段起至 10.3 為世尊直接引語。
- id: sn56.11:2.2
  text: 是哪二邊？
- id: sn56.11:2.3
  text: 一是於諸欲中耽著欲樂，這是低劣的、粗俗的、凡夫的、非聖的、無益的；二是自苦之行，這是苦的、非聖的、無益的。
  notes: 保留底本 kāmesu（於諸欲中）之複數處格；kāmasukhallikānuyoga 依 lexicon 譯「耽著欲樂」，attakilamathānuyoga 譯「自苦之行」，dukkha 譯「苦」，anatthasaṁhita 譯「無益」。
- id: sn56.11:2.4
  text: 諸比丘，不趨近這二邊，由如來現證覺悟的中道，能生眼、生智，導向寂靜、證知、正覺、涅槃。
  notes: tathāgatena abhisambuddhā 保留工具格施事者「由如來」及 lexicon canonical「現證覺悟」；anupagamma（不趨近）之主語可解為如來或中道，已列入 uncertainties。
- id: sn56.11:3.1
  text: 諸比丘，而那由如來現證覺悟、能生眼、生智，導向寂靜、證知、正覺、涅槃的中道是什麼？
- id: sn56.11:3.2
  text: 正是這八支聖道，亦即：
- id: sn56.11:3.3
  text: 正見、正志、正語、正業、正命、正精進、正念、正定。
  notes: 'sammāsaṅkappa 依 lexicon canonical 譯「正志」（status: contested）。'
- id: sn56.11:3.4
  text: 諸比丘，這正是那由如來現證覺悟、能生眼、生智，導向寂靜、證知、正覺、涅槃的中道。
- id: sn56.11:4.1
  text: 又，諸比丘，這是苦聖諦：
- id: sn56.11:4.2
  text: 生也是苦，老也是苦，病也是苦，死也是苦，與不愛者會合是苦，與所愛者別離是苦，凡所求不得、那也是苦；簡言之，五取蘊是苦。
  notes: 保留各語詞 -pi（也）之有無；pts1ed、mr 於 pañcupādānakkhandhā 有異讀 pañcupādānakkhandhāpi（五取蘊也是苦）。
- id: sn56.11:4.3
  text: 又，諸比丘，這是苦集聖諦：
  notes: 'dukkhasamudaya 依 lexicon canonical 譯「苦集」（status: contested）。'
- id: sn56.11:4.4
  text: 即是這種招致再有、與喜貪俱、處處歡喜的渴愛，亦即：
  notes: ponobbhavikā / ponobhavikā 與 seyyathidaṁ / seyyathīdaṁ 為拼寫異讀，不影響語義。
- id: sn56.11:4.5
  text: 欲愛、有愛、無有愛。
- id: sn56.11:4.6
  text: 又，諸比丘，這是苦滅聖諦：
- id: sn56.11:4.7
  text: 即是對那同一渴愛的無餘離貪與滅、捨、捨離、解脫、無執著。
  notes: tassāyeva（tassā eva）強調「那同一（渴愛）」；asesavirāganirodha 複合詞結構已列入 uncertainties。
- id: sn56.11:4.8
  text: 又，諸比丘，這是趣苦滅道聖諦：
- id: sn56.11:4.9
  text: 正是這八支聖道，亦即：
- id: sn56.11:4.10
  text: 正見、〔正志、正語、正業、正命、正精進、正念、〕正定。
  notes: 'peyyala_expanded_from: sn56.11:3.3'
- id: sn56.11:5.1
  text: 諸比丘，關於『這是苦聖諦』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
  notes: 顯式保留與格／屬格 me（對我而言）及五次重複之動詞 udapādi（生起）；依 lexicon 保留「眼、智、慧、明、光」五項順序。
- id: sn56.11:5.2
  text: 諸比丘，關於『又，這苦聖諦應遍知』，對我而言，於先前〔未曾聽聞之法，眼生起，智生起，慧生起，明生起，光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:5.1'
- id: sn56.11:5.3
  text: 諸比丘，關於『又，這苦聖諦已遍知』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:6.1
  text: 諸比丘，關於『這是苦集聖諦』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:6.2
  text: 諸比丘，關於『又，這苦集聖諦應斷』，對我而言，於先前〔未曾聽聞之法，眼生起，智生起，慧生起，明生起，光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:6.1'
- id: sn56.11:6.3
  text: 諸比丘，關於『又，這苦集聖諦已斷』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:7.1
  text: 諸比丘，關於『這是苦滅聖諦』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:7.2
  text: 諸比丘，關於『又，這苦滅聖諦應作證』，對我而言，於先前〔未曾聽聞之法，眼生起，智生起，慧生起，明生起，光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:7.1'
- id: sn56.11:7.3
  text: 諸比丘，關於『又，這苦滅聖諦已作證』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:8.1
  text: 諸比丘，關於『這是趣苦滅道聖諦』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:8.2
  text: 諸比丘，關於『又，這趣苦滅道聖諦應修』，對我而言，於先前〔未曾聽聞之法，眼生起，智生起，慧生起，明生起，光〕生起。
  notes: 'peyyala_expanded_from: sn56.11:8.1'
- id: sn56.11:8.3
  text: 諸比丘，關於『又，這趣苦滅道聖諦已修』，對我而言，於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。
- id: sn56.11:9.1
  text: 諸比丘，只要我對這四聖諦如是三轉十二行相的如實知見尚未完全清淨，諸比丘，在那期間，我就未曾在包含諸天、魔、梵天的世間中，以及在包含沙門、婆羅門、諸天與人的眾生之中，宣稱『我已現證覺悟無上正等覺』。
  notes: 保留 yāvakīvañca ... neva tāva 之條件時間關聯與雙重否定；bj、sya-all、km 無引語標記 ti，已列入 uncertainties。
- id: sn56.11:10.1
  text: 但諸比丘，當我對這四聖諦如是三轉十二行相的如實知見已完全清淨之時，諸比丘，那時我就在包含諸天、魔、梵天的世間中，以及在包含沙門、婆羅門、諸天與人的眾生之中，宣稱『我已現證覺悟無上正等覺』。
- id: sn56.11:10.2
  text: 又，對我而言，智與見生起了：
  notes: 原文 ñāṇañca pana me dassanaṁ 將 ñāṇa（智）與 dassana（見）分置，故逐詞譯作「智與見」。
- id: sn56.11:10.3
  text: 『我的是不動解脫，這是最後生，如今沒有再有。』」
  notes: akuppā me vimutti 字面為「我的解脫不可動搖」，依 lexicon canonical 採「不動解脫」；bj、pts1ed 異讀作 cetovimutti（心解脫），已列入 uncertainties。此處結束 2.1 開啟之世尊直接引語。
- id: sn56.11:10.4
  text: 世尊說了這些話。
- id: sn56.11:10.5
  text: 心喜的五比丘歡喜讚許世尊所說。
  notes: 句末 ti 為誦本段落結尾標記，非引語標記。
- id: sn56.11:11.1
  text: 又，當這篇解說正在被宣說之時，於尊者憍陳如，遠塵離垢的法眼生起了：
  notes: imasmiñca pana veyyākaraṇasmiṁ bhaññamāne 為獨立處格（正在被宣說之時）。平行經 sa379 另含「及八萬諸天」，不譯入，已列入 uncertainties。
- id: sn56.11:11.2
  text: 「凡任何為集法者，那一切皆為滅法。」
  notes: 依 lexicon canonical 譯「集法」「滅法」（語義即具生起之性者皆具滅去之性）。
- id: sn56.11:12.1
  text: 又，當法輪已由世尊所轉之時，地居天發聲宣告：
  notes: pavattite ca pana bhagavatā dhammacakke 為獨立處格，保留施事者 bhagavatā（由世尊）及被動過去分詞 pavattite（已……所轉）。
- id: sn56.11:12.2
  text: 「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」
- id: sn56.11:12.3
  text: 聽聞地居天的聲音之後，四大王天發聲宣告：
- id: sn56.11:12.4
  text: 「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」
- id: sn56.11:12.5
  text: 聽聞四大王天的聲音之後，三十三天〔發聲宣告：「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4。本段末之 …pe… 亦涵蓋銜接至 12.6 之「聽聞三十三天的聲音之後」，為維持各段語法完整，該句置於 12.6 句首標出。'
- id: sn56.11:12.6
  text: 〔聽聞三十三天的聲音之後，〕夜摩天〔發聲宣告：「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4。句首展開自 12.5 末之 …pe…；段末 …pe… 銜接至 12.7 之句首。'
- id: sn56.11:12.7
  text: 〔聽聞夜摩天的聲音之後，〕兜率天〔發聲宣告：「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4。句首展開自 12.6 末之 …pe…；段末 …pe… 銜接至 12.8 之句首。'
- id: sn56.11:12.8
  text: 〔聽聞兜率天的聲音之後，〕化樂天〔發聲宣告：「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4。句首展開自 12.7 末之 …pe…；段末 …pe… 銜接至 12.9 之句首。'
- id: sn56.11:12.9
  text: 〔聽聞化樂天的聲音之後，〕他化自在天〔發聲宣告：「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」〕
  notes: 'peyyala_expanded_from: sn56.11:12.3, sn56.11:12.4。句首展開自 12.8 末之 …pe…；段末 …pe… 銜接至 12.10 之句首。'
- id: sn56.11:12.10
  text: 〔聽聞他化自在天的聲音之後，〕梵眾天發聲宣告：
  notes: 'peyyala_expanded_from: sn56.11:12.3。句首係自 12.9 末之 …pe… 展開。'
- id: sn56.11:12.11
  text: 「這無上法輪已由世尊於波羅奈的仙人住處鹿野苑所轉，是沙門、或婆羅門、或天、或魔、或梵天、或世間中任何人都不可逆轉的。」
- id: sn56.11:13.1
  text: 就這樣，在那一剎那、那一瞬、那一須臾，聲音上升傳達直到梵天界。
  notes: tena layena 存在寫本異讀，已列入 uncertainties。
- id: sn56.11:13.2
  text: 而且這十千世界震動、劇烈震動、強烈搖動；並且無量、廣大的光明在世間顯現，超越諸天的天之威德。
  notes: 保留三組遞進動詞 saṅkampi / sampakampi / sampavedhi；句末 ti 為誦本段落結尾標記。
- id: sn56.11:14.1
  text: 那時，世尊發出這句感興語：
- id: sn56.11:14.2
  text: 「啊，憍陳如確實已了知！啊，憍陳如確實已了知！」
  notes: 原文 aññāsi 無受詞，不依平行經 sa379 補入「法」。
- id: sn56.11:14.3
  text: 因此，尊者憍陳如的這個名字就成了「阿若憍陳如」。
  notes: 'Aññāsikoṇḍañña 依 lexicon canonical 譯「阿若憍陳如」（status: contested），其語源為 aññāsi（已了知）＋Koṇḍañña（憍陳如），承接 14.2；句末 ti 為經文結尾標記。'
- id: sn56.11:14.4
  text: 第一。
  notes: 標示本經為品中第一經。
uncertainties:
- type: variant
  segment: sn56.11:0.3
  source_span: Dhammacakkappavattanasutta
  candidates:
  - 轉法輪經（Dhammacakkappavattanasutta）
  - 如來所說 1（tathāgatena vutta 1）
  preferred: 轉法輪經（Dhammacakkappavattanasutta）
  confidence: 0.9
  reason: pts1ed 作 tathāgatena vutta 1；主底本與多數版本及平行經 sa379 經題皆作「轉法輪經」。
- type: parallel
  segment: sn56.11:2.1
  source_span: Dveme, bhikkhave, antā pabbajitena na sevitabbā.
  candidates:
  - 依巴利底本完整翻譯二邊、中道與四聖諦定義（2.1–4.10）
  - 依雜阿含 379 結構直接進入三轉十二行相
  preferred: 依巴利底本完整翻譯二邊、中道與四聖諦定義（2.1–4.10）
  confidence: 0.95
  reason: 平行經 sa379 缺二邊與中道（2.1–3.4）及四聖諦詳釋（4.1–4.10）；依 spec §1.3 以當前巴利底本為準，僅記錄結構差異。
- type: lexical
  segment: sn56.11:2.3
  source_span: gammo
  candidates:
  - 粗俗的
  - 村俗的
  - 世俗的
  preferred: 粗俗的
  confidence: 0.75
  reason: gamma 字面為「屬於村落的」，引申指粗鄙、庸俗、低俗，緊接 hīno（低劣的）並與 pothujjaniko（凡夫的）並列。
- type: grammatical
  segment: sn56.11:2.4
  source_span: Ete kho, bhikkhave, ubho ante anupagamma majjhimā paṭipadā tathāgatena abhisambuddhā ... saṁvattati
  candidates:
  - 不趨近這二邊，由如來現證覺悟的中道，導向……（anupagamma 與 abhisambuddhā 施事者皆為如來，整體作主語修飾）
  - 如來不趨近這二邊而現證覺悟中道；它導向……（abhisambuddhā 作獨立謂語）
  preferred: 不趨近這二邊，由如來現證覺悟的中道，導向……（anupagamma 與 abhisambuddhā 施事者皆為如來，整體作主語修飾）
  confidence: 0.75
  reason: 對照 3.1 與 3.4 同句式，全句僅有一個定動詞 saṁvattati，故以 abhisambuddhā 為修飾 majjhimā paṭipadā 之分詞較一致，但 anupagamma 之邏輯主語仍可解為如來或中道。
- type: variant
  segment: sn56.11:4.2
  source_span: pañcupādānakkhandhā
  candidates:
  - 五取蘊是苦（pañcupādānakkhandhā）
  - 五取蘊也是苦（pañcupādānakkhandhāpi）
  preferred: 五取蘊是苦（pañcupādānakkhandhā）
  confidence: 0.85
  reason: pts1ed、mr 多一接尾詞 -pi（也）；主底本無 -pi，與前面 saṅkhittena（簡言之）作總結之語氣相合。
- type: grammatical
  segment: sn56.11:4.7
  source_span: asesavirāganirodho
  candidates:
  - 無餘離貪與滅（並列複合詞）
  - 因無餘離貪而滅（依主複合詞）
  preferred: 無餘離貪與滅（並列複合詞）
  confidence: 0.7
  reason: virāga 與 nirodha 在複合詞中既可解為並列關係（離貪與滅），亦可解為因果／限定關係（離貪之滅）；採並列較不預設額外因果解讀。
- type: variant
  segment: sn56.11:9.1
  source_span: abhisambuddho’ti paccaññāsiṁ
  candidates:
  - 宣稱『我已現證覺悟無上正等覺』（有 ti）
  - 宣稱已現證覺悟無上正等覺（無 ti，bj、sya-all、km）
  preferred: 宣稱『我已現證覺悟無上正等覺』（有 ti）
  confidence: 0.9
  reason: bj、sya-all、km 省略引語標記 ti，僅為直接引語與間接述補之差別，語義一致；依主底本保留引語結構。
- type: variant
  segment: sn56.11:10.3
  source_span: vimutti
  candidates:
  - 不動解脫（vimutti）
  - 不動心解脫（cetovimutti，bj、pts1ed）
  preferred: 不動解脫（vimutti）
  confidence: 0.8
  reason: bj、pts1ed 作 cetovimutti（心解脫），為具義理差別之重要異讀；依主底本與 lexicon 條目 akuppā vimutti 暫採「不動解脫」。
- type: parallel
  segment: sn56.11:11.1
  source_span: āyasmato koṇḍaññassa virajaṁ vītamalaṁ dhammacakkhuṁ udapādi
  candidates:
  - 僅記尊者憍陳如生起法眼（SN 56.11）
  - 含尊者憍陳如及八萬諸天得法眼淨（SA 379）
  preferred: 僅記尊者憍陳如生起法眼（SN 56.11）
  confidence: 0.95
  reason: sa379:12.1 另記「及八萬諸天」且將世尊與憍陳如問答置於諸天傳唱之前；依 spec §1.3 嚴守巴利底本，記錄平行經差異。
- type: parallel
  segment: sn56.11:12.2
  source_span: appaṭivattiyaṁ
  candidates:
  - 不可逆轉的（appaṭivattiyaṁ）
  - 所未曾轉（SA 379 平行讀法）
  preferred: 不可逆轉的（appaṭivattiyaṁ）
  confidence: 0.95
  reason: sa379:18.3 作「所未曾轉」，且多出「多所饒益……減損阿修羅眾」及 sa379:19.1 之「虛空神天」；依巴利底本與 lexicon 譯「不可逆轉」。
- type: variant
  segment: sn56.11:13.1
  source_span: tena layena
  candidates:
  - 保留「那一瞬」（tena layena，見於 si、sya-all、km 及主底本）
  - 不含 tena layena（僅保留 tena khaṇena tena muhuttena）
  preferred: 保留「那一瞬」（tena layena，見於 si、sya-all、km 及主底本）
  confidence: 0.8
  reason: 異讀註明 tena layena 見於錫蘭、泰、柬諸本；此外 laya（或作 lava）表極短時間單位，譯作「瞬」或「刻」亦有詞彙微差。
- type: lexical
  segment: sn56.11:13.2
  source_span: devānubhāvaṁ
  candidates:
  - 天之威德
  - 天之威力
  - 天之威光
  preferred: 天之威德
  confidence: 0.7
  reason: anubhāva 兼有威力、威勢、威光之義，此處與 obhāsa（光明）對舉；「威德」較能涵蓋威勢與莊嚴光彩而不窄化原義。
new_terms:
- lemma: Saṁyutta Nikāya
  provisional_rendering: 相應部
  segment: sn56.11:0.1
  reason: 部派藏經集名，lexicon 未收。
- lemma: vagga
  provisional_rendering: 品
  segment: sn56.11:0.2
  reason: 經藏分品術語，lexicon 未收。
- lemma: sutta
  provisional_rendering: 經
  segment: sn56.11:0.3
  reason: 經典體裁名稱，lexicon 未收。
- lemma: kāma
  provisional_rendering: 欲
  segment: sn56.11:2.3
  reason: lexicon 僅收複合詞 kāmasukhallikānuyoga 與 kāmataṇhā，未收獨立詞 kāma。
- lemma: pothujjanika
  provisional_rendering: 凡夫的
  segment: sn56.11:2.3
  reason: 由核心術語 puthujjana（凡夫）派生之形容詞，lexicon 未收。
- lemma: anariya
  provisional_rendering: 非聖
  segment: sn56.11:2.3
  reason: ariya（聖）之否定詞，lexicon 未單獨收錄 ariya 或 anariya。
- lemma: deva
  provisional_rendering: 天
  segment: sn56.11:9.1
  reason: lexicon 僅收各天界專名（如地居天、四大王天等），未收泛稱 deva。
- lemma: loka
  provisional_rendering: 世間
  segment: sn56.11:9.1
  reason: 重要宇宙論與教理詞彙，lexicon 未收。
- lemma: pajā
  provisional_rendering: 眾生
  segment: sn56.11:9.1
  reason: 固定公式 sassamaṇabrāhmaṇiyā pajāya 中的術語，lexicon 未收。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn56.11:11.1
  reason: 指教義解說／記說（亦屬九分教之一），lexicon 未收。
- lemma: brahmaloka
  provisional_rendering: 梵天界
  segment: sn56.11:13.1
  reason: lexicon 僅收 Brahmā（梵天）與 brahmakāyikā devā（梵眾天），未收 brahmaloka。
- lemma: devānubhāva
  provisional_rendering: 天之威德
  segment: sn56.11:13.2
  reason: 指諸天之威力／威光，lexicon 未收。


========== 待審譯文：Layer C 文學譯文（run 20261128T122134Z_literary_gemini-4-hydrogen-high_bench） ==========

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
  text: 一時，世尊住波羅奈之仙人住處鹿野苑。於彼處，世尊告五比丘：
- segments:
  - sn56.11:2.1
  - sn56.11:2.2
  - sn56.11:2.3
  text: 「諸比丘，有此二邊，出家者所不應親近。何者為二？一者，於諸欲中耽著欲樂，此乃低劣、粗俗、凡夫所有、非聖、無益；二者，自苦之行，此乃苦、非聖、無益。
- segments:
  - sn56.11:2.4
  text: 諸比丘，不趨此二邊，如來所現證覺悟之中道，能生眼、生智，導向寂靜、證知、正覺、涅槃。
- segments:
  - sn56.11:3.1
  - sn56.11:3.2
  - sn56.11:3.3
  - sn56.11:3.4
  text: 諸比丘，何者為彼如來所現證覺悟、能生眼、生智，導向寂靜、證知、正覺、涅槃之中道？即此八支聖道，所謂：正見、正志、正語、正業、正命、正精進、正念、正定。諸比丘，此即彼如來所現證覺悟、能生眼、生智，導向寂靜、證知、正覺、涅槃之中道。
- segments:
  - sn56.11:4.1
  - sn56.11:4.2
  text: 復次，諸比丘，此是苦聖諦：生亦苦，老亦苦，病亦苦，死亦苦，與不愛者會合是苦，與所愛者別離是苦，所求不得亦是苦；略而言之，五取蘊是苦。
- segments:
  - sn56.11:4.3
  - sn56.11:4.4
  - sn56.11:4.5
  text: 復次，諸比丘，此是苦集聖諦——苦所由起者，即此招致再有、與喜貪俱、處處歡喜之渴愛，所謂：欲愛、有愛、無有愛。
- segments:
  - sn56.11:4.6
  - sn56.11:4.7
  text: 復次，諸比丘，此是苦滅聖諦：即此同一渴愛之無餘離貪與滅、捨、捨離、解脫、無執著。
- segments:
  - sn56.11:4.8
  - sn56.11:4.9
  - sn56.11:4.10
  text: 復次，諸比丘，此是趣苦滅道聖諦：即此八支聖道，所謂：正見、〔正志、正語、正業、正命、正精進、正念、〕正定。
- segments:
  - sn56.11:5.1
  - sn56.11:5.2
  - sn56.11:5.3
  text: 『此是苦聖諦』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。『又，此苦聖諦應遍知』者，諸比丘，我於先前〔未曾聽聞之法，眼生，智生，慧生，明生，光〕生。『又，此苦聖諦已遍知』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。
- segments:
  - sn56.11:6.1
  - sn56.11:6.2
  - sn56.11:6.3
  text: 『此是苦集聖諦』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。『又，此苦集聖諦應斷』者，諸比丘，我於先前〔未曾聽聞之法，眼生，智生，慧生，明生，光〕生。『又，此苦集聖諦已斷』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。
- segments:
  - sn56.11:7.1
  - sn56.11:7.2
  - sn56.11:7.3
  text: 『此是苦滅聖諦』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。『又，此苦滅聖諦應作證』者，諸比丘，我於先前〔未曾聽聞之法，眼生，智生，慧生，明生，光〕生。『又，此苦滅聖諦已作證』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。
- segments:
  - sn56.11:8.1
  - sn56.11:8.2
  - sn56.11:8.3
  text: 『此是趣苦滅道聖諦』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。『又，此趣苦滅道聖諦應修』者，諸比丘，我於先前〔未曾聽聞之法，眼生，智生，慧生，明生，光〕生。『又，此趣苦滅道聖諦已修』者，諸比丘，我於先前未曾聽聞之法，眼生，智生，慧生，明生，光生。
- segments:
  - sn56.11:9.1
  text: 諸比丘，只要我於此四聖諦如是三轉十二行相之如實知見猶未完全清淨，諸比丘，其間我即未嘗於包含諸天、魔、梵天之世間，及包含沙門、婆羅門、諸天與人之眾生中，宣稱：『我已現證覺悟無上正等覺。』
- segments:
  - sn56.11:10.1
  - sn56.11:10.2
  - sn56.11:10.3
  text: 諸比丘，及至我於此四聖諦如是三轉十二行相之如實知見已完全清淨，諸比丘，爾時我乃於包含諸天、魔、梵天之世間，及包含沙門、婆羅門、諸天與人之眾生中，宣稱：『我已現證覺悟無上正等覺。』又，智與見於我生起：『我有不動解脫，此是最後生，如今無再有。』」
- segments:
  - sn56.11:10.4
  - sn56.11:10.5
  text: 世尊說此語。五比丘心喜，歡喜讚許世尊所說。
- segments:
  - sn56.11:11.1
  - sn56.11:11.2
  text: 又，方宣說此解說之際，尊者憍陳如生起遠塵離垢的法眼：「凡有生起之集法，一切皆是滅去之滅法。」
- segments:
  - sn56.11:12.1
  - sn56.11:12.2
  text: 又，世尊既轉法輪，地居天發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」
- segments:
  - sn56.11:12.3
  - sn56.11:12.4
  text: 聞地居天聲已，四大王天發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」
- segments:
  - sn56.11:12.5
  text: 聞四大王天聲已，三十三天〔發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」〕
- segments:
  - sn56.11:12.6
  text: 〔聞三十三天聲已，〕夜摩天〔發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」〕
- segments:
  - sn56.11:12.7
  text: 〔聞夜摩天聲已，〕兜率天〔發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」〕
- segments:
  - sn56.11:12.8
  text: 〔聞兜率天聲已，〕化樂天〔發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」〕
- segments:
  - sn56.11:12.9
  text: 〔聞化樂天聲已，〕他化自在天〔發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」〕
- segments:
  - sn56.11:12.10
  - sn56.11:12.11
  text: 〔聞他化自在天聲已，〕梵眾天發聲宣告：「此無上法輪，已由世尊於波羅奈之仙人住處鹿野苑所轉，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」
- segments:
  - sn56.11:13.1
  - sn56.11:13.2
  text: 如是，於彼剎那、彼瞬、彼須臾間，其聲上達梵天界；且此十千世界震動、劇烈震動、強烈搖動，復有無量廣大光明顯現世間，超越諸天之天威德。
- segments:
  - sn56.11:14.1
  - sn56.11:14.2
  - sn56.11:14.3
  text: 爾時，世尊發此感興語：「誠哉！憍陳如已了知！誠哉！憍陳如已了知！」以此，尊者憍陳如遂得名「阿若憍陳如」（譯注：「阿若」即「已了知」）。
- segments:
  - sn56.11:14.4
  text: 第一。
deviations:
- segments:
  - sn56.11:4.3
  - sn56.11:4.4
  change: 於「苦集聖諦」首次出現處以句法帶出「苦所由起者」
  reason: 依 lexicon 條目 dukkhasamudaya 之 semantic_notes 指示，在不新增主張的前提下顯明「集」（samudaya）即「苦之生起來源」之本義，便於現代讀者一讀即明。
- segments:
  - sn56.11:11.2
  change: 將「集法」「滅法」譯作「生起之集法」「滅去之滅法」
  reason: 依 lexicon 條目 samudayadhamma / nirodhadhamma 之 semantic_notes 指示，在保留 canonical 術語同時於語內顯明「凡會生起者皆會滅去」之義，不增加額外命題。
- segments:
  - sn56.11:14.3
  change: 於「阿若憍陳如」後附加括號譯注「（譯注：「阿若」即「已了知」）」
  reason: 依 lexicon 條目 Aññāsikoṇḍañña 之 semantic_notes 指示，以明確標記之譯注揭示 14.2「已了知」與 14.3 名號「阿若憍陳如」之語源關聯，不混入經文正說。
uncertainties:
- type: variant
  segment: sn56.11:0.3
  source_span: Dhammacakkappavattanasutta
  candidates:
  - 轉法輪經（Dhammacakkappavattanasutta）
  - 如來所說 1（tathāgatena vutta 1）
  preferred: 轉法輪經（Dhammacakkappavattanasutta）
  confidence: 0.9
  reason: pts1ed 作 tathāgatena vutta 1；主底本與多數版本及平行經 sa379 經題皆作「轉法輪經」。
- type: parallel
  segment: sn56.11:2.1
  source_span: Dveme, bhikkhave, antā pabbajitena na sevitabbā.
  candidates:
  - 依巴利底本完整翻譯二邊、中道與四聖諦定義（2.1–4.10）
  - 依雜阿含 379 結構直接進入三轉十二行相
  preferred: 依巴利底本完整翻譯二邊、中道與四聖諦定義（2.1–4.10）
  confidence: 0.95
  reason: 平行經 sa379 缺二邊與中道（2.1–3.4）及四聖諦詳釋（4.1–4.10）；依 spec §1.3 以當前巴利底本為準，僅記錄結構差異。
- type: lexical
  segment: sn56.11:2.3
  source_span: gammo
  candidates:
  - 粗俗的
  - 村俗的
  - 世俗的
  preferred: 粗俗的
  confidence: 0.75
  reason: gamma 字面為「屬於村落的」，引申指粗鄙、庸俗、低俗，緊接 hīno（低劣的）並與 pothujjaniko（凡夫的）並列。
- type: grammatical
  segment: sn56.11:2.4
  source_span: Ete kho, bhikkhave, ubho ante anupagamma majjhimā paṭipadā tathāgatena abhisambuddhā ... saṁvattati
  candidates:
  - 不趨近這二邊，由如來現證覺悟的中道，導向……（anupagamma 與 abhisambuddhā 施事者皆為如來，整體作主語修飾）
  - 如來不趨近這二邊而現證覺悟中道；它導向……（abhisambuddhā 作獨立謂語）
  preferred: 不趨近這二邊，由如來現證覺悟的中道，導向……（anupagamma 與 abhisambuddhā 施事者皆為如來，整體作主語修飾）
  confidence: 0.75
  reason: 對照 3.1 與 3.4 同句式，全句僅有一個定動詞 saṁvattati，故以 abhisambuddhā 為修飾 majjhimā paṭipadā 之分詞較一致，但 anupagamma 之邏輯主語仍可解為如來或中道。
- type: variant
  segment: sn56.11:4.2
  source_span: pañcupādānakkhandhā
  candidates:
  - 五取蘊是苦（pañcupādānakkhandhā）
  - 五取蘊也是苦（pañcupādānakkhandhāpi）
  preferred: 五取蘊是苦（pañcupādānakkhandhā）
  confidence: 0.85
  reason: pts1ed、mr 多一接尾詞 -pi（也）；主底本無 -pi，與前面 saṅkhittena（簡言之）作總結之語氣相合。
- type: grammatical
  segment: sn56.11:4.7
  source_span: asesavirāganirodho
  candidates:
  - 無餘離貪與滅（並列複合詞）
  - 因無餘離貪而滅（依主複合詞）
  preferred: 無餘離貪與滅（並列複合詞）
  confidence: 0.7
  reason: virāga 與 nirodha 在複合詞中既可解為並列關係（離貪與滅），亦可解為因果／限定關係（離貪之滅）；採並列較不預設額外因果解讀。
- type: variant
  segment: sn56.11:9.1
  source_span: abhisambuddho’ti paccaññāsiṁ
  candidates:
  - 宣稱『我已現證覺悟無上正等覺』（有 ti）
  - 宣稱已現證覺悟無上正等覺（無 ti，bj、sya-all、km）
  preferred: 宣稱『我已現證覺悟無上正等覺』（有 ti）
  confidence: 0.9
  reason: bj、sya-all、km 省略引語標記 ti，僅為直接引語與間接述補之差別，語義一致；依主底本保留引語結構。
- type: variant
  segment: sn56.11:10.3
  source_span: vimutti
  candidates:
  - 不動解脫（vimutti）
  - 不動心解脫（cetovimutti，bj、pts1ed）
  preferred: 不動解脫（vimutti）
  confidence: 0.8
  reason: bj、pts1ed 作 cetovimutti（心解脫），為具義理差別之重要異讀；依主底本與 lexicon 條目 akuppā vimutti 暫採「不動解脫」。
- type: parallel
  segment: sn56.11:11.1
  source_span: āyasmato koṇḍaññassa virajaṁ vītamalaṁ dhammacakkhuṁ udapādi
  candidates:
  - 僅記尊者憍陳如生起法眼（SN 56.11）
  - 含尊者憍陳如及八萬諸天得法眼淨（SA 379）
  preferred: 僅記尊者憍陳如生起法眼（SN 56.11）
  confidence: 0.95
  reason: sa379:12.1 另記「及八萬諸天」且將世尊與憍陳如問答置於諸天傳唱之前；依 spec §1.3 嚴守巴利底本，記錄平行經差異。
- type: parallel
  segment: sn56.11:12.2
  source_span: appaṭivattiyaṁ
  candidates:
  - 不可逆轉的（appaṭivattiyaṁ）
  - 所未曾轉（SA 379 平行讀法）
  preferred: 不可逆轉的（appaṭivattiyaṁ）
  confidence: 0.95
  reason: sa379:18.3 作「所未曾轉」，且多出「多所饒益……減損阿修羅眾」及 sa379:19.1 之「虛空神天」；依巴利底本與 lexicon 譯「不可逆轉」。
- type: variant
  segment: sn56.11:13.1
  source_span: tena layena
  candidates:
  - 保留「那一瞬」（tena layena，見於 si、sya-all、km 及主底本）
  - 不含 tena layena（僅保留 tena khaṇena tena muhuttena）
  preferred: 保留「那一瞬」（tena layena，見於 si、sya-all、km 及主底本）
  confidence: 0.8
  reason: 異讀註明 tena layena 見於錫蘭、泰、柬諸本；此外 laya（或作 lava）表極短時間單位，譯作「瞬」或「刻」亦有詞彙微差。
- type: lexical
  segment: sn56.11:13.2
  source_span: devānubhāvaṁ
  candidates:
  - 天之威德
  - 天之威力
  - 天之威光
  preferred: 天之威德
  confidence: 0.7
  reason: anubhāva 兼有威力、威勢、威光之義，此處與 obhāsa（光明）對舉；「威德」較能涵蓋威勢與莊嚴光彩而不窄化原義。
new_terms:
- lemma: Saṁyutta Nikāya
  provisional_rendering: 相應部
  segment: sn56.11:0.1
  reason: 部派藏經集名，lexicon 未收。
- lemma: vagga
  provisional_rendering: 品
  segment: sn56.11:0.2
  reason: 經藏分品術語，lexicon 未收。
- lemma: sutta
  provisional_rendering: 經
  segment: sn56.11:0.3
  reason: 經典體裁名稱，lexicon 未收。
- lemma: kāma
  provisional_rendering: 欲
  segment: sn56.11:2.3
  reason: lexicon 僅收複合詞 kāmasukhallikānuyoga 與 kāmataṇhā，未收獨立詞 kāma。
- lemma: pothujjanika
  provisional_rendering: 凡夫的
  segment: sn56.11:2.3
  reason: 由核心術語 puthujjana（凡夫）派生之形容詞，lexicon 未收。
- lemma: anariya
  provisional_rendering: 非聖
  segment: sn56.11:2.3
  reason: ariya（聖）之否定詞，lexicon 未單獨收錄 ariya 或 anariya。
- lemma: deva
  provisional_rendering: 天
  segment: sn56.11:9.1
  reason: lexicon 僅收各天界專名（如地居天、四大王天等），未收泛稱 deva。
- lemma: loka
  provisional_rendering: 世間
  segment: sn56.11:9.1
  reason: 重要宇宙論與教理詞彙，lexicon 未收。
- lemma: pajā
  provisional_rendering: 眾生
  segment: sn56.11:9.1
  reason: 固定公式 sassamaṇabrāhmaṇiyā pajāya 中的術語，lexicon 未收。
- lemma: veyyākaraṇa
  provisional_rendering: 解說
  segment: sn56.11:11.1
  reason: 指教義解說／記說（亦屬九分教之一），lexicon 未收。
- lemma: brahmaloka
  provisional_rendering: 梵天界
  segment: sn56.11:13.1
  reason: lexicon 僅收 Brahmā（梵天）與 brahmakāyikā devā（梵眾天），未收 brahmaloka。
- lemma: devānubhāva
  provisional_rendering: 天之威德
  segment: sn56.11:13.2
  reason: 指諸天之威力／威光，lexicon 未收。


請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具，不要讀寫檔案。
