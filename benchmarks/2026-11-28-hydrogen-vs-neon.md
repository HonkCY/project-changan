# Benchmark：Gemini 4 Hydrogen vs Neon（文字能力）

- 日期：2026-11-28
- 文本：SN 56.11（60 segments）
- 版本：spec v0.1 · rules v0.1 · lexicon v0.1
- 模型：`gemini-4-hydrogen-high`、`gemini-4-neon-high`（皆經 `agy` 1.5.17）
- 決策規則（Honk 指定）：兩者文字能力若無很大差異，採用 Hydrogen。

## 設計

1. **Layer B**：兩模型各自從底本產生語義譯文。
2. **Layer C**：兩模型以**同一份** Layer B（Neon 版，peyyāla 對位較準）為基線產生文學譯文，隔離「文字能力」。
3. **交叉審查**：兩模型各自審查兩份 Layer C（2×2），避免只看單一裁判。
4. Coordinator 逐段閱讀並裁決。

| 階段 | run |
|---|---|
| Layer B · H | `20261128T121638Z_literal_gemini-4-hydrogen-high_bench` |
| Layer B · N | `20261128T121640Z_literal_gemini-4-neon-high_bench` |
| Layer C · H | `20261128T122134Z_literary_gemini-4-hydrogen-high_bench` |
| Layer C · N | `20261128T122136Z_literary_gemini-4-neon-high_bench` |
| Critic H→H / H→N | `20261128T123220Z_…_bench-onH` / `20261128T123222Z_…_bench-onN` |
| Critic N→H / N→N | `20261128T123224Z_…_bench-onH` / `20261128T123226Z_…_bench-onN` |

（run 皆在 `units/sn56.11/runs/`）

## 結果

### 用時與用量

| | Layer B | Layer C |
|---|---|---|
| Hydrogen | 130 s · 31k output tokens | 150 s · 34k |
| Neon | 259 s · 35k | 296 s · 40k |

Hydrogen 約快一倍，用量略少。

### 交叉審查分數（fidelity / doctrine / terminology / style，1–5）

| 受審 \ 裁判 | Hydrogen | Neon |
|---|---|---|
| Layer C · H | 4 / 5 / 4 / 3 | 4 / 5 / 4 / 3 |
| Layer C · N | 3 / 5 / 4 / 3 | 4 / 5 / 4 / 3 |

四份報告的 verdict 都是 `revise`。

### Coordinator 判讀

- **Layer B**：兩者忠實度都高。Neon 在諸天段 peyyāla（12.5–12.10）的段落對位較準確；Hydrogen 把下一段開頭的「聽聞某天之聲後」放進上一段（語義無誤，對位有誤）。各有少數拗口句。
- **Layer C**：
  - Hydrogen 語體較統一（淺文言），但有「『……』者」硬接引語、長串前置定語等問題。
  - Neon 擅長把被動句轉成主動句，但白話與文言混雜（「這」「那」「哪二邊」）較明顯。
  - 兩者都沒有義理污染，也都只是把 Layer B「換上文言虛詞」，離 spec §3 的羅什風味有相當距離。
- **Critic**：兩模型作為 critic 的能力相當，抓到的問題高度重疊，且大多成立。
- Hydrogen 裁判對 Neon 的 12.2 判 substantive（「皆不可逆轉」施受不清），但 Hydrogen 譯文同一句式結構相同卻未被判；此判定不一致，coordinator 裁定為 minor。

## 結論

**差異不大，依規則採用 Hydrogen**（`gemini-4-hydrogen-high`）作為預設 worker。

文學品質的主要瓶頸不在模型，而在 Layer C 的 prompt 與輸出格式。下一步改進方向：

1. Literary prompt 加入具體的句法指引：統一語體、拆解長串前置定語、以動詞為中心、引語的漢語化處理方式。
2. Layer C 輸出格式增加譯注欄位，譯注不再嵌入正文。
3. R1 的 peyyāla 溯源改由 Layer C 繼承 Layer B 的 notes（目前 Layer C 格式沒有 notes 欄位，四份審查都因此判 minor）。
