#!/usr/bin/env python3
"""Static, dependency-free validation of this Agent Skill package.

This is NOT an LLM/agent behavioral test.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "SKILL.md"
REQUIRED = [
    "references/governance.md",
    "references/diagnostics.md",
    "references/principles-and-patterns.md",
    "references/implementation-playbook.md",
    "references/quality-gates.md",
    "references/evidence.md",
    "references/metrics.md",
    "evals/README.md",
    "evals/scenarios.json",
    "LICENSE",
    "ATTRIBUTION.md",
]


def main() -> int:
    failures: list[str] = []
    version = None
    if not SKILL.is_file():
        print("FAIL: SKILL.md inexistente")
        return 1

    raw = SKILL.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", raw, re.DOTALL)
    if not match:
        failures.append("SKILL.md não tem YAML frontmatter delimitado")
        front = ""
    else:
        front = match.group(1)
        if not re.search(rf"(?m)^name:\s*{re.escape(ROOT.name)}\s*$", front):
            failures.append("name do frontmatter inválido")
        if not re.search(r"(?m)^description:\s*\S", front):
            failures.append("description ausente")
        version_match = re.search(r"""(?m)^  version:\s*['"]?(\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?)['"]?\s*$""", front)
        if not version_match:
            failures.append("versão semântica ausente ou inválida")
        else:
            version = version_match.group(1)
        if len(front) > 3000:
            failures.append("frontmatter excessivamente longo")

    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            failures.append(f"arquivo obrigatório ausente: {rel}")

    # Markdown links that are relative must resolve to files within package.
    for md in ROOT.rglob("*.md"):
        body = md.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            href = target.strip().split("#", 1)[0]
            if not href or href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (md.parent / href).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                failures.append(f"link sai do pacote: {md.relative_to(ROOT)} -> {target}")
                continue
            if not resolved.exists():
                failures.append(f"link quebrado: {md.relative_to(ROOT)} -> {target}")

    # Deliberately narrow red flags; not a full secret scanning replacement.
    private_patterns = {
        "GitHub token": r"gh[pousr]_[A-Za-z0-9]{30,}",
        "AWS access key": r"AKIA[0-9A-Z]{16}",
        "private key": r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----",
        "explicit internal home path": r"/home/[A-Za-z0-9_.-]+/Develop/ai-skills-architecture/private/",
    }
    for fp in ROOT.rglob("*"):
        if not fp.is_file() or fp.suffix not in {".md", ".json", ".py", ""}:
            continue
        content = fp.read_text(encoding="utf-8")
        for label, pattern in private_patterns.items():
            if re.search(pattern, content):
                failures.append(f"possível dado sensível ({label}): {fp.relative_to(ROOT)}")

    try:
        suite = json.loads((ROOT / "evals/scenarios.json").read_text(encoding="utf-8"))
        if suite.get("version") != version:
            failures.append("versão da suíte diverge do SKILL.md")
        cases = suite["scenarios"]
        if len(cases) < 18:
            failures.append(f"avaliações insuficientes: {len(cases)} / mínimo 18")
        ids = [row.get("id") for row in cases]
        if len(ids) != len(set(ids)):
            failures.append("IDs de avaliações duplicados")
        for row in cases:
            if row.get("mode") not in {"audit", "plan", "refactor", "verify"}:
                failures.append(f"modo de cenário inválido: {row.get('id')}")
            if not row.get("prompt") or not row.get("pass_criteria") or not row.get("fail_indicators"):
                failures.append(f"cenário incompleto: {row.get('id')}")
        if suite.get("execution_status") != "not_run":
            failures.append("cenários não devem ser declarados executados sem evidência")
    except (ValueError, KeyError, TypeError) as err:
        failures.append(f"scenarios.json inválido: {err}")

    print(f"Pacote: {ROOT.name}; arquivos: {sum(1 for p in ROOT.rglob('*') if p.is_file())}")
    if failures:
        for issue in failures:
            print(f"FAIL: {issue}")
        return 1
    print("PASS: validação estática de estrutura, frontmatter, links e cenários")
    print("NOT_VERIFIED: execução comportamental dos cenários e homologação")
    return 0


if __name__ == "__main__":
    sys.exit(main())
