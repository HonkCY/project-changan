# Rules & Lexicon Changelog

每一次規則或術語變更都要記錄：change / reason / affected passages / 是否需重跑（spec §11）。

## lexicon v0.4 · pattern bank v0.1 — 2026-11-28

- **change**：新增 vitakka／vicāra =「思／察」（初禪「有思有察」）；句型庫 P05 定為「聞佛所說，皆大歡喜」。
- **reason**：Honk 審定。思／察依 SN 41.6、MN 117 的經文定義，讓母語讀者不必查定義；以譯注交代《清淨道論》另解與舊譯。
  「皆大歡喜」為中文常用語，強度在文化上已降級。
- **affected passages**：無（SN 56.11 不含這兩項）。
- **rerun needed**：否。

## rules v0.4 — 2026-11-28

- **change**：新增 R7–R14（刪冗字不刪命題、承前省略、話題先行、節奏貼合功能、公式固定非公式求變、輕連接、指示詞與虛詞、不夾注）。
- **reason**：Phase 0 羅什 style profile（docs/kumarajiva-style-profile.md），依據 corpus 計量與 319 條驗證過的同經異譯標註。
- **affected passages**：SN 56.11 baseline——「我於『……』」格位語序（R9）、「此」「於」過多（R13）。
- **rerun needed**：建議重潤 SN 56.11（待 Honk 同意）；Q1（重複壓縮）待決。

## lexicon v0.3 — 2026-11-28

- **change**：依羅什 corpus 待審清單，Honk 審定：五取蘊（用蘊不用陰）、阿耨多羅三藐三菩提、八正道、
  遠塵離垢，得法眼淨、地神、四天王、不壞解脫、鹿野苑（維持）。
- **reason**：Phase 0 corpus 比對（docs/lexicon-review-queue.md）。
- **affected passages**：SN 56.11 baseline（未更動，保留為語料研究前版本）。
- **rerun needed**：待 style profile 與 rules v0.4 完成後一併評估 SN 56.11 是否重潤。

## spec v0.2 — 2026-11-28

- **change**：新增 §0.1 Objective（忠實、義理、術語為底線；在底線內最大化漢文的美、節奏、自然、可誦；避免收斂成「更精緻的現代南傳直譯」），
  新增 §0.2 Kumārajīva Corpus Principle（羅什規則由實際語料歸納；corpus 只學漢語生成方式，不作 doctrine source）。
- **reason**：Honk 在擴展到下一批經文前補充的 project-level 原則。
- **affected passages**：SN 56.11 保留為語料研究前的 baseline，之後評估是否重潤。
- **rerun needed**：待 style profile 完成、rules 依其修訂後再決定。

## rules v0.3 — 2026-11-28

- **change**：新增 R6「樸素優先於藻飾」；新增修潤（revise）步驟與 prompt。
- **reason**：Honk 審閱 SN 56.11 第二輪譯文後的回饋（見 units/sn56.11/decisions.yaml）。
- **affected passages**：SN 56.11 第二輪 Layer C。
- **rerun needed**：否，以修潤步驟接續第二輪譯文。

## rules v0.2 · lexicon v0.2 — 2026-11-28

- **change**：
  - 新增 R5「美感優先於字面精確」：lexicon 與 Layer C 的選詞以「羅什會怎麼譯」為準；spec §1.1 命題忠實與 §1.2 義理底線不變。
  - R1：Layer C 沿用 Layer B 的 peyyāla 展開與溯源，不必重記。
  - Layer C 輸出新增 `notes`（譯注），譯注不再嵌入正文。
  - lexicon 依 R5 修訂：正志→正思惟、與不愛者會合→怨憎會、與所愛者別離→愛別離、所求不得→求不得、
    渴愛→愛、現證覺悟→覺、證知→通達、趣苦滅道→苦滅道、招致再有→能招後有、再有→後有、
    無執著→無著、於先前未曾聽聞之法→於先未聞法、遠塵離垢的法眼→遠塵離垢法眼；
    三個 contested 條目（正思惟、苦集、阿若憍陳如）改為 provisional。
- **reason**：Honk 指示本專案以美感為主、精確為次，選詞應思考鳩摩羅什會怎麼做。
  另外，Hydrogen vs Neon 基準測試中四份 critic 報告一致指出 Layer C 太貼近 Layer B、譯注夾在正文、peyyāla 溯源欄位缺漏。
- **affected passages**：SN 56.11 全部 benchmark runs（皆為測試用，未進入 accepted）。
- **rerun needed**：是。SN 56.11 以 rules v0.2 · lexicon v0.2 重跑 Layer B → Layer C → Critic。

## rules v0.1 · lexicon v0.1 — 2026-11-28

- **change**：建立 operational rules R1–R4；建立 lexicon 初版（以 SN 56.11 所需術語為主）。
- **reason**：Phase 0 試點（SN 56.11）開工前的基線。
- **affected passages**：無（尚未有譯文）。
- **rerun needed**：否。
