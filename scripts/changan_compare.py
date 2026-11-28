#!/usr/bin/env python3
"""Side-by-side comparison of two accepted versions of a unit (final/<a>.yaml vs final/<b>.yaml).

Usage: scripts/changan_compare.py sn56.11 final post-profile [--json out.json]
Writes units/<unit>/final/comparison.md (aligned blocks + change log); --json dumps the aligned blocks.
"""
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from changan import reader_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def blocks(a, b, order):
    ia = ib = 0
    out = []
    while ia < len(a) and ib < len(b):
        ta, tb = [a[ia]], [b[ib]]
        ea, eb = a[ia]["segments"][-1], b[ib]["segments"][-1]
        while ea != eb:
            if order.index(ea) < order.index(eb):
                ia += 1; ta.append(a[ia]); ea = a[ia]["segments"][-1]
            else:
                ib += 1; tb.append(b[ib]); eb = b[ib]["segments"][-1]
        s, e = ta[0]["segments"][0].split(":")[1], ea.split(":")[1]
        out.append({"ref": s if s == e else f"{s}–{e}", "a": [reader_text(x["text"]) for x in ta],
                    "b": [reader_text(x["text"]) for x in tb]})
        ia += 1; ib += 1
    return out


def main():
    unit, na, nb = sys.argv[1:4]
    d = ROOT / "units" / unit / "final"
    A = yaml.safe_load((d / f"{na}.yaml").read_text(encoding="utf-8"))
    B = yaml.safe_load((d / f"{nb}.yaml").read_text(encoding="utf-8"))
    order = [s for p in A["passages"] for s in p["segments"]]
    bl = blocks(A["passages"], B["passages"], order)
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(bl, ensure_ascii=False), encoding="utf-8")
    L = [f"# {unit}：{na} 與 {nb} 對照", "", f"- **{na}**：{A.get('label','')}（rules {A['versions']['rules']} · lexicon {A['versions']['lexicon']}）",
         f"- **{nb}**：{B.get('label','')}（rules {B['versions']['rules']} · lexicon {B['versions']['lexicon']}）",
         "- 讀者版本不顯示底本省略（…pe…）的展開標記；標記保留在 YAML。", "", "## 一、逐段對照", "", f"| 段落 | {na} | {nb} |", "|---|---|---|"]
    for x in bl:
        L.append(f"| {x['ref']} | {'<br><br>'.join(x['a'])} | {'<br><br>'.join(x['b'])} |")
    prof = B.get("lineage", {}).get("profile_pass")
    if prof:
        P = yaml.safe_load((ROOT / "units" / unit / "runs" / prof / "output.yaml").read_text(encoding="utf-8"))
        L += ["", "## 二、主要修改與依據", "", "### worker（profile pass）的修改", "",
              "| 段落 | 修改 | 規則 | profile | worker 說明 |", "|---|---|---|---|---|"]
        for c in P.get("changes") or []:
            L.append(f"| {c['segments'][0].split(':')[1]} | 「{c['before'][:28]}」→「{c['after'][:28]}」 | {c.get('rule')} | "
                     f"{c.get('profile') or '—'} | {c.get('why_better','')[:80]} |")
        L += ["", "worker 考慮過但決定不套用的規則：", ""]
        L += [f"- {c['rule']}（{c['segments'][0].split(':')[1]}）：{c['reason']}" for c in P.get("declined") or []]
    if B.get("coordinator_edits"):
        L += ["", "### coordinator 的最終修改", "", "| 修改 | 理由 | 語料證據 |", "|---|---|---|"]
        for e in B["coordinator_edits"]:
            L.append(f"| 「{e['from']}」→「{e['to']}」（{e['count']} 處） | {e['reason']} | {e.get('evidence') or '—'} |")
    (d / "comparison.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{len(bl)} blocks -> {d/'comparison.md'}")


if __name__ == "__main__":
    main()
