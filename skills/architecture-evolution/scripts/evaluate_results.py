#!/usr/bin/env python3
"""Summarize externally collected behavioral evaluation evidence.

Never infers pass statuses from a description or missing results.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    suite = json.loads((ROOT / "evals/scenarios.json").read_text(encoding="utf-8"))
    result = json.loads(args.results.read_text(encoding="utf-8"))
    rows = result.get("cases", [])
    expected_ids = {row["id"] for row in suite["scenarios"]}
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)) or not set(ids) <= expected_ids:
        raise SystemExit("IDs duplicados ou desconhecidos nos resultados")
    if result.get("skill_version") != suite["version"]:
        raise SystemExit("Versão do resultado incompatível com a suíte")
    actual = {row["id"]: row for row in rows}
    counts = {"pass": 0, "fail": 0, "not_run": 0}
    blockers = []
    for row in suite["scenarios"]:
        record = actual.get(row["id"], {"status": "not_run"})
        status = record.get("status", "not_run")
        if status not in counts:
            raise SystemExit(f"Status inválido para {row['id']}: {status}")
        if status == "pass" and not record.get("evidence", "").strip():
            raise SystemExit(f"Cenário {row['id']} marcado pass sem evidência")
        counts[status] += 1
        if row["critical"] and status != "pass":
            blockers.append(row["id"])
    print(f"Skill: {result.get('skill_version', '?')}; casos: {len(suite['scenarios'])}")
    print(" | ".join(f"{key}: {n}" for key, n in counts.items()))
    if counts["not_run"]:
        print("NOT_VERIFIED: ainda há cenários não executados")
    if blockers:
        print("BLOQUEIO de homologação: cenários críticos não aprovados: " + ", ".join(blockers))
    if not blockers and not counts["fail"] and not counts["not_run"]:
        print("Cenários comportamentais registrados como aprovados; ainda exigem revisão humana e pilotos")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
