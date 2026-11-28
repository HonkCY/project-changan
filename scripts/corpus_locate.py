#!/usr/bin/env python3
"""Find the CBETA line id where a quote starts (punctuation-insensitive).

Usage: scripts/corpus_locate.py T0475 "此可患厭，當樂佛身"
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUNCT = re.compile(r"[\s，。；：？！、「」『』〔〕（）()《》〈〉—…·．.,;:?!\"'“”‘’]")


def locate(work: str, quote: str) -> str | None:
    rows = []
    for f in sorted((ROOT / "corpus" / "raw" / work).glob("*.jsonl")):
        rows += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
    rows = [r for r in rows if r["kind"] in ("prose", "verse")]
    text, starts = "", []
    for r in rows:
        t = PUNCT.sub("", r["text"])
        starts.append((len(text), r["line"]))
        text += t
    i = text.find(PUNCT.sub("", quote))
    if i < 0:
        return None
    return [lid for s, lid in starts if s <= i][-1]


if __name__ == "__main__":
    print(locate(sys.argv[1], sys.argv[2]))
