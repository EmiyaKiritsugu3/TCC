#!/usr/bin/env python3
"""Compila o guia de matemática para a defesa com o Tectonic.

Entrada: docs/defesa/matematica_para_defesa.tex
Saída:   docs/defesa/matematica_para_defesa.pdf

Uso:
  python3 scripts/build_matematica.py           # compila
  python3 scripts/build_matematica.py --check   # confere o ambiente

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
TEX = PASTA / "matematica_para_defesa.tex"
PDF = PASTA / "matematica_para_defesa.pdf"


def localizar_tectonic() -> str | None:
    """Devolve o caminho do Tectonic, respeitando a variável TECTONIC."""
    return os.environ.get("TECTONIC") or shutil.which("tectonic")


def verificar(tectonic: str | None) -> list[str]:
    """Lista problemas de ambiente ou de insumo."""
    problemas: list[str] = []
    if tectonic is None:
        problemas.append(
            "tectonic não encontrado; instale com "
            "`sudo pacman -S --needed tectonic` ou defina TECTONIC")
    if not TEX.exists():
        problemas.append(f"fonte ausente: {TEX.relative_to(RAIZ)}")
    return problemas


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true",
        help="só verifica o ambiente, sem compilar")
    args = parser.parse_args(argv)

    tectonic = localizar_tectonic()
    problemas = verificar(tectonic)
    if problemas:
        for problema in problemas:
            print(f"ERRO: {problema}", file=sys.stderr)
        return 1
    if args.check:
        print(f"OK: tectonic em {tectonic}")
        print(f"OK: fonte {TEX.relative_to(RAIZ)}")
        return 0

    resultado = subprocess.run(
        [tectonic, "-X", "compile", TEX.name],
        cwd=PASTA,
        text=True,
    )
    if resultado.returncode != 0:
        print("ERRO: a compilação falhou", file=sys.stderr)
        return resultado.returncode
    if not PDF.exists():
        print("ERRO: o PDF não foi gerado", file=sys.stderr)
        return 1
    print(f"OK: {PDF.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
