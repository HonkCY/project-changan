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
