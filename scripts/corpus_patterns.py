#!/usr/bin/env python3
"""Count formula renderings (corpus/pattern_probes.yaml) in the Kumārajīva corpus vs the Āgamas.

Writes corpus/stats/patterns.json: per formula, per probe: counts per group (per 100k chars)
and up to 3 Kumārajīva examples with CBETA line ids (core works preferred).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "corpus" / "raw"


def load(work: str):
    rows = []
    for f in sorted((RAW / work).glob("*.jsonl")):
        rows += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
    rows = [r for r in rows if r["kind"] in ("prose", "verse")]
    text, starts = "", []
    for r in rows:
        starts.append((len(text), r["line"]))
        text += r["text"]
    return text, starts


def line_at(starts, i):
    lo, hi = 0, len(starts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if starts[mid][0] <= i:
            lo = mid
        else:
            hi = mid - 1
    return starts[lo][1]


def main():
    m = yaml.safe_load((ROOT / "corpus" / "manifest.yaml").read_text(encoding="utf-8"))
    groups = {
        "羅什-核心": [w["work"] for w in m["kumarajiva"]["core"]],
        "羅什-次要": [w["work"] for w in m["kumarajiva"]["secondary"]],
        "長阿含": ["T0001"], "中阿含": ["T0026"], "雜阿含": ["T0099"],
    }
    texts = {w: load(w) for ws in groups.values() for w in ws if (RAW / w).is_dir()}
    size = {g: sum(len(texts[w][0]) for w in ws if w in texts) for g, ws in groups.items()}
    probes = yaml.safe_load((ROOT / "corpus" / "pattern_probes.yaml").read_text(encoding="utf-8"))
    out = {"group_chars": size, "formulas": []}
    for f in probes["formulas"]:
        fo = {k: f[k] for k in ("id", "name", "pali")}
        fo["probes"] = []
        for label, pat in f["probes"].items():
            rx = re.compile(pat)
            counts, examples = {}, []
            for g, ws in groups.items():
                n = 0
                for w in ws:
                    if w not in texts:
                        continue
                    text, starts = texts[w]
                    hits = list(rx.finditer(text))
                    n += len(hits)
                    if g.startswith("羅什") and len(examples) < 3:
                        for h in hits[:1]:
                            s = max(0, h.start() - 14)
                            examples.append({"work": w, "line": line_at(starts, h.start()),
                                             "context": text[s:h.end() + 18]})
                counts[g] = {"n": n, "per100k": round(100000 * n / size[g], 1) if size[g] else None}
            fo["probes"].append({"label": label, "regex": pat, "counts": counts, "examples": examples})
        out["formulas"].append(fo)
    p = ROOT / "corpus" / "stats" / "patterns.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {p}")


if __name__ == "__main__":
    main()
