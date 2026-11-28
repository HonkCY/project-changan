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
