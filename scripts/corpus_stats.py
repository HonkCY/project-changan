#!/usr/bin/env python3
"""Quantitative style metrics for the Kumārajīva corpus and contrast groups.

Reads corpus/raw/<work>/*.jsonl (from corpus_fetch.py) and the accepted Chang'an texts,
writes corpus/stats/metrics.json and corpus/stats/summary.md.

Caveat: clause/sentence boundaries come from CBETA's modern punctuation (editorial), applied
uniformly across the corpus, so comparisons between groups are meaningful but absolute
values are not Kumārajīva's own phrasing units.
"""
from __future__ import annotations

import json
import re
import statistics as st
import unicodedata
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "corpus" / "raw"
OUT = ROOT / "corpus" / "stats"

CLAUSE_SPLIT = re.compile(r"[，。；：？！]")
SENT_SPLIT = re.compile(r"[。？！；]")
QUOTES = re.compile(r"[「」『』〔〕（）()《》〈〉]")

FUNCTION_WORDS = list("之者也矣乎哉而則故所於于乃即皆亦其此是彼若如以為")
PRONOUNS = {"我": "我", "汝": "汝", "吾": "吾", "彼": "彼", "其": "其", "爾": "爾(不含爾時)"}
MARKERS = ["爾時", "是時", "復次", "所以者何", "何以故", "是故", "云何", "如是", "白佛言",
           "佛告", "乃至", "譬如", "當知", "何等", "何謂", "以是", "若", "則", "便", "即"]

# 術語選擇（同一概念的不同譯法），每十萬字出現次數
TERM_SETS = {
    "蘊／陰": ["五陰", "五受陰", "五盛陰", "五蘊", "五取蘊", "五眾"],
    "四諦": ["四聖諦", "四諦", "四真諦"],
    "八正道": ["八聖道", "八正道", "八直道", "八聖道分"],
    "正思惟／正志": ["正思惟", "正志", "正思"],
    "涅槃": ["涅槃", "泥洹", "般泥洹", "滅度"],
    "世尊": ["世尊", "眾祐", "天中天"],
    "眾生": ["眾生", "有情", "人物"],
    "阿羅漢": ["阿羅漢", "應真", "羅漢"],
    "比丘": ["比丘", "沙門"],
    "智慧": ["智慧", "般若", "明度"],
}


def is_cjk(ch: str) -> bool:
    return unicodedata.category(ch) == "Lo"


def load_work(work: str) -> dict[str, str]:
    prose, verse = [], []
    for f in sorted((RAW / work).glob("*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["kind"] in ("preface", "head"):
                continue  # Chinese editors' prefaces are not translation
            (verse if r["kind"] == "verse" else prose).append(r["text"])
    return {"prose": "".join(prose), "verse": "".join(verse)}


def load_changan() -> dict[str, dict[str, str]]:
    out = {}
    for f in sorted((ROOT / "units").glob("*/final/*.yaml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        text = "".join(p["text"] for p in d["passages"])
        text = re.sub(r"[〔〕]", "", text)
        label = d["unit"] if f.stem == "final" else f"{d['unit']}-{f.stem}"
        out[f"changan:{label}"] = {"prose": text, "verse": ""}
    return out


def clauses(text: str) -> list[str]:
    t = QUOTES.sub("", text)
    return [c for c in (x.strip() for x in CLAUSE_SPLIT.split(t)) if any(is_cjk(ch) for ch in c)]


def cjk_len(s: str) -> int:
    return sum(1 for ch in s if is_cjk(ch))


def metrics(prose: str, verse: str) -> dict:
    n = cjk_len(prose)
    all_cl = clauses(prose)
    list_cl = [c for c in all_cl if "、" in c]          # enumerations: not rhythm units
    cl = [cjk_len(c) for c in all_cl if "、" not in c]
    cl = [x for x in cl if x > 0]
    sents = [s for s in SENT_SPLIT.split(QUOTES.sub("", prose)) if cjk_len(s) > 0]
    sent_clauses = [len([c for c in CLAUSE_SPLIT.split(s) if cjk_len(c)]) for s in sents]

    # parallelism: adjacent equal-length clauses (>=3 chars) inside one sentence
    pairs = eq_pairs = runs3 = 0
    for s in sents:
        lens = [cjk_len(c) for c in re.split(r"[，：]", s) if cjk_len(c)]
        for a, b in zip(lens, lens[1:]):
            pairs += 1
            eq_pairs += (a == b and a >= 3)
        run = 1
        for a, b in zip(lens, lens[1:]):
            run = run + 1 if (a == b and a >= 3) else 1
            if run == 3:
                runs3 += 1

    dist = Counter(min(x, 9) for x in cl)
    per_k = lambda c: round(1000 * c / n, 2) if n else None  # noqa: E731
    per_10k = lambda c: round(10000 * c / n, 2) if n else None  # noqa: E731
    per_100k = lambda c: round(100000 * c / n, 1) if n else None  # noqa: E731

    pron = {}
    for ch, label in PRONOUNS.items():
        cnt = prose.count(ch) - (prose.count("爾時") if ch == "爾" else 0)
        pron[label] = per_k(cnt)

    vl = [cjk_len(x) for x in re.split(r"[，。；？！：、]", QUOTES.sub("", verse)) if cjk_len(x)]
    verse_dist = Counter(vl)
    return {
        "cjk_chars_prose": n,
        "cjk_chars_verse": cjk_len(verse),
        "clauses": len(cl),
        "clause_len_mean": round(st.mean(cl), 2) if cl else None,
        "clause_len_median": st.median(cl) if cl else None,
        "clause_len_dist_pct": {("9+" if k == 9 else str(k)): round(100 * v / len(cl), 1)
                                for k, v in sorted(dist.items())} if cl else {},
        "four_char_clause_pct": round(100 * dist.get(4, 0) / len(cl), 1) if cl else None,
        # CBETA editors rarely put a comma inside 4+4, so 8-char clauses are mostly two 4-char beats
        "four_beat_pct": round(100 * (dist.get(4, 0) + dist.get(8, 0)) / len(cl), 1) if cl else None,
        "list_clause_pct": round(100 * len(list_cl) / len(all_cl), 1) if all_cl else None,
        "sentence_clauses_mean": round(st.mean(sent_clauses), 2) if sent_clauses else None,
        "sentence_chars_mean": round(n / len(sents), 1) if sents else None,
        "parallel_adjacent_equal_pct": round(100 * eq_pairs / pairs, 1) if pairs else None,
        "parallel_runs3_per_1k_clauses": round(1000 * runs3 / len(cl), 1) if cl else None,
        "function_words_per_1k": {w: per_k(prose.count(w)) for w in FUNCTION_WORDS},
        "pronouns_per_1k": pron,
        "markers_per_10k": {m: per_10k(prose.count(m)) for m in MARKERS},
        "terms_per_100k": {k: {t: per_100k(prose.count(t)) for t in v} for k, v in TERM_SETS.items()},
        "verse_line_len_pct": {str(k): round(100 * v / len(vl), 1) for k, v in sorted(verse_dist.items())
                               if v / len(vl) >= 0.02} if vl else {},
    }


def groups() -> dict[str, list[str]]:
    m = yaml.safe_load((ROOT / "corpus" / "manifest.yaml").read_text(encoding="utf-8"))
    g = {
        "羅什-核心": [w["work"] for w in m["kumarajiva"]["core"]],
        "羅什-次要": [w["work"] for w in m["kumarajiva"]["secondary"]],
    }
    for w in m["contrast"]["parallel_translations"]:
        g.setdefault(f"對照-{w['translator']}", []).append(w["work"])
    for w in m["contrast"]["agama_register"]:
        g[f"阿含-{w['title']}"] = [w["work"]]
    return g


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    texts = {}
    for gname, works in groups().items():
        for w in works:
            if (RAW / w).is_dir():
                texts[w] = load_work(w)
    texts.update(load_changan())

    per_work = {w: metrics(t["prose"], t["verse"]) for w, t in texts.items()}
    per_group = {}
    for gname, works in groups().items():
        ws = [w for w in works if w in texts]
        per_group[gname] = metrics("".join(texts[w]["prose"] for w in ws),
                                   "".join(texts[w]["verse"] for w in ws))
        per_group[gname]["works"] = ws
    for k in texts:
        if k.startswith("changan:"):
            per_group[f"長安-{k.split(':')[1]}"] = per_work[k]

    # parallel translation length ratios (whole-text CJK chars, prose+verse)
    m = yaml.safe_load((ROOT / "corpus" / "manifest.yaml").read_text(encoding="utf-8"))
    k_of = {"法華": "T0262", "維摩": "T0475", "金剛": "T0235", "小品": "T0227", "阿彌陀": "T0366"}
    ratios = {}
    for w in m["contrast"]["parallel_translations"]:
        kw = k_of[w["group"]]
        tot = lambda x: per_work[x]["cjk_chars_prose"] + per_work[x]["cjk_chars_verse"]  # noqa: E731
        ratios.setdefault(w["group"], {"羅什": {"work": kw, "chars": tot(kw), "ratio": 1.0}})
        ratios[w["group"]][w["translator"]] = {"work": w["work"], "chars": tot(w["work"]),
                                               "ratio": round(tot(w["work"]) / tot(kw), 2)}

    data = {"note": "Clause/sentence boundaries follow CBETA modern punctuation.",
            "groups": per_group, "works": per_work, "parallel_length_ratio": ratios}
    (OUT / "metrics.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    write_summary(data)
    print(f"wrote {OUT/'metrics.json'} and summary.md ({len(per_work)} texts)")


def write_summary(d: dict) -> None:
    G = d["groups"]
    order = list(G.keys())
    L = ["# Corpus 計量摘要", "", "> 子句、句子以 CBETA 現代標點切分（編輯所加），各組一致，可互相比較，但不是羅什原本的斷句。", "> 子句長度統計排除含頓號的列舉子句；「四字節拍」= 4 字與 8 字子句合計（CBETA 很少在 4+4 中間斷句）。漢地僧人所撰序文已排除。", ""]
    L += ["## 句長與節奏（散文）", "",
          "| 組別 | 字數 | 子句均長 | 四字子句% | 四字節拍%（4+8） | 列舉子句% | 每句子句數 | 相鄰等長% | 三連等長/千子句 |", "|---|---|---|---|---|---|---|---|---|"]
    for g in order:
        x = G[g]
        L.append(f"| {g} | {x['cjk_chars_prose']:,} | {x['clause_len_mean']} | {x['four_char_clause_pct']} | "
                 f"{x['four_beat_pct']} | {x['list_clause_pct']} | "
                 f"{x['sentence_clauses_mean']} | {x['parallel_adjacent_equal_pct']} | {x['parallel_runs3_per_1k_clauses']} |")
    L += ["", "## 子句長度分布（%）", "", "| 組別 | " + " | ".join(["1", "2", "3", "4", "5", "6", "7", "8", "9+"]) + " |",
          "|---" * 10 + "|"]
    for g in order:
        dist = G[g]["clause_len_dist_pct"]
        L.append(f"| {g} | " + " | ".join(str(dist.get(k, 0)) for k in ["1", "2", "3", "4", "5", "6", "7", "8", "9+"]) + " |")
    L += ["", "## 虛詞（每千字）", "", "| 組別 | " + " | ".join(FUNCTION_WORDS) + " |", "|---" * (len(FUNCTION_WORDS) + 1) + "|"]
    for g in order:
        fw = G[g]["function_words_per_1k"]
        L.append(f"| {g} | " + " | ".join(str(fw[w]) for w in FUNCTION_WORDS) + " |")
    L += ["", "## 代詞（每千字）", "", "| 組別 | " + " | ".join(PRONOUNS.values()) + " |", "|---" * (len(PRONOUNS) + 1) + "|"]
    for g in order:
        pr = G[g]["pronouns_per_1k"]
        L.append(f"| {g} | " + " | ".join(str(v) for v in pr.values()) + " |")
    L += ["", "## 轉折與格式語（每萬字）", "", "| 組別 | " + " | ".join(MARKERS) + " |", "|---" * (len(MARKERS) + 1) + "|"]
    for g in order:
        mk = G[g]["markers_per_10k"]
        L.append(f"| {g} | " + " | ".join(str(mk[m]) for m in MARKERS) + " |")
    L += ["", "## 術語選擇（每十萬字）", ""]
    for k, variants in TERM_SETS.items():
        L += [f"**{k}**", "", "| 組別 | " + " | ".join(variants) + " |", "|---" * (len(variants) + 1) + "|"]
        for g in order:
            t = G[g]["terms_per_100k"][k]
            L.append(f"| {g} | " + " | ".join(str(t[v]) for v in variants) + " |")
        L.append("")
    L += ["## 同經異譯篇幅比（以羅什譯為 1.0）", "", "| 經 | 譯者 | 字數 | 比例 |", "|---|---|---|---|"]
    for grp, tr in d["parallel_length_ratio"].items():
        for name, v in tr.items():
            L.append(f"| {grp} | {name}（{v['work']}） | {v['chars']:,} | {v['ratio']} |")
    L += ["", "## 偈頌句長分布（%，僅列 ≥2%）", "", "| 組別 | 分布 |", "|---|---|"]
    for g in order:
        L.append(f"| {g} | {G[g]['verse_line_len_pct']} |")
    (OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
