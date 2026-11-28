```yaml
findings:
  - severity: substantive
    category: polarity
    segments: ["sn6.1:9.2", "sn6.1:9.4"]
    quote: "有見後世罪過而生怖畏者，有不見後世罪過而生怖畏者。"
    issue: "底本為 appekacce paralokavajjabhayadassāvine viharante, appekacce na paralokavajjabhayadassāvine viharante，後項的 na 否定整個「見後世罪過之怖畏（danger/fear）」，意指不覺察、不畏懼後世與罪過。譯文將複合詞拆為「見……而生怖畏」後，僅以「不」否定「見」，使後句變成「不見後世罪過，卻生起怖畏」，完全顛倒了第二類眾生的極性。"
    suggestion: "將「怖畏」收入「見／不見」的否定範圍內，例如改作：「有見後世罪過為可怖者，有不見後世罪過為可怖者。」（或「有畏見後世罪過者，有不畏後世罪過者。」）"

  - severity: minor
    category: drift
    segments: ["sn6.1:6.1", "sn6.1:6.2"]
    quote: "昔於摩揭陀國現，\n有垢者思不淨法；"
    issue: "底本 Pāturahosi magadhesu pubbe, Dhammo asuddho samalehi cintito 中，第二句的「不淨法」正是第一句動詞「現（pāturahosi）」的主語。譯文把第二句改寫成主動句「有垢者思不淨法」，導致第一句「昔於摩揭陀國現」懸空無主語，兩句文法斷裂、主體不明。"
    suggestion: "保留「不淨法」作「現」的主語，例如：「昔現摩揭陀國中，\n垢者所思不淨法；」"

  - severity: minor
    category: drift
    segments: ["sn6.1:6.4"]
    quote: "願彼聞淨者覺法。"
    issue: "底本為 Suṇantu dhammaṁ vimalenānubuddhaṁ（願彼等聽聞無垢者所覺悟之法）。中文「聞淨者覺法」無被動標記時，極易直接讀成主謂賓結構「聽聞『淨者覺悟佛法』」，扭曲修飾關係；且 vimalena 改作「淨者」，也失去了與 6.2「有垢者」（samalehi）的直接對比。"
    suggestion: "明示「所覺」的被動領屬關係並呼應「無垢」，例如：「當聽無垢所覺法。」或「願聞無垢所覺法。」（若需保留第三人稱主語，可調整全偈人稱或作「彼當聞無垢覺法」以外不生歧義的句式，如「令彼聞無垢所覺」或「當聽無垢所覺法」。）"

  - severity: minor
    category: drift
    segments: ["sn6.1:11.1"]
    quote: "世尊已為我聽許說法。"
    issue: "底本為 katāvakāso khomhi bhagavatā dhammadesanāya（我已蒙世尊給予說法之機緣／允諾由世尊說法）。中文「聽許」常指「准許某人去做某事」，加上前面的「為我」，容易誤讀為「世尊已准許我（梵天）去說法」，說法主體產生歧義。"
    suggestion: "明確指出是「世尊應允自己說法」，例如：「世尊已聽我說法之請。」或「世尊已允我請，當為說法。」"

  - severity: style
    category: style
    segments: ["sn6.1:1.5", "sn6.1:1.6"]
    quote: "耽著欣喜。群生既樂著耽喜，斯事難見，所謂此緣性緣起"
    issue: "一、「耽著欣喜」及壓縮後的「樂著耽喜」用詞生硬，「耽喜」並非自然漢語詞彙，且將原屬「執著（ālaya）」的三個並列動詞折斷；二、底本 1.6 的 pāli 複述為與格（對喜樂執著的群生而言），改用「既……」把與格經歷者轉成因果從句後，下句「斯事難見」反而省去了「對誰難見」的關聯。"
    suggestion: "整理並列詞彙並維持「對誰難見」的指向，例如：「然此群生，樂於執著，愛著欣悅。於此樂著群生，斯事難見，所謂此緣性緣起」"

  - severity: style
    category: style
    segments: ["sn6.1:3.1", "sn6.1:3.2", "sn6.1:3.3", "sn6.1:3.4"]
    quote: "逆流甚精微，\n深細難得見；\n貪染者不見，\n暗聚所覆蔽。」"
    issue: "一、「精微」與「深細」語義與字根（微／細）重複，且首句「逆流甚精微」欠缺聯繫詞，讀來像在形容「逆流」本身精微，而非 2.4 的「此法」；二、二三句句尾連用「難得見」「不見」；三、末句「暗聚所覆蔽」置於「貪染者不見」之後，容易讓人一時誤判究竟是「此法」還是「貪染者」為暗聚所覆。"
    suggestion: "調整語序使「暗聚覆蔽」明確修飾貪染者，並避開同詞相撞，例如：「逆流極微奧，\n甚深難得窺；\n暗聚覆貪染，\n是故不能見。」"

  - severity: style
    category: style
    segments: ["sn6.1:7.3", "sn6.1:7.4", "sn6.1:7.5"]
    quote: "善慧普眼亦如是，\n登彼法所成殿堂，\n離憂請視陷憂眾，"
    issue: "「善慧普眼」將兩個呼格（sumedha、samantacakkhu）直接連綴成四字，宛如單一專名；又「離憂請視陷憂眾」將光桿「離憂」置於祈使動詞「請視」之前，易誤讀為連動祈使（「先離開憂愁，再請看……」），且「陷憂眾」過於壓縮。"
    suggestion: "明確區分呼格與「已離憂者」之主體身分，例如：「善慧、普眼當如是，\n登彼法所成殿堂，\n已離憂者視憂眾，」"

  - severity: style
    category: style
    segments: ["sn6.1:1.4"]
    quote: "非思量所及，微細，唯智者能知。"
    issue: "兩字詞「微細」單獨夾在兩個五字長句之間，使說理句氣斷裂、節奏頓挫，帶有逐詞對譯的痕跡。"
    suggestion: "將形容詞序列整合於長句之前，例如：「甚深難見、難悟，寂靜、微妙、微細，非思量所及，唯智者能知。」"

  - severity: style
    category: style
    segments: ["sn6.1:10.3"]
    quote: "自所善熟微妙法"
    issue: "以「善熟」譯 paguṇaṁ（「純熟、熟達」）不夠自然，「自所善熟」略顯生造翻譯腔。"
    suggestion: "改用更自然的漢語動賓／偏正搭配，例如：「久所熟達微妙法」或「己所熟習微妙法」。"

scores:
  fidelity: 3
  doctrine: 5
  terminology: 4
  style: 3
verdict: revise
summary: "全篇無教義污染且術語與筆記大體嚴謹，但 9.2 與 9.4 的「不見後世罪過而生怖畏」造成實質極性錯置，6.1–6.2、6.4 及 11.1 另有主語斷裂與施受歧義，部分詩行與散文句式亦需潤飾以臻自然。"
```
