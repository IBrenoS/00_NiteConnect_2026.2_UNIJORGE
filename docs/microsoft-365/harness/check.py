#!/usr/bin/env python3
"""Read-only consistency, context and readiness checks for the M365 program."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
STATUSES = {"planned", "in_progress", "blocked", "completed"}


def read_json(path: Path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def valid_file(root: Path, value: object, *, evidence: bool = False) -> bool:
    if not isinstance(value, str) or not value:
        return False
    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts:
        return False
    if evidence and (relative.suffix != ".md" or
                     relative.parts[:4] != ("docs", "microsoft-365", "harness", "evidence")):
        return False
    target = (root / relative).resolve()
    return target.is_relative_to(root.resolve()) and target.is_file() and target.stat().st_size > 0


def validate(root: Path, workflow: dict, state: dict) -> list[str]:
    errors: list[str] = []
    if workflow.get("schema_version") != 1 or state.get("schema_version") != 1:
        errors.append("schema_version deve ser 1")
    blocks = workflow["blocks"]
    by_id = {block["id"]: block for block in blocks}
    if not blocks or len(by_id) != len(blocks):
        errors.append("blocos vazios ou IDs duplicados")
    states = state["blocks"]
    if set(by_id) != set(states):
        errors.append("IDs do workflow e do estado divergem")
    for path in workflow["common_context"]:
        if not valid_file(root, path):
            errors.append(f"contexto comum ausente/inválido: {path}")

    for block in blocks:
        bid = block["id"]
        deps = block["depends_on"]
        if len(set(deps)) != len(deps) or bid in deps or set(deps) - by_id.keys():
            errors.append(f"{bid}: dependências inválidas")
        for path in block["context"]:
            if not valid_file(root, path):
                errors.append(f"{bid}: contexto ausente/inválido: {path}")
        gates = [g["id"] for g in block["gates"]]
        if not gates or len(gates) != len(set(gates)) or any(not g["description"].strip() for g in block["gates"]):
            errors.append(f"{bid}: gates vazios ou duplicados")
        entry = states.get(bid, {})
        status = entry.get("status")
        evidence = entry.get("evidence", {})
        if status not in STATUSES:
            errors.append(f"{bid}: status inválido")
        if status == "blocked" and (not isinstance(entry.get("reason"), str) or not entry["reason"].strip()):
            errors.append(f"{bid}: motivo obrigatório para blocked")
        for key, path in evidence.items():
            if (key not in gates or not valid_file(root, path, evidence=True)
                    or not (Path(path).stem == bid or Path(path).stem.startswith(bid + "-"))):
                errors.append(f"{bid}: referência inválida de evidência {key}: {path}")
        if status == "completed" and set(gates) != set(evidence):
            errors.append(f"{bid}: completed exige todos os gates")
        if status in {"in_progress", "completed"} and any(
            states.get(dep, {}).get("status") != "completed" for dep in deps
        ):
            errors.append(f"{bid}: predecessores não concluídos")

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(bid: str):
        if bid in visiting:
            errors.append(f"ciclo de dependências em {bid}")
            return
        if bid in visited or bid not in by_id:
            return
        visiting.add(bid)
        for dep in by_id[bid]["depends_on"]:
            visit(dep)
        visiting.remove(bid)
        visited.add(bid)

    for bid in by_id:
        visit(bid)
    return errors


def pending_dependencies(block: dict, state: dict) -> list[str]:
    return [dep for dep in block["depends_on"] if state["blocks"][dep]["status"] != "completed"]


def readiness(block: dict, state: dict) -> tuple[bool, str]:
    status = state["blocks"][block["id"]]["status"]
    pending = pending_dependencies(block, state)
    if pending:
        return False, "dependências pendentes: " + ", ".join(pending)
    if status not in {"planned", "in_progress"}:
        return False, "estado não iniciável: " + status
    return True, "pronto para planejamento/execução local conforme escopo aprovado; ações externas exigem autorização própria"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "status"):
        sub.add_parser(name)
    for name in ("context", "ready", "gate"):
        sub.add_parser(name).add_argument("block")
    args = parser.parse_args(argv)

    try:
        workflow = read_json(HERE / "workflow.json")
        state = read_json(HERE / "state.json")
        errors = validate(ROOT, workflow, state)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"ERRO de manifesto: {exc}", file=sys.stderr)
        return 1
    if errors:
        for err in errors:
            print(f"ERRO: {err}", file=sys.stderr)
        return 1
    if args.command == "check":
        print(f"OK: {len(workflow['blocks'])} blocos; contexto, dependências e referências de evidência consistentes.")
        return 0
    blocks = {b["id"]: b for b in workflow["blocks"]}
    if args.command == "status":
        for bid, block in blocks.items():
            pending = pending_dependencies(block, state)
            entry = state["blocks"][bid]
            print(f"{bid:<8} {entry['status']:<12} {block['title']}"
                  + (f" | aguarda {', '.join(pending)}" if pending else "")
                  + (f" | {entry['reason']}" if entry["status"] == "blocked" else ""))
        return 0
    if args.block not in blocks:
        print(f"ERRO: bloco desconhecido: {args.block}", file=sys.stderr)
        return 1
    block = blocks[args.block]
    if args.command == "context":
        print(f"{block['id']} — {block['title']}")
        for path in dict.fromkeys(workflow["common_context"] + block["context"]):
            print(path)
        print("Leia apenas as fontes necessárias; nenhuma credencial ou autorização é carregada.")
        return 0
    if args.command == "ready":
        ready, message = readiness(block, state)
        print(f"{block['id']}: {message}")
        return 0 if ready else 1
    evidence = state["blocks"][block["id"]]["evidence"]
    for gate in block["gates"]:
        print(f"{gate['id']}: {evidence.get(gate['id'], 'PENDENTE')} — {gate['description']}")
    print("Referências formais não equivalem a revisão semântica ou autorização.")
    return 0 if all(g["id"] in evidence for g in block["gates"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
