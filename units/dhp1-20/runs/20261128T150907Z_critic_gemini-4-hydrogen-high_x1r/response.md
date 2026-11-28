```yaml
findings:
  - severity: style
    category: style
    segments: ["dhp1:6"]
    quote: "如輪隨負足"
    issue: "底本為 cakkaṁva vahato padaṁ（如輪隨負載者之足）。為湊五言並避開註釋「牛」字而壓縮成「負足」，在漢語中語意晦澀、難免誤讀（似「背負腳」或「失敗之足」），須靠 notes 方能猜出原意，違反 spec §3.3「第一次讀就大致明白」及不因壓縮製造晦澀之原則。"
    suggestion: "改用漢語可直解的拉車／負重動詞，如「如輪隨輓足」或「如輪隨載足」（「輓」指挽車，「載」指負載）。"
  - severity: style
    category: style
    segments: ["dhp6:2", "dhp6:3", "dhp6:4"]
    quote: "「我等於此滅。」於此了知者，由此諸爭息。"
    issue: "底本為 mayamettha yamāmase; Ye ca tattha vijānanti, tato sammanti medhagā.。連用三個「此」字（「於此……於此……由此……」），違反 rules R13「『於』『此』不堆疊」與 R11；且 dhp6:3 的「於此了知者」仍帶有格位直譯感（tattha），既可讀成「在此地了知」，又與前句「於此（世間）」語氣重疊。"
    suggestion: "錯開指示詞並去掉重複的「於此」，例如：「「我等於此滅。」若有明覺者，諸爭由此息。」或「「我等於此滅。」知此實理者，由是諸爭息。」"
  - severity: minor
    category: drift
    segments: ["dhp11:3", "dhp11:4", "dhp12:3", "dhp12:4"]
    quote: "彼不得真實，行於邪思惟。" / "彼證得真實，行於正思惟。"
    issue: "底本 micchāsaṅkappagocarā 與 sammāsaṅkappagocarā 為修飾主語 te（彼等）的複合形容詞，說明「以邪／正思惟為行境者」之所以不得或證得 sāra；譯文將其改為置於句末的動詞短語「行於邪／正思惟」，在漢語中易讀成並列動作甚至後續結果（「不得真實，然後去行邪思惟」），弱化了原有的限定與因果關聯。此外，「行於……思惟」亦略嫌生硬（思惟非可行履之處）。"
    suggestion: "改為前置修飾或明確作為狀態限定，例如 dhp11:3–4 作「住於邪思惟，彼不得真實」，dhp12:3–4 作「住於正思惟，彼證得真實」（或「常棲邪思惟」／「常棲正思惟」，與 gocara 行境義相合）。"
  - severity: style
    category: style
    segments: ["dhp13:1", "dhp13:2", "dhp13:3", "dhp13:4", "dhp14:1", "dhp14:2", "dhp14:3", "dhp14:4"]
    quote: "如屋覆疏漏，雨水穿透之；如是未修心，貪欲穿透之。" / "如屋覆善密，雨水不穿透；如是善修心，貪欲不穿透。"
    issue: "（1）底本 vuṭṭhī samativijjhati 與 rāgo samativijjhati，譯作「穿透之」帶明顯現代翻譯腔（漢語形容雨水入屋多言「漏」「滲」「穿入」，不言「穿透」）；（2）dhp13 連用兩個句末「之」字湊五言，dhp14 又為湊五言刪去「之」字，導致「雨水不穿透」「貪欲不穿透」受詞懸空、結構不對稱（違反 R13 不以「之」作裝飾）；（3）dhp13:1「如屋覆疏漏」中「疏漏」在漢語多作抽象過失或名詞性動詞，搭「屋覆」略覺彆扭。"
    suggestion: "改用自然漢語動詞並使兩偈句式對稱，例如 dhp13 作「如屋覆不密，雨水能穿入；如是未修心，貪欲亦穿入。」dhp14 作「如屋覆善密，雨水不能入；如是善修心，貪欲不能入。」（或皆用「透入」／「不透入」）。"
  - severity: minor
    category: style
    segments: ["dhp17:1", "dhp17:2", "dhp17:3", "dhp17:4"]
    quote: "此世熱惱逝後惱，作惡之人二處惱"
    issue: "譯文對應 dhp17 末句的 notes 記為「第二、四句首字韻律節縮為『惱』」，但實際正文是第一、二句句末節縮為「惱」（「逝後惱」「二處惱」），第三、四句則保留「熱惱」（「而熱惱」「更熱惱」），譯注與正文不符（屬 provenance／校勘記錄錯誤）。同時第一句「此世熱惱逝後惱」前「熱惱」後「惱」，略顯失衡。"
    suggestion: "若維持現行七言譯文，須更正 notes 中的位置說明（「第一、二句末節縮為『惱』」）；或可微調第一、二句使「熱惱」與「惱」更自然呼應。"
scores:
  fidelity: 4
  doctrine: 5
  terminology: 5
  style: 3
verdict: revise
summary: "全篇無漏譯、增譯或義理污染，雙品對偶與七言偈頌大體流暢；然 dhp1:6「負足」晦澀難解、dhp13–14「穿透之／不穿透」翻譯腔與句法殘缺、dhp6 連疊「於此／由此」、dhp11–12 末句位置倒置語義關係，及 dhp17 譯注位置記述錯誤，宜修訂後再行定稿。"
```
