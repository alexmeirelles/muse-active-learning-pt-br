#!/usr/bin/env python3
"""Validate memory/methods.md for muse-active-learning-pt-br.

Usage:
    python3 scripts/validate_methods.py memory/methods.md
    python3 scripts/validate_methods.py memory/methods.md --check-promotion
    python3 scripts/validate_methods.py memory/methods.md --bump-usage "Nome do método"
    python3 scripts/validate_methods.py memory/methods.md --bump-improvement "Nome do método"

Rules checked:
  - Every entry starts with "### <Nome do método>" and has all fixed fields.
  - "Contagem de uso" is an integer >= 1; "Contagem de melhorias" is an integer >= 0.
  - "Última atualização" is a valid date in YYYY-MM-DD.
  - "Status de promoção" is one of: Não proposto, Proposto, Adiado, Rejeitado,
    Aprovado (<skill> @ <caminho>).
  - Promotion is eligible only when Uso >= 5 AND Melhorias >= 2
    AND Status == "Não proposto". The script computes this; do not decide by hand.

Exit code 0 means valid, 1 means invalid. No third-party dependencies.
"""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

REQUIRED_FIELDS = [
    "Problema resolvido",
    "Fonte / Referência",
    "Uso",
    "Restrições e riscos",
    "Contagem de uso",
    "Contagem de melhorias",
    "Última atualização",
    "Status de promoção",
]

STATUS_VALUES = ("Não proposto", "Proposto", "Adiado", "Rejeitado")
APPROVED_RE = re.compile(r"^Aprovado \(.+ @ .+\)$")
FIELD_RE = re.compile(r"^-\s+\*\*(.+?)\*\*:?\s*(.*)$")
ENTRY_RE = re.compile(r"^###\s+(.+?)\s*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_methods(text):
    """Return a list of entries: {"name": str, "fields": dict, "line": int}."""
    entries = []
    current = None
    for i, line in enumerate(text.splitlines(), start=1):
        m = ENTRY_RE.match(line)
        if m:
            current = {"name": m.group(1).strip(), "fields": {}, "line": i}
            entries.append(current)
            continue
        if current is None:
            continue
        fm = FIELD_RE.match(line)
        if fm:
            current["fields"][fm.group(1).strip().rstrip(":")] = fm.group(2).strip()
    return entries


def valid_date(value):
    if not DATE_RE.match(value or ""):
        return False
    try:
        y, m, d = (int(x) for x in value.split("-"))
        date(y, m, d)
        return True
    except ValueError:
        return False


def validate(entries):
    """Return a list of error strings; empty means valid."""
    errors = []
    names = set()
    for entry in entries:
        name = entry["name"]
        fields = entry["fields"]
        if name in names:
            errors.append(f"{name}: nome duplicado.")
        names.add(name)
        if name.startswith("Promovido para skill"):
            continue
        for field in REQUIRED_FIELDS:
            if field not in fields or not fields[field]:
                errors.append(f"{name}: campo obrigatório ausente ou vazio: {field}.")
        usage = fields.get("Contagem de uso", "")
        if usage and (not usage.isdigit() or int(usage) < 1):
            errors.append(f"{name}: Contagem de uso deve ser inteiro >= 1, recebido: {usage!r}.")
        improvements = fields.get("Contagem de melhorias", "")
        if improvements and (not improvements.isdigit() or int(improvements) < 0):
            errors.append(f"{name}: Contagem de melhorias deve ser inteiro >= 0, recebido: {improvements!r}.")
        updated = fields.get("Última atualização", "")
        if updated and not valid_date(updated):
            errors.append(f"{name}: Última atualização deve ser AAAA-MM-DD válida, recebido: {updated!r}.")
        status = fields.get("Status de promoção", "")
        if status and status not in STATUS_VALUES and not APPROVED_RE.match(status):
            errors.append(f"{name}: Status de promoção inválido: {status!r}.")
    return errors


def promotion_eligible(entry):
    fields = entry["fields"]
    try:
        usage = int(fields.get("Contagem de uso", "0"))
        improvements = int(fields.get("Contagem de melhorias", "0"))
    except ValueError:
        return False
    return (
        usage >= 5
        and improvements >= 2
        and fields.get("Status de promoção") == "Não proposto"
    )


def bump(text, name, field):
    """Increment an integer field of one entry and refresh its date. Return new text or None."""
    lines = text.splitlines()
    in_entry = False
    found = False
    changed = False
    today = date.today().isoformat()
    for i, line in enumerate(lines):
        m = ENTRY_RE.match(line)
        if m:
            in_entry = m.group(1).strip() == name
            if in_entry:
                found = True
            continue
        if not in_entry:
            continue
        fm = FIELD_RE.match(line)
        if not fm:
            continue
        if fm.group(1).strip().rstrip(":") == field:
            value = fm.group(2).strip()
            if not value.isdigit():
                print(f"Erro: {field} de {name!r} não é inteiro: {value!r}.", file=sys.stderr)
                return None
            lines[i] = f"- **{field}:** {int(value) + 1}"
            changed = True
        if fm.group(1).strip().rstrip(":") == "Última atualização":
            lines[i] = f"- **Última atualização:** {today}"
    if not found:
        print(f"Erro: método não encontrado: {name!r}.", file=sys.stderr)
        return None
    if not changed:
        print(f"Erro: campo {field!r} não encontrado em {name!r}.", file=sys.stderr)
        return None
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Valida memory/methods.md.")
    parser.add_argument("path", help="Caminho para memory/methods.md")
    parser.add_argument("--check-promotion", action="store_true",
                        help="Lista métodos elegíveis para promoção a skill.")
    parser.add_argument("--bump-usage", metavar="MÉTODO",
                        help="Incrementa Contagem de uso e atualiza a data.")
    parser.add_argument("--bump-improvement", metavar="MÉTODO",
                        help="Incrementa Contagem de melhorias e atualiza a data.")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        print(f"Erro: arquivo não encontrado: {path}", file=sys.stderr)
        return 1
    text = path.read_text(encoding="utf-8")

    if args.bump_usage or args.bump_improvement:
        field = "Contagem de uso" if args.bump_usage else "Contagem de melhorias"
        name = args.bump_usage or args.bump_improvement
        new_text = bump(text, name, field)
        if new_text is None:
            return 1
        path.write_text(new_text, encoding="utf-8")
        print(f"OK: {field} de {name!r} incrementado; data atualizada para hoje.")
        return 0

    entries = parse_methods(text)
    if not entries:
        print("Erro: nenhuma entrada encontrada (esperado: '### <Nome do método>').", file=sys.stderr)
        return 1
    errors = validate(entries)
    if errors:
        print(f"INVÁLIDO: {len(errors)} problema(s) em {len(entries)} método(s):")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"VÁLIDO: {len(entries)} método(s), todos os campos e tipos conferem.")
    if args.check_promotion:
        eligible = [e["name"] for e in entries if promotion_eligible(e)]
        if eligible:
            print("Elegíveis para promoção (Uso >= 5, Melhorias >= 2, Não proposto):")
            for name in eligible:
                print(f"  - {name}")
        else:
            print("Nenhum método elegível para promoção no momento.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
