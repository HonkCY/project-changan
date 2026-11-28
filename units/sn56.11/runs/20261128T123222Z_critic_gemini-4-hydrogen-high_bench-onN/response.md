```yaml
findings:
  - severity: substantive
    category: drift
    segments:
      - "sn56.11:12.2"
      - "sn56.11:12.4"
      - "sn56.11:12.5"
      - "sn56.11:12.6"
      - "sn56.11:12.7"
      - "sn56.11:12.8"
      - "sn56.11:12.9"
      - "sn56.11:12.11"
    quote: "「世尊已於波羅奈的仙人住處鹿野苑轉此無上法輪，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉。」"
    issue: "底本 etaṁ ... dhammacakkaṁ pavattitaṁ appaṭivattiyaṁ samaṇena vā brāhmaṇena vā ... kenaci vā lokasmin 中，appaṭivattiyaṁ 修飾主語 dhammacakkaṁ（法輪不可被逆轉），samaṇena 等為工具格施事者。Layer C 將前句改為主動句後，「法輪」退為受詞，後句逕作「沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可逆轉」，在漢語句法中使施事者居於「不可＋動詞」的受事主語位置，語義成為「沙門等人皆不能被逆轉」，造成施事與受事錯置（spec §8 Fidelity），亦偏離 lexicon 對 appaṭivattiya「無人能使之逆轉」之定義。"
    suggestion: "明確維持「無上法輪」為不可逆轉之受事，例如改為：「世尊已於波羅奈仙人住處鹿野苑轉此無上法輪，沙門、婆羅門、天、魔、梵天，或世間任何人，皆不可使之逆轉。」（或「此無上法輪……非沙門、婆羅門、天、魔、梵天，或世間任何人所能逆轉，實不可逆轉。」）"

  - severity: minor
    category: drift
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
    quote: "諸比丘，『這是苦聖諦』，我於先前未曾聽聞之法，眼生起，智生起，慧生起，明生起，光生起。"
    issue: "底本 ‘...’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi 中，引語標示眼智生起之內容／所緣，與格／屬格 me 標示生起之歸屬。Layer C 刪去 Layer B 的「關於」與「對……而言」後未補適當虛詞，導致：(1) 引語『這是……』與後句缺乏句法聯繫而孤立；(2)「我」懸置於「於先前未曾聽聞之法，眼生起」之前，語氣斷裂且領屬關係不清。"
    suggestion: "在不新增命題的前提下補回句法關聯，例如：「諸比丘，就『這是苦聖諦』，於先前未曾聽聞之法，眼於我生起，智生起，慧生起，明生起，光生起。」（並同步調整 5.2、6.2、7.2、8.2 之 peyyāla 展開句）"

  - severity: minor
    category: terminology
    segments:
      - "sn56.11:11.2"
    quote: "「凡為集法、有生起之性者，一切皆為滅法、有滅去之性。」"
    issue: "底本 yaṁ kiñci samudayadhammaṁ sabbaṁ taṁ nirodhadhamman 每半句僅有一複合形容詞。Layer C 將 lexicon 的 canonical（「集法」「滅法」）與 variant（「有生起之性」「有滅去之性」）以頓號並列於正文中，造成同義疊加與冗贅（違背 spec §3.1 Compression），且並列形式易使未習術語之讀者誤以為「集法」與「有生起之性」為兩項不同性質（違背 spec §3.3 Clarity）。"
    suggestion: "依 R4 二擇一：若保留 canonical「集法」「滅法」，應譯為「凡為集法者，一切皆為滅法」，另以譯注說明「凡有生起之性者，皆有滅去之性」；若為使正文一讀即明而依 R4 但書採 lexicon variants，則作「凡有生起之性者，一切皆有滅去之性」並於 notes／deviations 記明理由（或交 coordinator 裁決）。"

  - severity: minor
    category: drift
    segments:
      - "sn56.11:10.3"
    quote: "『我有不動解脫，此是最後生，今無再有。』"
    issue: "底本 akuppā me vimutti 為判斷述語結構（「不可動搖的是我的解脫」），句義重心在解脫之不可動搖性；Layer C 改為「我有不動解脫」，將述語轉為「擁有」義，輕微偏移原句斷言焦點，亦帶現代翻譯腔。"
    suggestion: "在不增譯動詞下維持判斷結構，例如「『我之解脫，乃不動解脫，此是最後生，今無再有。』」或「『我的是不動解脫，此是最後生，今無再有。』」"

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
    issue: "依 rules R1，Layer B 與 Canonical Translation 皆須在展開 …pe… 的段落於 notes 記下 `peyyala_expanded_from: <完整句式所在的 segment id>`。待審 Layer C 雖已以〔 〕標出展開文字，但未隨段保留任何 `peyyala_expanded_from` 溯源紀錄（spec §10）。"
    suggestion: "於上述各展開段落補附 `notes: peyyala_expanded_from: ...`（4.10 對應 sn56.11:3.3；5.2/6.2/7.2/8.2 分別對應 5.1/6.1/7.1/8.1；12.5–12.10 對應 12.3, 12.4）。"

  - severity: style
    category: style
    segments:
      - "sn56.11:11.1"
    quote: "又，這篇解說正宣說之際"
    issue: "底本 Imasmiñca pana veyyākaraṇasmiṁ bhaññamāne 指口頭宣說（bhaññamāne）之解說；量詞「篇」專屬書寫文本，與口誦／說法脈絡不合，且白話「這篇」與文言「之際」語體不諧。"
    suggestion: "改為「又，此解說正宣說之際」或「又，方說此解說時」。"

  - severity: style
    category: style
    segments:
      - "sn56.11:9.1"
      - "sn56.11:10.1"
      - "sn56.11:10.2"
    quote: "諸比丘，只要我於這四聖諦如是三轉十二行相的如實知見尚未完全清淨，諸比丘，在那期間，我便未曾於有諸天、魔、梵天之世間，及有沙門、婆羅門、諸天與人之眾生中，宣稱『我已現證覺悟無上正等覺』。"
    issue: "多處保留 Layer B 的歐化長句骨架與直譯語序（spec §2 Layer C、§3.1–3.2、§8 Style）：9.1 與 10.1 皆以單句壓縮長串「只要……尚未……，在那期間……」／「當……已……」及「於有……之世間，及有……之眾生中」等繁複定語，缺乏古典漢語的動詞中心節奏與可誦停頓；10.2「智與見於我生起」亦屬直譯倒裝。"
    suggestion: "依 Layer B 語義重新組織漢語句法與停頓，例如將 9.1 調整為：「諸比丘，若我於此四聖諦，如是三轉十二行相之如實知見猶未清淨，則於有天、魔、梵之世間，有沙門、婆羅門、天、人之眾生中，我終不自稱『已現證覺悟無上正等覺』。」（並相應潤飾 10.1 及 10.2「又，我生起智與見：」／「又，智與見生焉：」）。"

  - severity: style
    category: style
    segments:
      - "sn56.11:1.1"
      - "sn56.11:12.2"
      - "sn56.11:13.2"
    quote: "超越諸天的天之威德。"
    issue: "全篇白話與文言夾雜、保留直譯助詞「的」，如「波羅奈的仙人住處鹿野苑」（1.1、12.2 等）、「這二邊」「這八支聖道」「這十千世界」，以及 13.2「超越諸天的天之威德」將「的」與「之」並置且連用兩「天」字，拗口且有明顯翻譯腔。"
    suggestion: "統一語體為清朗克制之淺近文言／經典漢語，如將「波羅奈的仙人住處鹿野苑」作「波羅奈仙人住處鹿野苑」，「這＋名詞」視脈絡改「此」，「超越諸天的天之威德」在維持詞義下微調「天之威德」之銜接（例如「諸天威德無能及者」或與 coordinator 確認 provisional 詞「天之威德」改作「諸天威德」）。"

scores:
  fidelity: 3
  doctrine: 5
  terminology: 4
  style: 3
verdict: revise
summary: "義理純淨且核心術語多依循 lexicon，無後世教義倒灌；但 12.2 等段因改為主動句導致「皆不可逆轉」出現施受錯置的實質語義問題，5.1–8.3 刪詞造成句法斷裂、11.2 疊加 canonical 與 variant、peyyāla 溯源標記遺漏，且整體仍多沿襲 Layer B 之歐化句構與翻譯腔，建議退回修訂。"
```
