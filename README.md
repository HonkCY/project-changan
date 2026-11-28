# 長安計畫 Project Chang'an

以 AI agent 建立一套可追溯、可批次運行、可反覆校訂的早期佛典漢譯工程，
處理巴利尼柯耶及其漢譯阿含平行材料。

> **只借羅什之筆，不借羅什之教。**

完整原則見 [`spec.md`](spec.md)。

## 目錄

| 路徑 | 內容 |
|---|---|
| `spec.md` | Core Spec（翻譯原則、層級、pipeline、quality gates） |
| `rules/` | 操作細則與規則／術語變更紀錄 |
| `lexicon/lexicon.yaml` | Central lexicon（spec §5） |
| `sources/` | 固定版本的底本（巴利原文、漢譯平行經）與出處 |
| `prompts/` | 各 worker 角色的指示 |
| `scripts/changan.py` | pipeline 工具：組 prompt、呼叫 worker、保存 provenance |
| `units/<id>/` | 每個 translation unit：`unit.yaml`、`runs/`（每次 worker 輸出）、`decisions.yaml` |
| `benchmarks/` | worker 模型評估 |

## 架構

- **Coordinator**：Claude Opus 5.5（總譯師／總編輯，spec §6.1）
- **Workers**：Gemini 4 世代（Hydrogen / Neon），透過 [Antigravity CLI](https://antigravity.google/)（`agy`）批次呼叫

## 使用

```sh
# Layer B（語義譯文）
scripts/changan.py run literal  --unit sn56.11 --model gemini-4-hydrogen-high
# Layer C（文學譯文），以某次 Layer B 為基線
scripts/changan.py run literary --unit sn56.11 --model gemini-4-hydrogen-high --layer-b <run_id>
# 獨立審查
scripts/changan.py run critic   --unit sn56.11 --model gemini-4-hydrogen-high --target <run_id> --layer-b <run_id>
# 閱讀輸出
scripts/changan.py render <run_id> --unit sn56.11
```

每次 run 都保存完整 prompt、原始回覆、結構化輸出與 provenance（模型、版本、輸入、git 狀態、用量）。

## 授權

- 程式碼：MIT（[`LICENSE-MIT`](LICENSE-MIT)）
- 譯文、lexicon 與專案文件：CC0 1.0（[`LICENSE-CC0`](LICENSE-CC0)）
- 第三方底本依原授權：巴利原文來自 SuttaCentral（CC0）；漢譯平行經文本來自 CBETA（CC BY-NC-SA 3.0 TW），詳見 [`sources/README.md`](sources/README.md)。

總覽見 [`LICENSE`](LICENSE)。
