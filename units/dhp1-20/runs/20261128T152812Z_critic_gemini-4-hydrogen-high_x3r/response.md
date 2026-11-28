```yaml
findings:
  - severity: substantive
    category: drift
    segments: ["dhp20:4"]
    quote: "正了知已心解脫"
    issue: "底本 sammappajāno suvimuttacitto 為兩個並列修飾主語的形容詞／分詞（「正了知者、心善解脫者」），並非如上句 pahāya（「斷除後」）的絕對分詞。譯作「正了知已心解脫」加入「已」字，平添了「先正了知、而後心解脫」的時間先後關係（spec §1.1、§8）；同時省略 suvimuttacitto 的 su-（「善」），削弱了「善解脫」的程度限定，亦與前文「善防護」「善住」「善密」「善修」的對稱斷裂。"
    suggestion: "改為「正知其心善解脫」（二二三停頓，既保留「正知」在先之序與「善」字，又無時間先後誤讀）。"
  - severity: style
    category: style
    segments: ["dhp9:3", "dhp10:3"]
    quote: "不具調與實／具足調與實"
    issue: "底本為 apeto damasaccena / upeto damasaccena（離／具調伏與諦實）。為湊五言二三停頓而將「調伏」「諦實」縮略為「調與實」，「調」單字多義，不看 notes 完全不知所指，屬為格律而製造晦澀，違反 spec §2 Layer C「不得為追求古雅而製造晦澀」及 §3.3「第一次讀就大致明白」。"
    suggestion: "依 R15 可採二一二停頓並換用自明字詞，如「無制亦無誠／自制且誠實」（或「不調亦無誠／自調且誠實」）。"
  - severity: style
    category: style
    segments: ["dhp17:1", "dhp17:2"]
    quote: "此世熱惱逝後惱，作惡之人二處惱"
    issue: "dhp15、16、18 的「憂愁／憂」「歡喜／喜」「欣悅／悅」節縮為單字後語義自足；但「熱惱」（tappati，兼含灼燒煎熬義）縮為單字「惱」後，在漢語中會讀成「煩惱、惱怒」，失去灼痛意象，讀來生硬且與下兩句「熱惱」脫節，須靠 notes 補救。"
    suggestion: "調整七言句內字數以保留完整「熱惱」，如「此世熱惱後熱惱，作惡二處皆熱惱」。"
  - severity: minor
    category: omission
    segments: ["dhp8:6"]
    quote: "風不摧石山"
    issue: "底本 vāto selaṁva pabbataṁ 含有明確喻詞 -va（「如」）。譯文省去「如」，使「魔不摧伏彼，風不摧石山」讀似兩個並列陳述句而非譬喻，亦破壞與前偈 dhp7:6「如風摧弱樹」的對稱。"
    suggestion: "改為「如風於石山」（承前句 dhp8:5「不摧伏」，與 dhp2:6「如影不相離」承前省動詞同一筆法），或調整 8:5–6 句法以同時容納「如」與「石山」。"
  - severity: minor
    category: terminology
    segments: ["dhp10:2"]
    quote: "善住於戒行"
    issue: "lexicon v0.5 已收錄 sīla 並定 canonical 為「戒」（無 variants）；譯文作「戒行」，未依 R4 採用「戒」，亦未於 notes 說明理由（且 new_terms 仍殘留 lexicon v0.5 已收錄之詞條）。"
    suggestion: "改為「善住於諸戒」（兼顧底本 sīlesu 之複數），並同步清理 new_terms 中已收入 lexicon v0.5 的詞條。"
scores:
  fidelity: 4
  doctrine: 5
  terminology: 4
  style: 4
verdict: revise
summary: "整體韻律清朗、義理謹嚴，多數偈頌已具自然可誦之漢文氣息；惟 dhp20:4「正了知已心解脫」改變時間關係且漏譯「善」字，dhp9–10「調與實」與 dhp17 單字「惱」為遷就格律而損及明晰度，建議修訂上述數處。"
```
