#!/usr/bin/env python3
"""Life Archive 仓库校验：Schema、虚构示例、一致性与内部链接。

用法：python scripts/validate.py [--root DIR] [--example DIR]
默认校验仓库根目录下的 schemas/ 与 examples/fictional-week/。
--example 可指向其他示例目录（故意失败用例即用此参数断言失败）。
退出码 0=全部通过，1=有失败项。
"""
import argparse
import json
import re
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from jsonschema import Draft202012Validator

FAILURES = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        FAILURES.append(name)


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--example", default=None, help="示例目录（默认 examples/fictional-week）")
    args = ap.parse_args()
    root = Path(args.root)
    example = Path(args.example) if args.example else root / "examples" / "fictional-week"

    # 1. JSON Schema 本身有效性 + 注册表（处理 $ref）
    schemas = {}
    for sp in sorted((root / "schemas").glob("*.schema.json")):
        try:
            schema = load_json(sp)
            Draft202012Validator.check_schema(schema)
            schemas[sp.name] = schema
            check(f"schema 有效: {sp.name}", True)
        except Exception as e:  # noqa: BLE001
            check(f"schema 有效: {sp.name}", False, str(e))
    # 内联跨文件 $ref（weekly-events -> event），避免额外依赖
    def inline_refs(node):
        if isinstance(node, dict):
            if set(node) == {"$ref"} and node["$ref"] in schemas:
                return schemas[node["$ref"]]
            return {k: inline_refs(v) for k, v in node.items()}
        if isinstance(node, list):
            return [inline_refs(v) for v in node]
        return node
    schemas = {k: inline_refs(v) for k, v in schemas.items()}

    def validate(instance, schema_name, label):
        v = Draft202012Validator(schemas[schema_name])
        errors = sorted(v.iter_errors(instance), key=lambda e: list(e.path))
        check(label, not errors, "; ".join(f"{list(e.path)}: {e.message}" for e in errors[:3]))
        return not errors

    # 2. 虚构示例数据校验
    events_doc = load_json(example / "events.json")
    manifest = load_json(example / "manifest.json")
    ledger = load_json(example / "run-ledger.json")
    validate(events_doc, "weekly-events.schema.json", "events.json 通过 weekly-events schema")
    validate(manifest, "manifest.schema.json", "manifest.json 通过 manifest schema")
    validate(ledger, "run-ledger.schema.json", "run-ledger.json 通过 run-ledger schema")

    events = events_doc.get("events", [])

    # 3. event_ref 唯一性
    refs = [e["event_ref"] for e in events]
    dup = [r for r, c in Counter(refs).items() if c > 1]
    check("event_ref 唯一", not dup, f"重复: {dup}")

    # 4. manifest 引用文件存在性（相对 manifest 所在目录）
    missing = [p["file"] for p in manifest.get("products", [])
               if not (example / p["file"]).exists()]
    check("manifest 引用文件均存在", not missing, f"缺失: {missing}")

    # 5. 事件数量与覆盖范围一致性
    check("event_count 与实际事件数一致",
          manifest.get("event_count") == len(events),
          f"manifest={manifest.get('event_count')} 实际={len(events)}")
    start = date.fromisoformat(manifest["period_start"])
    end = date.fromisoformat(manifest["period_end"])
    all_days = {(start + timedelta(days=i)).isoformat()
                for i in range((end - start).days + 1)}
    covered = set(manifest["coverage"]["days_covered"])
    missed = set(manifest["coverage"]["days_missing"])
    check("覆盖+缺失 = 周期全部日期且不重叠",
          covered | missed == all_days and not (covered & missed),
          f"covered={sorted(covered)} missing={sorted(missed)}")
    event_days = {e["event_date"] for e in events}
    check("事件日期均在周期内且落在覆盖日",
          event_days <= covered, f"事件日期: {sorted(event_days)}")
    src_counts = dict(Counter(e["source_ai"] for e in events))
    check("material_sources 与事件来源计数一致",
          manifest["coverage"]["material_sources"] == src_counts,
          f"manifest={manifest['coverage']['material_sources']} 实际={src_counts}")
    check("events/manifest/ledger 的 week 与周期一致",
          events_doc.get("week") == manifest.get("week") == ledger.get("week")
          and events_doc.get("period_start") == manifest.get("period_start")
          and events_doc.get("period_end") == manifest.get("period_end"))

    # 6. production/test 环境隔离
    envs = {events_doc.get("environment"), manifest.get("environment"),
            ledger.get("environment")} | {e.get("environment") for e in events}
    check("示例环境标识统一为 test 且 fictional=true",
          envs == {"test"} and events_doc.get("fictional") is True
          and manifest.get("fictional") is True and ledger.get("fictional") is True,
          f"envs={envs}")
    prod_refs = [p["file"] for p in manifest.get("products", [])
                 if p["status"] == "current" and "test" in p["file"].lower()
                 and manifest.get("environment") == "production"]
    check("production 清单不引用 test 产物", not prod_refs, str(prod_refs))

    # 7. 同类产物至多一个 current；superseded 必须指向更高版本
    currents = Counter(p["kind"] for p in manifest.get("products", [])
                       if p["status"] == "current")
    multi = {k: c for k, c in currents.items() if c > 1}
    check("每类产物至多一个 current", not multi, str(multi))
    bad_sup = [p["file"] for p in manifest.get("products", [])
               if p["status"] == "superseded"
               and not (p.get("superseded_by", 0) > p["version"])]
    check("superseded 产物标注更高 superseded_by", not bad_sup, str(bad_sup))

    # 8. 文档内部链接检查（相对链接指向存在的文件/目录）
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    broken = []
    for md in sorted(root.rglob("*.md")):
        if "tests" in md.parts:
            continue
        for target in link_re.findall(md.read_text(encoding="utf-8")):
            target = target.split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / target).exists():
                broken.append(f"{md.relative_to(root)} -> {target}")
    check("文档内部链接均有效", not broken, "; ".join(broken[:5]))

    print(f"\n{'全部通过' if not FAILURES else '失败项: ' + ', '.join(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
