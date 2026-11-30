#!/usr/bin/env python3
"""Compila a versão LaTeX do artigo 2013–2024 com o Tectonic.

Entrada: docs/artigo/latex/artigo_2013_2024.tex
Saída:   docs/artigo/latex/artigo_2013_2024.pdf

Uso:
  python3 scripts/build_latex.py           # compila
  python3 scripts/build_latex.py --check   # confere dependências e insumos

O Tectonic é um motor TeX autocontido: baixa só os pacotes que o documento
usa, sem exigir TeX Live completo. No CachyOS/Arch:

  sudo pacman -S --needed tectonic

Se o binário estiver fora do PATH, aponte com a variável TECTONIC.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "docs" / "artigo" / "latex"
TEX = PASTA / "artigo_2013_2024.tex"
PDF = PASTA / "artigo_2013_2024.pdf"
FIGURAS = [
    RAIZ / "figuras" / "artigo_serie_pollard.png",
    RAIZ / "figuras" / "artigo_publico_ha.png",
    RAIZ / "figuras" / "fig13_cartoes.png",
]


def localizar_tectonic() -> str | None:
    """Devolve o caminho do Tectonic, respeitando a variável TECTONIC."""
    return os.environ.get("TECTONIC") or shutil.which("tectonic")


def verificar(tectonic: str | None) -> list[str]:
    """Lista problemas de ambiente ou de insumos."""
    problemas: list[str] = []
    if tectonic is None:
        problemas.append(
            "tectonic não encontrado; instale com "
            "`sudo pacman -S --needed tectonic` ou defina TECTONIC")
    if not TEX.exists():
        problemas.append(f"fonte ausente: {TEX.relative_to(RAIZ)}")
    for figura in FIGURAS:
        if not figura.exists():
            problemas.append(f"figura ausente: {figura.relative_to(RAIZ)}")
    return problemas


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true",
        help="só verifica dependências e insumos, sem compilar")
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
        for figura in FIGURAS:
            print(f"OK: figura {figura.relative_to(RAIZ)}")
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
