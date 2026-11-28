```yaml
findings:
  - severity: style
    category: style
    segments: ["dhp1:6"]
    quote: "如輪負者足"
    issue: "依 R8 承前省略動詞「隨」，並將 vahato（負載者／拉車者）壓縮為「負者」，使「輪」與「負者足」之間失去動作關係，讀來晦澀如「像輪子的背負者之足」（違反 spec §3.3）。dhp2:6「如影不相離」因有謂語「不相離」，省動詞才成立；此處為湊五言而過度省略，反使句意斷裂。"
    suggestion: "補出動詞以明譬喻關係，並維持不混入注釋（「牛」）之原則，例如「如輪隨負足」或「如輪逐行足」。"

  - severity: minor
    category: omission
    segments: ["dhp3:3", "dhp3:4", "dhp4:3", "dhp4:4"]
    quote: "對此若結怨，／彼怨不息滅。……對此不結怨，／於彼怨息滅。"
    issue: "底本關係代名詞 ye（凡……者）於此二偈皆被省去，改作無主條件句後，下句 tesaṁ／tesu（彼等之／於彼等）譯為「彼怨」「於彼」便失去先行詞；尤以 dhp4:1–2 剛出現「彼罵我打我」之「彼」，dhp4:4「於彼怨息滅」極易與加害者之「彼」混淆。依 R8，省略可能造成誤讀時應保留主語；此外「對此」亦略帶現代白話語氣。"
    suggestion: "保留人稱先行詞以消除指涉歧義，如「若人懷此怨，彼怨終不息；若人不懷怨，於彼怨乃息」或「凡人結此怨，其怨不息滅；若不結此怨，其怨自息滅」。"

  - severity: style
    category: style
    segments: ["dhp6:1", "dhp6:3"]
    quote: "他人不知覺：／「我等於此滅。」／若於彼知覺，"
    issue: "以「知覺」譯 vijānanti（了知、覺悟），在漢語中「知覺」偏向感官意識或神智清醒，為湊五言而添字反致語意失準、文氣生硬；「他人」譯 pare 亦偏現代翻譯腔。且 dhp6:3 省去主語 ye 並以「於彼」譯 tattha，使「於彼」究竟指人指處不明。"
    suggestion: "改用自然漢語並明確主語，例如「餘人皆不知：『我等於此滅。』若有能知者，由此諸爭息。」"

  - severity: style
    category: style
    segments: ["dhp7:3"]
    quote: "飲食不知量"
    issue: "此句與 dhp8:3「飲食知節量」成對，然漢語單言「不知量」常讀為「不自量力」，且與下偈「節量」用語不呼應。"
    suggestion: "改作「飲食不知節」，與 dhp8:3「飲食知節量」語義明確且詞彙呼應。"

  - severity: style
    category: style
    segments: ["dhp8:6"]
    quote: "如風於石山"
    issue: "承前句「魔不摧伏彼」省略否定動詞，改以介詞「於」連接「風」與「石山」，相較前偈 dhp7:6「如風摧弱樹」的完整動賓句顯得殘缺生硬，初讀不易立即讀出否定譬喻。"
    suggestion: "補入否定或不動之動詞，例如「如風不動山」或「風莫動石山」。"

  - severity: style
    category: style
    segments: ["dhp9:1", "dhp9:3"]
    quote: "若未離垢穢，／而披袈裟衣，／離調伏諦實，"
    issue: "首句「未離垢穢」的「離」指脫離染污，第三句「離調伏諦實」的「離」指缺乏善德，隔句連用同一「離」字而方向相反，誦讀時頗為拗口；且「諦實」一詞略嫌生硬。"
    suggestion: "第三句避用「離」字，如改作「無調伏諦實」或「缺調伏誠諦」。"

  - severity: style
    category: style
    segments: ["dhp11:4", "dhp12:4"]
    quote: "邪思惟為境"
    issue: "將 gocara（行境）壓縮為單字「境」，且省去「以」「行」「居」等動詞，使「邪／正思惟為境」孤懸句末。漢語佛典單言「境」多指所緣境界（viṣaya），讀者若不查閱 notes 難以明白此處指心行所遊履處，違反 spec §3.3 清晰原則與 R14 精神。"
    suggestion: "改用動詞直接表達「行履其中」之義，如「行於邪思惟」「行於正思惟」或「惟行邪／正思惟」。"

  - severity: style
    category: style
    segments: ["dhp15:3", "dhp15:4", "dhp16:3", "dhp16:4"]
    quote: "彼憂愁彼受苦惱，／既見自身染污業。"
    issue: "兩處問題：其一，dhp15:3「彼憂愁／彼受苦惱」與 dhp16:3「彼歡喜／彼極歡喜」呈三四節奏，打破七言詩常規的四三頓挫，違背 R15「停頓自然、能誦讀」要求；其二，dhp15:4、16:4「既見自身……」將巴利句尾絕對分詞（disvā）直接置於結果句之後，漢語以「既……」收尾而無下句，屬明顯的巴利語序翻譯腔（spec §0.1、R9）。"
    suggestion: "重整語序與四三節拍，如「自見所造染污業，彼既憂愁復苦惱」／「自見所造清淨業，彼既歡喜復極喜」，或「彼既憂愁復苦惱，以見自身染污業」。"

  - severity: minor
    category: omission
    segments: ["dhp17:3", "dhp18:3"]
    quote: "「惡我所作」而熱惱"
    issue: "底本引語標記 ti 帶有「作是念」之意（Layer B 已補「念」），Layer C 省去心念動詞而直接以引號句子接連詞「而」，在漢語語法上無法成立，且遺漏「自念／省思」的動作關聯；「惡我所作」「福我所作」亦偏被動直譯。"
    suggestion: "補出心念動詞並調整語法，如「自念作惡而熱惱」／「自念作福而欣悅」，或「念『我作惡』而熱惱」。"

  - severity: style
    category: style
    segments: ["dhp19:1", "dhp20:1"]
    quote: "若雖多說諸經典"
    issue: "「若雖」機械並譯巴利 ce＋api，既非自然漢語連接法，亦違背 R12 輕連接原則；且 dhp19:1 用「若雖」後，dhp19:2 並無轉折詞呼應，讀來尤為生硬。"
    suggestion: "依 R12 刪去冗贅連接詞，如改為「雖復多誦諸經典」或「人雖多說諸經典」（dhp20:1 同理作「雖復少說諸經典」）。"

  - severity: style
    category: style
    segments: ["dhp20:4"]
    quote: "正知而心善解脫"
    issue: "七言句以「正知而／心善解脫」（三四）斷句，第四字「心」落在前半句尾，按七言常規四三誦讀則破義，不合 R15 自然停頓之要求。"
    suggestion: "調整為四三節奏，如「正知其心善解脫」或「心善解脫且正知」。"

  - severity: style
    category: style
    segments: ["dhp19:4", "dhp20:6"]
    quote: "彼於沙門性無分"
    issue: "「沙門性」帶現代學術抽象詞綴（「-性」），且「彼於沙門性無／有分」沿襲「於＋受事＋動詞」格位語序（R9），讀來生硬不類羅什漢語。此詞雖沿自 Layer B 暫譯，然依 R5，Layer C 仍應優先追求自然可誦的漢文表達。"
    suggestion: "改為自然漢語句式，如「不得沙門之實分」／「乃得沙門之實分」，或「彼非沙門分中人」／「彼乃沙門分中人」（並於 notes 標明對應 sāmañña）。"

scores:
  fidelity: 4
  doctrine: 5
  terminology: 5
  style: 3
verdict: revise
summary: "義理純淨、術語謹嚴，無後世教義污染且各段涵蓋完整；惟部分偈頌受五、七言字數與 Layer B 句構牽制，出現過度省略致語意斷裂或指涉混淆（dhp1:6、dhp3–4、dhp8:6、dhp17–18），以及翻譯腔與七言斷句不順（dhp15–16、dhp19–20）等文字問題，建議修訂後再審。"
```
