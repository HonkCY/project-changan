```yaml
findings:
  - severity: substantive
    category: drift
    segments: ["sn6.1:7.3", "sn6.1:7.4", "sn6.1:7.5", "sn6.1:7.6"]
    quote: "善慧亦如法所成，\n殿堂既登普眼者，\n無憂者對陷憂眾，\n俯視彼為生老逼。"
    issue: "7.3–7.4 語法斷裂且扭曲命題：底本 Tathūpamaṁ dhammamayaṁ sumedha, Pāsādamāruyha samantacakkhu 意為「善慧者啊，如此譬喻般，登上法所成之殿堂，普眼者啊」。譯文將「善慧」（呼格）與「亦如法所成」連讀，拆斷了「法所成之殿堂」，導致句意變成「善慧也像法所成的東西」；下句「殿堂既登普眼者」亦主賓倒錯、難以卒讀。7.5–7.6 則把呼格與第二人稱祈使（apetasoko ... avekkhassu，請無憂的您俯視……）寫成第三人稱敘述口吻，「俯視彼為生老逼」欠「所」字亦生硬。"
    suggestion: "重整句法以保留「登法所成殿堂」之結構與呼格祈使語氣，例如改採五言：「善慧亦如是，／登彼法殿堂；／普眼已離憂，／俯視諸憂眾，／生老所逼迫。」（或依七言重新斷句：「善慧如是登法殿，／普眼離憂視眾生，／悲觀彼為生老逼。」）"

  - severity: substantive
    category: drift
    segments: ["sn6.1:6.1", "sn6.1:6.2", "sn6.1:6.4"]
    quote: "昔日摩揭陀出現，\n有垢所思不淨法；\n請開此不死之門，\n願聞無垢所覺法。"
    issue: "6.4 底本 Suṇantu dhammaṁ vimalenānubuddhaṁ 為第三人稱複數祈使（「願彼等聽聞無垢者所覺之法」），承接 5.7 的「能知法者」。譯文依 R8 省略主語後，緊接 6.3「請開……」而作「願聞……」，在漢語中極易讀成梵天自己「願聞」，改變了聽法主體（違反 R8「可能造成誤讀時保留」）。另 6.1「昔日摩揭陀出現」缺「於」字，讀如「摩揭陀國出現」；6.2「有垢」與 6.4「無垢」省去「者」字，語意較晦。"
    suggestion: "補回主語與介詞以避免誤讀，例如：「昔於摩揭陀，／現有垢邪法；／請開不死門，／願眾聞淨覺。」或七言：「昔於摩揭陀國中，／現有垢者不淨法；／請開此不死之門，／願眾得聞無垢法。」"

  - severity: minor
    category: drift
    segments: ["sn6.1:10.3", "sn6.1:10.4"]
    quote: "梵天，慮擾我未宣，\n人中精熟微妙法。"
    issue: "10.3–10.4 句法錯置：底本 manujesu（「於人間」）修飾動詞 na bhāsiṁ（「未曾於人間宣說」），paguṇaṁ（「善熟」）修飾 dhammaṁ（「微妙法」）。譯文將「人中」置於下句首，讀來變成「在人間精熟的微妙法」，改變修飾關係。且 10.3 七言內夾逗號（2+5 切分）破壞誦讀節奏；「慮擾」過於簡省，易誤解為「怕打擾眾生」（底本 vihiṁsasaññī 呼應 1.8 之 vihesā，指己之困擾／徒勞）；「精熟」多指人熟練某事，用以修飾「法」亦顯生硬。"
    suggestion: "還原 manujesu 修飾「未宣」之結構並順暢節奏，例如：「梵天我昔慮徒勞，／故未於人宣妙法。」（若欲保留 paguṇaṁ 之義，可酌作「自所善熟微妙法，／慮勞未敢於人宣」或改五言安頓。）"

  - severity: minor
    category: drift
    segments: ["sn6.1:2.1", "sn6.1:2.2"]
    quote: "艱辛我所得，\n今不須宣說；"
    issue: "2.1 底本 Kicchena me adhigataṁ 中 kicchena 為工具格，表「艱辛地證得」。「艱辛我所得」語序易被誤讀為主謂句「我所得到的是艱辛」。2.2「今不須宣說」亦較平直口語。"
    suggestion: "可改為「我勤苦所得，／今何須宣說；」或「此法艱辛得，／今且勿宣說；」。"

  - severity: style
    category: style
    segments: ["sn6.1:4.1", "sn6.1:5.2"]
    quote: "心向不欲作為，不向說法。"
    issue: "4.1（及 5.2「心乃向不欲作為，不向說法」）直接沿用 Layer B 之字面直譯。「向不欲作為」「不向說法」翻譯腔明顯，且「不欲作為」偏現代公文語彙，讀來生硬，未能做到 Layer C 之自然可誦。"
    suggestion: "在避開「無為」的前提下改為自然典雅的漢語表達，如 4.1 作「心意恬退，不欲說法」或「心欲止息，不欲說法」，5.2 相應作「心乃欲止息，不欲說法」。"

  - severity: style
    category: style
    segments: ["sn6.1:1.5"]
    quote: "耽之喜之"
    issue: "為避重複而改寫 ālayaratā ālayasammuditā，但「耽之喜之」在漢語中搭配生硬（「耽」不常單字直接帶「之」作賓語），誦讀卡頓。"
    suggestion: "可改為「耽著欣喜」或「愛樂耽著」一類自然雙音節／並列語。"

  - severity: style
    category: style
    segments: ["sn6.1:1.7"]
    quote: "一切依捨離"
    issue: "保留巴利複合詞 sabbūpadhipaṭinissaggo 的賓語前置結構，「一切依」先讀易誤作「全部依靠」，再接「捨離」造成閱讀阻滯（spec §0.1、§3.3）。"
    suggestion: "調整為漢語動賓語序：「捨離一切依」。"

  - severity: style
    category: style
    segments: ["sn6.1:1.8"]
    quote: "我將疲勞，我將困擾。"
    issue: "現代翻譯腔較重，且將底本「那對我將成為疲勞／困擾」（so mamassa kilamatho, sā mamassa vihesā）改為「我將……」的現代口語陳述，失去早期佛典與羅什式的簡潔克制。"
    suggestion: "改為「是則於我為勞，於我為惱」或「於我徒為疲勞，徒為困擾」。"

  - severity: style
    category: style
    segments: ["sn6.1:3.1"]
    quote: "逆流而精細"
    issue: "以「而」連接「逆流」與「精細」，語氣略顯湊字，「精細」亦偏現代日常用語，形容「法」不及「微細」「深妙」貼切。"
    suggestion: "可改為「此法逆流微」或「逆流甚微細」，與下句「深微難得見」整體調配用字（避免「微」字連複）。"

  - severity: style
    category: style
    segments: ["sn6.1:5.3"]
    quote: "譬如力士屈臂而伸、伸臂而屈，即於梵界隱沒，現世尊前"
    issue: "少去表示時間極短的「頃」字，讀來像在比喻動作模樣（「像力士屈伸手臂一樣隱沒」），使譬喻與「即於梵界隱沒」的銜接不如漢譯慣用的「屈伸臂頃」自然。"
    suggestion: "改為「譬如力士屈伸臂頃，即於梵界隱沒，現世尊前」。"

  - severity: style
    category: style
    segments: ["sn6.1:5.6"]
    quote: "不聞法故，今正退失"
    issue: "「今正退失」帶有現代進行式翻譯腔（「正」逐字對譯 Layer B「正退失」，且多出底本無的「今」字），讀來不自然。"
    suggestion: "改為「以不聞法，日漸退失」或「不聞法故，漸致退失」。"

  - severity: style
    category: style
    segments: ["sn6.1:8.2", "sn6.1:8.4"]
    quote: "無債商主遊世間；\n……\n當有能了知之者。"
    issue: "8.2 將呼格與祈使句（vicara loke）壓縮成看似第三人稱陳述的句式，削弱勸請語氣；8.4「當有能了知之者」為湊七言而插入無實義的「之」字，違反 rules R13「不以『之』『也』『矣』作裝飾」。"
    suggestion: "若採五言可保呼格與祈使（「無債大商主，／願遊於世間；／……／當有能知者。」）；若採七言亦應刪去「之」字並顯出祈使語氣，如「無債商主願遊世，／……／當有能了知法者。」"

  - severity: style
    category: style
    segments: ["sn6.1:9.2", "sn6.1:9.4"]
    quote: "有見後世罪過為怖而住者，有不見後世罪過為怖而住者。"
    issue: "過度直譯巴利持續貌助動詞 viharante 為「而住者」，句式拗口帶翻譯腔；「不見後世罪過為怖」否定焦點亦略含糊。"
    suggestion: "省去「而住」的直譯，改為自然漢語，如：「有見後世罪過而生怖畏者，有不見後世罪過而生怖畏者。」"

  - severity: style
    category: style
    segments: ["sn6.1:11.1"]
    quote: "世尊已為我許諾說法。"
    issue: "「許諾」偏現代白話書面語，對照句型庫 P10（「默然許之」），改用「許」或「聽許」更合羅什式的簡潔語感。"
    suggestion: "改為「世尊已許為我說法。」"

scores:
  fidelity: 3
  doctrine: 5
  terminology: 5
  style: 3
verdict: revise
summary: "全經覆蓋完整且無義理污染，術語亦守 lexicon；惟七言偈頌因字數與語序限制導致 6.4 聽法主體誤讀、7.3–7.6 語法與命題破碎及 10.3–10.4 修飾錯置，散文亦多處殘留 Layer B 翻譯腔（如「心向不欲作為」「……而住者」），建議修訂。"
```
