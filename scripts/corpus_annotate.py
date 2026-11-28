#!/usr/bin/env python3
"""Run quote-verified style annotation on parallel translations (corpus/annotation_jobs.yaml).

For each job, the Kumārajīva chapter and its counterparts go to a worker with prompts/style-annotator.md.
Every quote in the output is checked verbatim (punctuation-insensitive) against the source chapter;
unverifiable observations are kept but flagged, and are not used as evidence.

Output: corpus/annotations/<job_id>/{output.yaml, meta.yaml}; prompt.md (contains CBETA text) is git-ignored.

Usage:
  scripts/corpus_annotate.py                # run all pending jobs, 3 in parallel
  scripts/corpus_annotate.py vima-01 vajra  # run selected jobs
  scripts/corpus_annotate.py --verify-only  # re-check quotes of finished jobs
"""
from __future__ import annotations

import concurrent.futures as cf
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from changan import agy_version, call_agy, extract_yaml  # noqa: E402

RAW = ROOT / "corpus" / "raw"
OUT = ROOT / "corpus" / "annotations"
PUNCT = re.compile(r"[\s，。；：？！、「」『』〔〕（）()《》〈〉—…·．.,;:?!\"'“”‘’]")


def chapters(work: str) -> list[dict]:
    """Split a work into chapters at head rows; text before the first head is dropped."""
    rows = []
    for f in sorted((RAW / work).glob("*.jsonl")):
        rows += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
    chs, cur = [], None
    for r in rows:
        if r["kind"] == "head":
            if "品" in r["text"] or not chs:
                cur = {"title": r["text"], "first_line": None, "text": ""}
                chs.append(cur)
            continue
        if r["kind"] not in ("prose", "verse"):
            continue
        if cur is None:
            cur = {"title": "(全經)", "first_line": None, "text": ""}
            chs.append(cur)
        cur["first_line"] = cur["first_line"] or r["line"]
        cur["text"] += r["text"]
    return chs


def chapter_text(work: str, chapter) -> tuple[str, str, str]:
    chs = chapters(work)
    if chapter == "all":
        return "全經", chs[0]["first_line"] if chs else "", "".join(c["text"] for c in chs)
    c = chs[int(chapter) - 1]
    return c["title"], c["first_line"], c["text"]


def norm(s: str) -> str:
    return PUNCT.sub("", s or "")


def verify(out: dict, texts: dict[str, str]) -> dict:
    """texts: translator -> chapter text. Marks each observation verified / not."""
    ok = bad = 0
    for o in out.get("observations") or []:
        k_ok = bool(o.get("quote_kumarajiva")) and norm(o["quote_kumarajiva"]) in norm(texts["羅什"])
        other = o.get("other_translator")
        if o.get("quote_other") and other:
            src = texts.get(other)
            o_ok = src is not None and norm(o["quote_other"]) in norm(src)
        else:
            o_ok = True  # nothing to check
        o["verified"] = bool(k_ok and o_ok)
        ok += o["verified"]
        bad += not o["verified"]
    return {"verified": ok, "unverified": bad}


def build(job: dict) -> tuple[str, dict, dict]:
    parts = [(ROOT / "prompts" / "style-annotator.md").read_text(encoding="utf-8")]
    texts, refs = {}, {}
    k = job["kumarajiva"]
    title, first, text = chapter_text(k["work"], k["chapter"])
    texts["羅什"] = text
    refs["羅什"] = {"work": k["work"], "chapter": title, "first_line": first, "chars": len(text)}
    parts.append(f"\n\n========== 鳩摩羅什譯（{k['work']}〈{title}〉）==========\n\n{text}\n")
    for o in job["others"]:
        t, f, x = chapter_text(o["work"], o["chapter"])
        texts[o["translator"]] = x
        refs[o["translator"]] = {"work": o["work"], "chapter": t, "first_line": f, "chars": len(x)}
        parts.append(f"\n\n========== {o['translator']}譯（{o['work']}〈{t}〉）==========\n\n{x}\n")
    parts.append("\n\n請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具。\n")
    return "".join(parts), texts, refs


def run_job(job: dict, model: str) -> str:
    d = OUT / job["id"]
    if (d / "output.yaml").exists():
        return f"{job['id']}: skip (done)"
    d.mkdir(parents=True, exist_ok=True)
    prompt, texts, refs = build(job)
    (d / "prompt.md").write_text(prompt, encoding="utf-8")
    res = call_agy(prompt, model, 1200)
    (d / "response.md").write_text(res.get("response") or "", encoding="utf-8")
    meta = {"job": job["id"], "model": model, "worker_runtime": {"tool": "agy", "version": agy_version()},
            "sources": refs, "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
            "duration_seconds": res.get("duration_seconds"), "usage": res.get("usage"), "status": res.get("status")}
    try:
        out = extract_yaml(res.get("response") or "")
        meta["verification"] = verify(out, texts)
        (d / "output.yaml").write_text(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000),
                                       encoding="utf-8")
    except Exception as e:  # keep the raw response for inspection
        meta["error"] = str(e)
    (d / "meta.yaml").write_text(yaml.safe_dump(meta, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return f"{job['id']}: {meta.get('verification') or meta.get('error')}"


def main():
    cfg = yaml.safe_load((ROOT / "corpus" / "annotation_jobs.yaml").read_text(encoding="utf-8"))
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    jobs = [j for j in cfg["jobs"] if not args or j["id"] in args]
    if "--verify-only" in sys.argv:
        for j in jobs:
            d = OUT / j["id"]
            if not (d / "output.yaml").exists():
                continue
            _, texts, _ = build(j)
            out = yaml.safe_load((d / "output.yaml").read_text(encoding="utf-8"))
            v = verify(out, texts)
            (d / "output.yaml").write_text(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000),
                                           encoding="utf-8")
            print(j["id"], v)
        return
    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        for msg in ex.map(lambda j: run_job(j, cfg["model"]), jobs):
            print(msg, flush=True)


if __name__ == "__main__":
    main()
