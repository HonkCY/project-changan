```yaml
findings:
  - severity: substantive
    category: drift
    segments: ["sn56.11:11.2"]
    quote: "凡有生起之集法，一切皆是滅去之滅法。"
    issue: >
      底本為 yaṁ kiñci samudayadhammaṁ sabbaṁ taṁ nirodhadhammaṁ，表「凡具生起性質者，皆具滅去性質」（lexicon 亦明示「凡是會生起的，都會滅去」）。譯文作「有生起之集法」與「滅去之滅法」，一方面把「具……之性」扭曲為限定「有生起的集法」與已然完成的「滅去」，失去「會／必將滅去」的潛在／必然義；另一方面疊床架屋（「生起之集法」「滅去之滅法」），未能達到 lexicon 所求一讀即明。
    suggestion: "改為「凡會生起之集法，一切皆會滅去（或：凡有生起之法〔集法〕，皆有滅去之性〔滅法〕）」，或先譯出「凡會生起者，一切皆會滅去」再點出「集法／滅法」，務必保留「會／必」的法性義。"
  - severity: minor
    category: drift
    segments: ["sn56.11:10.3"]
    quote: "我有不動解脫"
    issue: >
      底本 akuppā me vimutti 為謂語形容詞置於句首的判斷句（「我的解脫是不可動搖的」），主詞為「我的解脫」、斷言焦點為「不動」。譯成「我有不動解脫」轉為領屬句，弱化了「解脫不會動搖／退失」的述謂重心。
    suggestion: "在保留 lexicon 術語「不動解脫」的前提下，可作「我所得者乃不動解脫」或「我之解脫不動」並在 notes 說明。"
  - severity: minor
    category: peyyala
    segments:
      - "sn56.11:4.10"
      - "sn56.11:5.2"
      - "sn56.11:6.2"
      - "sn56.11:7.2"
      - "sn56.11:8.2"
      - "sn56.11:12.5"
      - "sn56.11:12.6"
      - "sn56.11:12.7"
      - "sn56.11:12.8"
      - "sn56.11:12.9"
      - "sn56.11:12.10"
    quote: "正見、〔正志、正語、正業、正命、正精進、正念、〕正定。"
    issue: >
      依 rules R1，Canonical Translation（含 Layer C）凡展開 …pe… 者，除須以〔 〕標出展開文字外，並須在該段 notes 記下 peyyala_expanded_from: <完整句式所在的 segment id>。目前 Layer C 雖已正確加上〔 〕，但所有相關段落皆缺少 notes 與 peyyala_expanded_from 追溯標記。
    suggestion: "於 Layer C 各含展開內容的 passage 補上 notes 欄位，依 Layer B 逐一標註 peyyala_expanded_from 來源 segment id。"
  - severity: minor
    category: terminology
    segments: ["sn56.11:13.2"]
    quote: "超越諸天之天威德"
    issue: >
      new_terms 將 devānubhāva 暫譯為「天之威德」，但正文卻作「天威德」，且緊接在「諸天之」後形成「諸天之天威德」的疊詞累贅。
    suggestion: "依底本 devānaṁ devānubhāvaṁ 調整詞組結構，如作「超越諸天威德」，並使正文與 new_terms 保持一致。"
  - severity: style
    category: style
    segments: ["sn56.11:3.1", "sn56.11:3.4"]
    quote: "何者為彼如來所現證覺悟、能生眼、生智，導向寂靜、證知、正覺、涅槃之中道？"
    issue: >
      逐詞硬譯長定語前飾結構（「……之中道」），且將指示代詞「彼」（sā，指中道）置於「如來」之前，讀來極易誤讀為「彼如來」（that Tathāgata），屬典型歐化翻譯腔並造成語法歧義（spec §3.1、§3.3）。
    suggestion: "將長定語改為漢語後置分述，例如：「諸比丘，何謂如來所現證覺悟之中道？能生眼、生智，導向寂靜、證知、正覺、涅槃者是。」（3.4 同此調整）。"
  - severity: style
    category: style
    segments:
      - "sn56.11:5.1"
      - "sn56.11:5.2"
      - "sn56.11:5.3"
      - "sn56.11:6.1"
      - "sn56.11:6.2"
      - "sn56.11:6.3"
      - "sn56.11:7.1"
      - "sn56.11:7.2"
      - "sn56.11:7.3"
      - "sn56.11:8.1"
      - "sn56.11:8.2"
      - "sn56.11:8.3"
    quote: "『此是苦聖諦』者，諸比丘，我於先前未曾聽聞之法，眼生"
    issue: >
      以「者」字強接引句（「『……』者」）來對應巴利語引語標記 ti，不合漢語「……者」的構詞與句法習慣，為求古雅而流於晦澀生硬；且「我於先前未曾聽聞之法，眼生」將與格 me 置於主題位置，讀來像「我處於未聞之法中」。
    suggestion: "可改為動詞引導或「於此……之法」結構，例如：「諸比丘，我於先所未聞法中，觀『此是苦聖諦』，而眼生、智生、慧生、明生、光生。」（或「於『此是苦聖諦』，我於先所未聞之法……」）。"
  - severity: style
    category: style
    segments: ["sn56.11:9.1", "sn56.11:10.1"]
    quote: "只要我於此四聖諦如是三轉十二行相之如實知見猶未完全清淨，諸比丘，其間我即未嘗於包含諸天、魔、梵天之世間，及包含沙門、婆羅門、諸天與人之眾生中"
    issue: >
      語體夾雜與歐化硬譯並見：白話「只要」與文言「猶未」「其間我即未嘗」「爾時我乃」混用；「於包含諸天、魔、梵天之世間，及包含沙門、婆羅門、諸天與人之眾生中」幾乎逐字照搬 Layer B 的「包含……之……」，冗贅不自然，背離羅什簡潔清朗之風（spec §3.1、§3.2）。
    suggestion: "統一語體並壓縮 sa- 複合詞結構，例如：「諸比丘，我於此四聖諦如是三轉十二行相如實知見若猶未淨，其間我終不於天、魔、梵世間，及沙門、婆羅門、天人眾中，自稱……」；10.1 作「及至……已極清淨，爾時我乃於……」。"
  - severity: style
    category: style
    segments: ["sn56.11:10.5"]
    quote: "五比丘心喜，歡喜讚許世尊所說。"
    issue: >
      「心喜，歡喜讚許」兩字「喜」緊鄰重複，語氣重複累贅。
    suggestion: "調整 attamanā 譯詞以避重字，如「五比丘心悅，歡喜讚許世尊所說。」"
  - severity: style
    category: style
    segments: ["sn56.11:11.1"]
    quote: "方宣說此解說之際，尊者憍陳如生起遠塵離垢的法眼"
    issue: >
      「宣說此解說」同語根「說」字相撞；又「遠塵離垢的法眼」夾入白話助詞「的」，與前後「方……之際」的文言句法語體斷裂（lexicon 已備有變體「遠塵離垢法眼」）。
    suggestion: "可改為「方演說此義之際（或：宣講此解說時），尊者憍陳如生起遠塵離垢法眼」，並依 R4 於 notes/deviations 註明採用 lexicon variant「遠塵離垢法眼」。"
  - severity: style
    category: style
    segments: ["sn56.11:14.3"]
    quote: "（譯注：「阿若」即「已了知」）"
    issue: >
      雖依 lexicon semantic_notes 附上譯注且有標記，但直接將括號「（譯注：……）」嵌入經文正文的 text 欄位，混雜正文與副文本（paratext），影響誦讀流暢度。
    suggestion: "將譯注移至該 passage 的 notes 欄位，或於文末以腳註呈現，維持正文純淨。"
scores:
  fidelity: 4
  doctrine: 5
  terminology: 4
  style: 3
verdict: revise
summary: "教義純淨且高度遵守 lexicon 術語，但 11.2「滅去之滅法」未準確傳達「會滅去」的法性義屬實質語義偏移，且 Layer C 欠缺 R1 要求的 peyyala_expanded_from 註記，多處長句仍停留於 Layer B「的改之」的歐化翻譯腔，建議修訂。"
```
