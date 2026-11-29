#!/usr/bin/env python3
"""長安 pipeline 工具：組 prompt、呼叫 agy worker、保存帶 provenance 的輸出。

用法：
  scripts/changan.py run literal  --unit sn56.11 --model gemini-4-hydrogen-high
  scripts/changan.py run literary --unit sn56.11 --model ... --layer-b <run_id>
  scripts/changan.py run critic   --unit sn56.11 --model ... --target <run_id> [--layer-b <run_id>]
  scripts/changan.py run revise   --unit sn56.11 --model ... --target <layer_c_run> --critic <critic_run> --layer-b <run_id>
  scripts/changan.py run profile  --unit sn56.11 --model ... --target final --layer-b <run_id>
  scripts/changan.py check <run_id> --unit sn56.11      # 重新驗證既有輸出
  scripts/changan.py render <run_id> --unit sn56.11     # 印出可讀譯文

每次 run 存在 units/<unit>/runs/<run_id>/：
  prompt.md   送給 worker 的完整 prompt
  response.md worker 原始回覆
  output.yaml 解析後的結構化輸出（解析失敗則無）
  meta.yaml   provenance：模型、版本、輸入、git 狀態、用量、驗證結果
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ROLES = ("literal", "literary", "critic", "revise", "profile")
LITERARY_ROLES = ("literary", "revise", "profile")


# ── 讀取專案資料 ────────────────────────────────────────────

def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def unit_dir(unit: str) -> Path:
    return ROOT / "units" / unit


def run_dir(unit: str, run_id: str) -> Path:
    d = unit_dir(unit) / "runs" / run_id
    if not d.is_dir():
        sys.exit(f"找不到 run：{d}")
    return d


def source_segments(text_id: str) -> tuple[dict, dict]:
    manifest = load_yaml(ROOT / "sources" / "manifest.yaml")
    entry = manifest["texts"][text_id]
    root = json.loads((ROOT / "sources" / entry["root"]).read_text(encoding="utf-8"))
    variants = {}
    if entry.get("variant"):
        raw = json.loads((ROOT / "sources" / entry["variant"]).read_text(encoding="utf-8"))
        variants = {k: v.strip() for k, v in raw.items() if v.strip()}
    return {k: v.strip() for k, v in root.items()}, variants


def versions() -> dict:
    lex = load_yaml(ROOT / "lexicon" / "lexicon.yaml")
    rules_text = (ROOT / "rules" / "operational-rules.md").read_text(encoding="utf-8")
    m = re.search(r"rules v([\d.]+)", rules_text)
    spec_text = (ROOT / "spec.md").read_text(encoding="utf-8")
    sm = re.search(r"Core Spec v([\d.]+)", spec_text)
    return {
        "spec": sm.group(1) if sm else None,
        "rules": m.group(1) if m else None,
        "lexicon": str(lex.get("version")),
    }


def git_state() -> dict:
    def git(*args):
        r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None
    return {"commit": git("rev-parse", "HEAD"), "dirty": bool(git("status", "--porcelain"))}


# ── 組 prompt ──────────────────────────────────────────────

def reader_text(text: str) -> str:
    """Reader-facing text: drop the 〔 〕 peyyāla markers (kept only in YAML, rules R1)."""
    return re.sub(r"[〔〕]", "", text)


def write_reader_md(unit: str, name: str) -> Path:
    """Render units/<unit>/final/<name>.yaml as a clean reader Markdown file."""
    d = load_yaml(unit_dir(unit) / "final" / f"{name}.yaml")
    md = [f"# 轉法輪經（{unit.upper().replace('SN', 'SN ')}）— {d.get('label', name)}" if unit.startswith("sn56.11")
          else f"# {unit} — {d.get('label', name)}", "",
          f"> rules {d['versions']['rules']} · lexicon {d['versions']['lexicon']}。出處、展開標記與審查紀錄見 `{name}.yaml` 與 `decisions.yaml`。", ""]
    md += [reader_text(p["text"]).strip() + "\n" for p in d["passages"]]
    if d.get("notes"):
        md += ["---", "", "## 譯注", ""] + [f"- （{', '.join(n['segments'])}）{n['note']}" for n in d["notes"]]
    out = unit_dir(unit) / "final" / f"{name}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    return out


def target_output(unit: str, target: str) -> str:
    """Output YAML of a run, or of an accepted text (target 'final' or 'final:<name>')."""
    if target == "final" or target.startswith("final:"):
        name = target.split(":", 1)[1] if ":" in target else "final"
        d = load_yaml(unit_dir(unit) / "final" / f"{name}.yaml")
        keep = {k: d[k] for k in ("passages", "notes") if k in d}
        return yaml.safe_dump(keep, allow_unicode=True, sort_keys=False, width=1000)
    return (run_dir(unit, target) / "output.yaml").read_text(encoding="utf-8")


Q1_CRITIC_BRIEF = """這份譯文刻意合併了口傳公式性的重複（docs/phase0-kumarajiva-corpus.md Q1），下方列出每一處合併。
spec §4「保留所有重複」在這裡**暫停適用**，不要因為重複被合併就判為 omission 或 peyyala 問題。
請改為逐處檢查：
1. 語義壓縮（不允許）：合併後，底本的每一個命題是否仍在譯文中可辨認？是否有某一項的謂語、否定、條件、主體因合併而消失或混淆？
2. 合併後讀者能否無歧義地還原每一項（例如「亦如是」所承接的範圍是否清楚）？
3. 被合併的重複是否其實帶有論證、修辭或教學功能（對比、遞進、問答推進），而不只是口傳記憶用？
每處合併都要在 issues 裡給出結論（沒有問題也寫一條 severity: minor、category: coverage 的確認），並在 suggestion 說明是否建議保留完整版。"""


def target_compressions(unit: str, target: str) -> list:
    if target == "final" or target.startswith("final:"):
        name = target.split(":", 1)[1] if ":" in target else "final"
        return load_yaml(unit_dir(unit) / "final" / f"{name}.yaml").get("compressions") or []
    return []


def target_role(unit: str, target: str) -> str:
    if target == "final" or target.startswith("final:"):
        return "literary"
    return load_yaml(run_dir(unit, target) / "meta.yaml")["role"]


def fmt_source(segs: dict, variants: dict) -> str:
    lines = []
    for k, v in segs.items():
        lines.append(f"{k}\t{v}")
        if k in variants:
            lines.append(f"    [異讀] {variants[k]}")
    return "\n".join(lines)


def section(title: str, body: str) -> str:
    return f"\n\n========== {title} ==========\n\n{body.strip()}\n"


def build_prompt(role: str, unit: str, layer_b: str | None, target: str | None,
                 critic: str | None = None) -> tuple[str, dict]:
    u = load_yaml(unit_dir(unit) / "unit.yaml")
    segs, variants = source_segments(u["source"]["text"])
    inputs: dict = {"source": u["source"]["text"]}

    parts = [(ROOT / "prompts" / f"{role}.md").read_text(encoding="utf-8")]
    parts.append(section("長安計畫 spec（必須遵守）", (ROOT / "spec.md").read_text(encoding="utf-8")))
    parts.append(section("操作細則 rules", (ROOT / "rules" / "operational-rules.md").read_text(encoding="utf-8")))
    parts.append(section("術語表 lexicon", (ROOT / "lexicon" / "lexicon.yaml").read_text(encoding="utf-8")))
    profile = ROOT / "docs" / "kumarajiva-style-profile.md"
    if role in LITERARY_ROLES + ("critic",) and profile.exists():
        parts.append(section("鳩摩羅什 style profile（只學寫法，不學義理）", profile.read_text(encoding="utf-8")))
        inputs["style_profile"] = "docs/kumarajiva-style-profile.md"
        bank = ROOT / "docs" / "kumarajiva-pattern-bank.md"
        if bank.exists():
            parts.append(section("羅什句型庫（遇到這些公式時的預設寫法）", bank.read_text(encoding="utf-8")))
            inputs["pattern_bank"] = "docs/kumarajiva-pattern-bank.md"
    parts.append(section(f"底本 {u['source']['text']}（巴利，segment id<TAB>原文）", fmt_source(segs, variants)))

    if role in ("literal", "critic"):
        for p in u.get("parallels", []):
            if p.get("available"):
                psegs, _ = source_segments(p["id"])
                parts.append(section(f"平行經 {p['id']} {p['title']}（僅作證據，不得譯入）",
                                     "\n".join(f"{k}\t{v}" for k, v in psegs.items())))
                inputs.setdefault("parallels", []).append(p["id"])

    if role == "literary":
        if not layer_b:
            sys.exit("literary 需要 --layer-b")
        parts.append(section(f"Layer B 語義基線（run {layer_b}）",
                             (run_dir(unit, layer_b) / "output.yaml").read_text(encoding="utf-8")))
        inputs["layer_b"] = layer_b

    if role == "profile":
        if not (target and layer_b):
            sys.exit("profile 需要 --target 與 --layer-b")
        parts.append(section(f"Layer B 語義基線（run {layer_b}）",
                             (run_dir(unit, layer_b) / "output.yaml").read_text(encoding="utf-8")))
        parts.append(section(f"待重潤的 pre-profile baseline（{target}）", target_output(unit, target)))
        dec = unit_dir(unit) / "decisions.yaml"
        if dec.exists():
            parts.append(section("人類審閱與 coordinator 裁定（decisions.yaml）", dec.read_text(encoding="utf-8")))
        inputs.update({"layer_b": layer_b, "target": target})

    if role == "revise":
        if not (target and critic and layer_b):
            sys.exit("revise 需要 --target、--critic、--layer-b")
        parts.append(section(f"Layer B 語義基線（run {layer_b}）",
                             (run_dir(unit, layer_b) / "output.yaml").read_text(encoding="utf-8")))
        parts.append(section(f"待修潤的 Layer C（{target}）", target_output(unit, target)))
        parts.append(section(f"審查報告（run {critic}）",
                             (run_dir(unit, critic) / "output.yaml").read_text(encoding="utf-8")))
        dec = unit_dir(unit) / "decisions.yaml"
        if dec.exists():
            parts.append(section("人類審閱與 coordinator 裁定（decisions.yaml）", dec.read_text(encoding="utf-8")))
        inputs.update({"layer_b": layer_b, "target": target, "critic": critic})

    if role == "critic":
        if not target:
            sys.exit("critic 需要 --target")
        trole = target_role(unit, target)
        kind = "Layer C 文學譯文" if trole in LITERARY_ROLES else "Layer B 語義譯文"
        if layer_b and trole in LITERARY_ROLES:
            parts.append(section(f"參考：Layer B 語義基線（run {layer_b}）",
                                 (run_dir(unit, layer_b) / "output.yaml").read_text(encoding="utf-8")))
            inputs["layer_b"] = layer_b
        parts.append(section(f"待審譯文：{kind}（{target}）", target_output(unit, target)))
        comps = target_compressions(unit, target)
        if comps:
            parts.append(section("Q1 研究：本譯文是公式壓縮候選（審查方式改變）", Q1_CRITIC_BRIEF + "\n\n"
                                 + yaml.safe_dump(comps, allow_unicode=True, sort_keys=False, width=1000)))
            inputs["q1_compressions"] = [c["id"] for c in comps]
        inputs["target"] = target
        inputs["target_role"] = trole

    parts.append("\n\n請依你的角色說明完成任務，只輸出一個 ```yaml 區塊。不要使用任何工具，不要讀寫檔案。\n")
    return "".join(parts), inputs


# ── 呼叫 agy ───────────────────────────────────────────────

def call_agy(prompt: str, model: str, timeout_s: int) -> dict:
    msg = json.dumps({"event": "user", "message": {"content": prompt}}, ensure_ascii=False)
    with tempfile.TemporaryDirectory(prefix="changan-worker-") as cwd:  # 空目錄，worker 看不到 repo
        r = subprocess.run(
            ["agy", "--model", model, "--input-format", "stream-json",
             "--output-format", "stream-json", "--print", "", "--sandbox",
             "--print-timeout", f"{timeout_s}s"],
            input=msg, capture_output=True, text=True, cwd=cwd, timeout=timeout_s + 120,
        )
    result = None
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("event") == "result":
            result = ev["result"]
    if result is None:
        result = {"status": "ERROR", "error": (r.stderr or r.stdout)[-2000:], "response": ""}
    return result


def agy_version() -> str | None:
    r = subprocess.run(["agy", "--version"], capture_output=True, text=True)
    return r.stdout.strip() or None


# ── 解析與驗證 ─────────────────────────────────────────────

PAIRED_QUOTES = re.compile(r'^(\s*[\w-]+:\s*)"([^"\n]*)"\s*[/／]\s*"([^"\n]*)"\s*$', re.M)


def extract_yaml(text: str):
    blocks = re.findall(r"```ya?ml\s*\n(.*?)```", text, flags=re.S)
    body = max(blocks, key=len) if blocks else text
    try:
        return yaml.safe_load(body)
    except yaml.YAMLError:
        # workers quoting two verse lines write  key: "a" / "b"  — join them into one string
        return yaml.safe_load(PAIRED_QUOTES.sub(lambda m: f'{m.group(1)}"{m.group(2)} / {m.group(3)}"', body))


def validate(role: str, out, seg_ids: list[str]) -> list[str]:
    errs = []
    if not isinstance(out, dict):
        return ["輸出不是 YAML mapping"]
    if role == "literal":
        got = [s.get("id") for s in out.get("segments") or []]
        if got != seg_ids:
            missing = [i for i in seg_ids if i not in got]
            extra = [i for i in got if i not in seg_ids]
            errs.append(f"segment 不一致：缺 {missing[:10]}，多 {extra[:10]}，或順序不同")
        for s in out.get("segments") or []:
            if not (s.get("text") or "").strip():
                errs.append(f"{s.get('id')} 譯文空白")
    elif role in LITERARY_ROLES:
        covered = []
        for p in out.get("passages") or []:
            covered.extend(p.get("segments") or [])
            if not (p.get("text") or "").strip():
                errs.append(f"passage {p.get('segments')} 譯文空白")
        if covered != seg_ids:
            missing = [i for i in seg_ids if i not in covered]
            dup = sorted({i for i in covered if covered.count(i) > 1})
            errs.append(f"passage 覆蓋不正確：缺 {missing[:10]}，重複 {dup[:10]}，或順序不同")
    elif role == "critic":
        if out.get("verdict") not in ("pass", "revise", "escalate"):
            errs.append(f"verdict 無效：{out.get('verdict')}")
        if not isinstance(out.get("findings"), list):
            errs.append("findings 不是清單")
    return errs


# ── 指令 ───────────────────────────────────────────────────

def cmd_run(a):
    prompt, inputs = build_prompt(a.role, a.unit, a.layer_b, a.target, a.critic)
    u = load_yaml(unit_dir(a.unit) / "unit.yaml")
    seg_ids = list(source_segments(u["source"]["text"])[0].keys())

    now = dt.datetime.now(dt.timezone.utc)
    run_id = f"{now:%Y%m%dT%H%M%SZ}_{a.role}_{a.model}" + (f"_{a.tag}" if a.tag else "")
    d = unit_dir(a.unit) / "runs" / run_id
    d.mkdir(parents=True)
    (d / "prompt.md").write_text(prompt, encoding="utf-8")
    print(f"[{run_id}] 呼叫 {a.model}（prompt {len(prompt)} 字元）…", flush=True)

    res = call_agy(prompt, a.model, a.timeout)
    response = res.get("response") or ""
    (d / "response.md").write_text(response, encoding="utf-8")

    out, errs = None, []
    if res.get("status") != "SUCCESS":
        errs.append(f"agy 失敗：{res.get('error')}")
    else:
        try:
            out = extract_yaml(response)
            errs = validate(a.role, out, seg_ids)
        except yaml.YAMLError as e:
            errs.append(f"YAML 解析失敗：{e}")
    if out is not None:
        (d / "output.yaml").write_text(
            yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")

    meta = {
        "run_id": run_id,
        "unit": a.unit,
        "role": a.role,
        "model": a.model,
        "worker_runtime": {"tool": "agy", "version": agy_version()},
        "versions": versions(),
        "inputs": inputs,
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "repo": git_state(),
        "timestamp": now.isoformat(),
        "duration_seconds": res.get("duration_seconds"),
        "usage": res.get("usage"),
        "agy_conversation_id": res.get("conversation_id"),
        "valid": not errs,
        "validation_errors": errs,
        "notes": a.note,
    }
    (d / "meta.yaml").write_text(yaml.safe_dump(meta, allow_unicode=True, sort_keys=False), encoding="utf-8")
    status = "OK" if not errs else "INVALID：" + "；".join(errs)
    print(f"[{run_id}] {status}")
    print(run_id)
    return 0 if not errs else 1


def cmd_check(a):
    d = run_dir(a.unit, a.run_id)
    meta = load_yaml(d / "meta.yaml")
    u = load_yaml(unit_dir(a.unit) / "unit.yaml")
    seg_ids = list(source_segments(u["source"]["text"])[0].keys())
    errs = validate(meta["role"], load_yaml(d / "output.yaml"), seg_ids)
    print("OK" if not errs else "\n".join(errs))
    return 0 if not errs else 1


def cmd_reparse(a):
    """Re-extract output.yaml from response.md (after parser fixes) and re-validate."""
    d = run_dir(a.unit, a.run_id)
    meta = load_yaml(d / "meta.yaml")
    u = load_yaml(unit_dir(a.unit) / "unit.yaml")
    seg_ids = list(source_segments(u["source"]["text"])[0].keys())
    out = extract_yaml((d / "response.md").read_text(encoding="utf-8"))
    errs = validate(meta["role"], out, seg_ids)
    (d / "output.yaml").write_text(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
    meta["valid"], meta["validation_errors"] = not errs, errs
    meta["notes"] = (meta.get("notes") or "") + " [reparsed after parser fix]"
    (d / "meta.yaml").write_text(yaml.safe_dump(meta, allow_unicode=True, sort_keys=False), encoding="utf-8")
    print("OK" if not errs else "\n".join(errs))
    return 0 if not errs else 1


def cmd_render(a):
    d = run_dir(a.unit, a.run_id)
    meta, out = load_yaml(d / "meta.yaml"), load_yaml(d / "output.yaml")
    if meta["role"] == "literal":
        for s in out["segments"]:
            print(f"{s['id']}\t{s['text']}")
    elif meta["role"] in LITERARY_ROLES:
        for p in out["passages"]:
            print(reader_text(p["text"]).strip(), end="\n\n")
        for n in out.get("notes") or []:
            print(f"〔譯注 {', '.join(n.get('segments') or [])}〕{n.get('note')}")
    else:
        print(yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run")
    r.add_argument("role", choices=ROLES)
    r.add_argument("--unit", required=True)
    r.add_argument("--model", required=True)
    r.add_argument("--layer-b")
    r.add_argument("--target")
    r.add_argument("--critic")
    r.add_argument("--tag")
    r.add_argument("--note")
    r.add_argument("--timeout", type=int, default=900)
    r.set_defaults(fn=cmd_run)

    for name, fn in (("check", cmd_check), ("render", cmd_render), ("reparse", cmd_reparse)):
        c = sub.add_parser(name)
        c.add_argument("run_id")
        c.add_argument("--unit", required=True)
        c.set_defaults(fn=fn)

    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
