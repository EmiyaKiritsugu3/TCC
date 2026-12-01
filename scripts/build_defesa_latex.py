#!/usr/bin/env python3
"""Compila os guias de defesa em LaTeX com o Tectonic.

Descobre todos os `docs/defesa/*.tex` e gera o PDF ao lado de cada fonte.

Uso:
  python3 scripts/build_defesa_latex.py           # compila todos
  python3 scripts/build_defesa_latex.py --check   # confere o ambiente

Requer apenas tectonic:

  sudo pacman -S --needed tectonic
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "docs" / "defesa"


def fontes() -> list[Path]:
    """Lista as fontes .tex dos guias, em ordem alfabética."""
    return sorted(p for p in PASTA.glob("*.tex") if not p.name.startswith("_"))


def localizar_tectonic() -> str | None:
    """Devolve o caminho do Tectonic, respeitando a variável TECTONIC."""
    return os.environ.get("TECTONIC") or shutil.which("tectonic")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true",
        help="só verifica o ambiente, sem compilar")
    args = parser.parse_args(argv)

    tectonic = localizar_tectonic()
    if tectonic is None:
        print(
            "ERRO: tectonic não encontrado; instale com "
            "`sudo pacman -S --needed tectonic` ou defina TECTONIC",
            file=sys.stderr,
        )
        return 1

    alvos = fontes()
    if not alvos:
        print(f"ERRO: nenhum .tex em {PASTA.relative_to(RAIZ)}", file=sys.stderr)
        return 1

    if args.check:
        print(f"OK: tectonic em {tectonic}")
        for tex in alvos:
            print(f"OK: fonte {tex.relative_to(RAIZ)}")
        return 0

    for tex in alvos:
        resultado = subprocess.run(
            [tectonic, "-X", "compile", tex.name],
            cwd=PASTA,
            text=True,
        )
        if resultado.returncode != 0:
            print(f"ERRO: falha ao compilar {tex.name}", file=sys.stderr)
            return resultado.returncode
        pdf = tex.with_suffix(".pdf")
        if not pdf.exists():
            print(f"ERRO: PDF não gerado para {tex.name}", file=sys.stderr)
            return 1
        print(f"OK: {pdf.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
