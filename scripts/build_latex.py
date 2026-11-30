#!/usr/bin/env python3
"""Compila as versões LaTeX do artigo 2013–2024.

Fontes: docs/artigo/latex/artigo_2013_2024_{pt,en,abnt}.tex
Saídas: docs/artigo/pt/artigo_2013_2024_pt.pdf
        docs/artigo/en/artigo_2013_2024.pdf
        docs/artigo/abnt/artigo_2013_2024_abnt.pdf

Uso:
  python3 scripts/build_latex.py                  # compila as três versões
  python3 scripts/build_latex.py --target pt      # só uma versão
  python3 scripts/build_latex.py --check          # confere dependências
  python3 scripts/build_latex.py --completo       # refaz também o pacote ABNT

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
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "docs" / "artigo" / "latex"
FIGURAS = [
    RAIZ / "figuras" / "artigo_serie_pollard.png",
    RAIZ / "figuras" / "artigo_publico_ha.png",
    RAIZ / "figuras" / "fig13_cartoes.png",
]
CAPA = RAIZ / "docs" / "artigo" / "abnt" / "capa_folha_rosto_artigo.pdf"
COMPLETO = RAIZ / "docs" / "artigo" / "abnt" / "artigo_2013_2024_abnt_completo.pdf"


@dataclass(frozen=True)
class Alvo:
    nome: str
    tex: Path
    pdf: Path


ALVOS = {
    "pt": Alvo(
        "pt",
        PASTA / "artigo_2013_2024_pt.tex",
        RAIZ / "docs" / "artigo" / "pt" / "artigo_2013_2024_pt.pdf",
    ),
    "en": Alvo(
        "en",
        PASTA / "artigo_2013_2024_en.tex",
        RAIZ / "docs" / "artigo" / "en" / "artigo_2013_2024.pdf",
    ),
    "abnt": Alvo(
        "abnt",
        PASTA / "artigo_2013_2024_abnt.tex",
        RAIZ / "docs" / "artigo" / "abnt" / "artigo_2013_2024_abnt.pdf",
    ),
}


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
    for alvo in ALVOS.values():
        if not alvo.tex.exists():
            problemas.append(f"fonte ausente: {alvo.tex.relative_to(RAIZ)}")
    for figura in FIGURAS:
        if not figura.exists():
            problemas.append(f"figura ausente: {figura.relative_to(RAIZ)}")
    return problemas


def compilar(tectonic: str, alvo: Alvo) -> int:
    """Compila um alvo e move o PDF para o caminho final."""
    resultado = subprocess.run(
        [tectonic, "-X", "compile", alvo.tex.name],
        cwd=PASTA,
        text=True,
    )
    if resultado.returncode != 0:
        print(f"ERRO: falha ao compilar {alvo.tex.name}", file=sys.stderr)
        return resultado.returncode
    gerado = PASTA / (alvo.tex.stem + ".pdf")
    if not gerado.exists():
        print(f"ERRO: PDF não gerado para {alvo.tex.name}", file=sys.stderr)
        return 1
    alvo.pdf.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(gerado), str(alvo.pdf))
    print(f"OK: {alvo.pdf.relative_to(RAIZ)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target", choices=[*ALVOS, "todos"], default="todos",
        help="versão a compilar (padrão: todas)")
    parser.add_argument(
        "--check", action="store_true",
        help="só verifica dependências e insumos, sem compilar")
    parser.add_argument(
        "--completo", action="store_true",
        help="refaz o pacote ABNT completo (capa, folha de rosto e artigo)")
    args = parser.parse_args(argv)

    tectonic = localizar_tectonic()
    problemas = verificar(tectonic)
    if problemas:
        for problema in problemas:
            print(f"ERRO: {problema}", file=sys.stderr)
        return 1
    if args.check:
        print(f"OK: tectonic em {tectonic}")
        for alvo in ALVOS.values():
            print(f"OK: fonte {alvo.tex.relative_to(RAIZ)}")
        for figura in FIGURAS:
            print(f"OK: figura {figura.relative_to(RAIZ)}")
        return 0

    nomes = list(ALVOS) if args.target == "todos" else [args.target]
    for nome in nomes:
        codigo = compilar(tectonic, ALVOS[nome])
        if codigo != 0:
            return codigo

    if args.completo:
        if "abnt" not in nomes:
            print("ERRO: --completo exige compilar a versão ABNT",
                  file=sys.stderr)
            return 1
        if not CAPA.exists():
            print(f"ERRO: capa ausente: {CAPA.relative_to(RAIZ)}",
                  file=sys.stderr)
            return 1
        if shutil.which("pdfunite") is None:
            print("ERRO: pdfunite ausente (poppler-utils)", file=sys.stderr)
            return 1
        subprocess.run(
            ["pdfunite", str(CAPA), str(ALVOS["abnt"].pdf), str(COMPLETO)],
            check=True,
        )
        print(f"OK: {COMPLETO.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
