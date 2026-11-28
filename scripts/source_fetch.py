#!/usr/bin/env python3
"""Fetch pinned source texts into sources/ and register them in sources/manifest.yaml.

  scripts/source_fetch.py pli sn22.59 sutta/sn/sn22
  scripts/source_fetch.py lzh sa34 sutta/sa/sa1-100
  scripts/source_fetch.py cbeta t210.9 T0210 雙要品      # one chapter of a CBETA work, via corpus/raw

Pali and SuttaCentral-segmented Chinese come from sc-data at the commit pinned in the manifest.
CBETA chapters are cut from corpus/raw (scripts/corpus_fetch.py) and keyed by CBETA line id.
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"


def manifest() -> dict:
    return yaml.safe_load((SRC / "manifest.yaml").read_text(encoding="utf-8"))


def save_manifest(m: dict) -> None:
    (SRC / "manifest.yaml").write_text(
        "# 底本清單。每筆都固定到上游 commit，供 provenance 追溯。\n"
        + yaml.safe_dump(m, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")


def get(url: str) -> bytes | None:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "changan/0.1"}), timeout=60) as r:
            return r.read()
    except Exception:
        return None


def fetch_sc(lang: str, uid: str, subdir: str) -> None:
    m = manifest()
    sha = m["upstream"]["sc-data"]["commit"]
    base = f"https://raw.githubusercontent.com/suttacentral/sc-data/{sha}/sc_bilara_data"
    edition = "pli/ms" if lang == "pli" else "lzh/sct"
    tag = "pli-ms" if lang == "pli" else "lzh-sct"
    root_rel = f"root/{edition}/{subdir}/{uid}_root-{tag}.json"
    data = get(f"{base}/{root_rel}")
    if data is None:
        sys.exit(f"not found: {root_rel}")
    (SRC / lang).mkdir(parents=True, exist_ok=True)
    root_file = f"{lang}/{uid}_root-{tag}.json"
    (SRC / root_file).write_bytes(data)
    entry = {"language": lang, "root": root_file, "upstream_path": f"sc_bilara_data/{root_rel}",
             "segments": len(json.loads(data))}
    if lang == "pli":
        entry["edition"] = "Mahāsaṅgīti Tipiṭaka (ms), via SuttaCentral bilara-data"
        var_rel = f"variant/pli/ms/{subdir}/{uid}_variant-pli-ms.json"
        v = get(f"{base}/{var_rel}")
        if v is not None:
            (SRC / f"pli/{uid}_variant-pli-ms.json").write_bytes(v)
            entry["variant"] = f"pli/{uid}_variant-pli-ms.json"
    else:
        entry["edition"] = "CBETA 文本，SuttaCentral 分段（sct）"
    m["texts"][uid] = entry
    save_manifest(m)
    print(f"{uid}: {entry['segments']} segments")


def fetch_cbeta_chapter(uid: str, work: str, head_contains: str) -> None:
    rows = []
    for f in sorted((ROOT / "corpus" / "raw" / work).glob("*.jsonl")):
        rows += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
    out, on = {}, False
    for r in rows:
        if r["kind"] == "head":
            on = head_contains in r["text"]
            if on:
                out[f"{uid}:title"] = r["text"]
            continue
        if on and r["kind"] in ("prose", "verse"):
            out[f"{uid}:{r['line']}"] = r["text"]
    if len(out) < 2:
        sys.exit(f"chapter not found: {work} {head_contains}")
    (SRC / "lzh").mkdir(parents=True, exist_ok=True)
    rel = f"lzh/{uid}_root-lzh-cbeta.json"
    (SRC / rel).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    m = manifest()
    m["texts"][uid] = {"language": "lzh", "root": rel, "edition": f"CBETA {work}〈{head_contains}〉（corpus/raw，CBETA API）",
                       "segments": len(out), "note": "以 CBETA 行號分段"}
    save_manifest(m)
    print(f"{uid}: {len(out)} lines")


if __name__ == "__main__":
    kind = sys.argv[1]
    if kind in ("pli", "lzh"):
        fetch_sc(kind, sys.argv[2], sys.argv[3])
    elif kind == "cbeta":
        fetch_cbeta_chapter(sys.argv[2], sys.argv[3], sys.argv[4])
