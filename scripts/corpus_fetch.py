#!/usr/bin/env python3
"""Fetch CBETA texts listed in corpus/manifest.yaml into corpus/raw/ (not tracked by git).

Each juan becomes one JSONL file: {"line": "T09n0262_p0010c16", "kind": "prose"|"verse"|"preface", "text": "..."}.
"head" = chapter/section titles. "preface" = text inside div-xu (prefaces by Chinese editors, e.g. 僧叡, 僧肇) — not translation, excluded from stats.
CBETA's modern punctuation is kept (it is editorial, not original; stats must say so).

Usage:
  scripts/corpus_fetch.py                 # fetch everything in the manifest (core, secondary, contrast)
  scripts/corpus_fetch.py T0262 T0475     # fetch selected works
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "corpus" / "raw"
API = "https://cbdata.dila.edu.tw/stable"
UA = "changan-corpus/0.1"


def get_json(path: str, **params) -> dict:
    url = f"{API}/{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # network hiccup: back off and retry
            if attempt == 3:
                raise
            print(f"  retry {attempt + 1}: {e}", file=sys.stderr)
            time.sleep(3 * (attempt + 1))


class JuanParser(HTMLParser):
    """Collect text of <span class="t" l=...> per CBETA line, marking verse (inside div.lg)."""

    def __init__(self, file_id: str):
        super().__init__(convert_charrefs=True)
        self.file_id = file_id
        self.stack: list[tuple[str, set]] = []  # (tag, classes)
        self.rows: dict[str, dict] = {}
        self.order: list[str] = []
        self.cur_line: str | None = None

    def _in(self, cls: str) -> bool:
        return any(cls in c for _, c in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = set((a.get("class") or "").split())
        self.stack.append((tag, classes))
        if tag == "span" and "t" in classes and a.get("l"):
            self.cur_line = f"{self.file_id}_p{a['l']}"

    def handle_endtag(self, tag):
        while self.stack:
            t, _ = self.stack.pop()
            if t == tag:
                break

    def handle_data(self, data):
        if not self.cur_line or not self._in("t"):
            return
        # skip headings, bylines, note anchors and other non-body text
        if self._in("byline") or self._in("noteAnchor") or self._in("juan"):
            return
        if self._in("div-xu"):
            kind = "preface"
        elif self._in("head"):
            kind = "head"          # chapter titles (品名), used for alignment, excluded from stats
        else:
            kind = "verse" if self._in("lg") else "prose"
        key = f"{self.cur_line}|{kind}"
        if key not in self.rows:
            self.rows[key] = {"line": self.cur_line, "kind": kind, "text": ""}
            self.order.append(key)
        self.rows[key]["text"] += data

    def result(self) -> list[dict]:
        out = []
        for k in self.order:
            r = self.rows[k]
            r["text"] = r["text"].strip()
            if r["text"] and not re.match(r"^No\. ?\d", r["text"]):  # Taishō catalogue header
                out.append(r)
        return out


def manifest_works() -> list[str]:
    m = yaml.safe_load((ROOT / "corpus" / "manifest.yaml").read_text(encoding="utf-8"))
    works = [w["work"] for tier in ("core", "secondary") for w in m["kumarajiva"][tier]]
    works += [w["work"] for w in m["contrast"]["parallel_translations"]]
    works += [w["work"] for w in m["contrast"]["agama_register"]]
    return works


def fetch_work(work: str, lock: dict) -> None:
    info = get_json("works", work=work)["results"][0]
    d = RAW / work
    d.mkdir(parents=True, exist_ok=True)
    juans = [int(j) for j in str(info["juan_list"]).split(",")]
    for j in juans:
        out = d / f"{j:03d}.jsonl"
        if out.exists() and out.stat().st_size > 0:
            continue
        res = get_json("juans", work=work, juan=j)
        p = JuanParser(info["file"])
        p.feed(res["results"][0])
        rows = p.result()
        out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        time.sleep(0.5)  # be polite to the CBETA API
    lock[work] = {
        "title": info["title"], "byline": info.get("byline"), "juans": len(juans),
        "cjk_chars": info.get("cjk_chars"), "uuid": info.get("uuid"),
    }
    print(f"{work} {info['title']}: {len(juans)} juan")


def main():
    works = sys.argv[1:] or manifest_works()
    RAW.mkdir(parents=True, exist_ok=True)
    lock_path = RAW / "manifest.lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8")) if lock_path.exists() else {}
    for w in works:
        try:
            fetch_work(w, lock)
        except Exception as e:
            print(f"{w}: FAILED {e}", file=sys.stderr)
        lock["_retrieved"] = dt.date.today().isoformat()
        lock_path.write_text(json.dumps(lock, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
