#!/usr/bin/env python3
"""Gera o guia de estudo da banca em DOCX e PDF.

Entrada: docs/defesa/guia_estudo_banca.md
Saídas: docs/defesa/guia_estudo_banca.docx e .pdf
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt

from docx_common import configurar, pagina, paragrafo, runs, tabela
from paths import caminho_no_projeto

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "docs" / "defesa" / "guia_estudo_banca.md"
SAIDA = RAIZ / "docs" / "defesa" / "guia_estudo_banca.docx"
VERDE = (0x0B, 0x3D, 0x2E)
CINZA = (0x5F, 0x65, 0x5E)


def _cor(rgb: tuple[int, int, int]):
    from docx.shared import RGBColor
    return RGBColor(*rgb)


def _heading(doc, texto: str, nivel: int) -> None:
    tamanhos = {1: 18, 2: 13.5, 3: 11.5}
    paragrafo(doc, texto, tamanho=tamanhos[nivel], negrito=True,
              cor=_cor(VERDE), antes=10 if nivel > 1 else 0, depois=4,
              recuo=False, alinhamento="left")


def _codigo(doc, linhas: list[str]) -> None:
    for linha in linhas:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.4)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(linha)
        run.font.name = "Consolas"
        run.font.size = Pt(8.5)
    doc.add_paragraph()


def _tabela_md(doc, bloco: list[str]) -> None:
    linhas = []
    for linha in bloco:
        partes = [p.strip() for p in linha.strip("|").split("|")]
        if all(set(p) <= set("-: ") for p in partes):
            continue
        linhas.append(partes)
    if linhas:
        tabela(doc, linhas, fonte=8.0)


def _paragrafo_md(doc, texto: str) -> None:
    if texto.startswith("- [ ] "):
        texto = "☐  " + texto[6:]
    elif texto.startswith("- "):
        texto = "•  " + texto[2:]
    paragrafo(doc, texto, tamanho=10.5, espaco=1.12, depois=4,
              recuo=False, alinhamento="justify")


def _quote(doc, texto: str) -> None:
    paragrafo(doc, texto, tamanho=10, italico=True, cor=_cor(CINZA),
              espaco=1.08, depois=4, recuo=False, alinhamento="justify")


def _ler_linhas(entrada: Path) -> list[str]:
    return entrada.read_text(encoding="utf-8").splitlines()  # NOSONAR: caminho confinado


def _novo_documento(titulo: str):
    doc = Document()
    configurar(doc, top=2.2, left=2.2, bottom=2.0, right=2.2, tamanho=10.5)
    doc.core_properties.title = titulo
    doc.core_properties.author = "José Inamar de Medeiros Júnior"
    return doc


def _codigo_bloco(doc, linhas: list[str], i: int) -> int:
    i += 1
    bloco = []
    while i < len(linhas) and not linhas[i].strip().startswith("```"):
        bloco.append(linhas[i])
        i += 1
    _codigo(doc, bloco)
    return i + 1


def _tabela_bloco(doc, linhas: list[str], i: int) -> int:
    bloco = []
    while i < len(linhas) and linhas[i].strip().startswith("|"):
        bloco.append(linhas[i].strip())
        i += 1
    _tabela_md(doc, bloco)
    return i


def _quebra_paragrafo(linha: str) -> bool:
    if not linha:
        return True
    if linha.startswith(("#", "|", "```", "> ", "- ", "- [ ] ",
                         "**Artigo:**", "**Aluno:**", "**Orientador:**")):
        return True
    return bool(re.match(r"^\d+\.\s", linha))


def _paragrafo_bloco(doc, linhas: list[str], i: int) -> int:
    bloco = [linhas[i].strip()]
    i += 1
    while i < len(linhas) and not _quebra_paragrafo(linhas[i].strip()):
        bloco.append(linhas[i].strip())
        i += 1
    _paragrafo_md(doc, " ".join(bloco))
    return i


def _renderizar_linha(doc, linhas: list[str], i: int) -> int:
    s = linhas[i].strip()
    if not s or s == "---":
        return i + 1
    if s.startswith("```"):
        return _codigo_bloco(doc, linhas, i)
    if s.startswith("|"):
        return _tabela_bloco(doc, linhas, i)
    if s.startswith("### "):
        _heading(doc, s[4:], 3)
        return i + 1
    if s.startswith("## "):
        _heading(doc, s[3:], 2)
        return i + 1
    if s.startswith("# "):
        _heading(doc, s[2:], 1)
        return i + 1
    if s.startswith("> "):
        _quote(doc, s[2:])
        return i + 1
    if s.startswith(("- [ ] ", "- ")) or re.match(r"^\d+\.\s", s):
        _paragrafo_md(doc, s)
        return i + 1
    return _paragrafo_bloco(doc, linhas, i)


def _renderizar(doc, linhas: list[str]) -> None:
    i = 0
    while i < len(linhas):
        i = _renderizar_linha(doc, linhas, i)


def _salvar(doc, saida: Path) -> None:
    saida.parent.mkdir(parents=True, exist_ok=True)
    doc.save(saida)
    print(f"gravado em: {saida}")
    subprocess.run(  # NOSONAR: lista de argumentos, sem shell; saída confinada
        ["libreoffice", "--headless", "--convert-to", "pdf",
         "--outdir", str(saida.parent), str(saida)],
        check=True,
    )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, default=ENTRADA)
    parser.add_argument("--saida", type=Path, default=SAIDA)
    parser.add_argument(
        "--titulo",
        default="Guia de estudo para a banca — Artigo 2013–2024",
    )
    args = parser.parse_args(argv)
    entrada = caminho_no_projeto(args.entrada)
    saida = caminho_no_projeto(args.saida)
    linhas = _ler_linhas(entrada)
    doc = _novo_documento(args.titulo)
    _renderizar(doc, linhas)
    pagina(doc)
    _salvar(doc, saida)


if __name__ == "__main__":
    main()
