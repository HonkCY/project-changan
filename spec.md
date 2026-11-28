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
