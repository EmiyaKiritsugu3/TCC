#!/usr/bin/env python3
"""Confere a organização final de `docs/` e a ausência de caminhos antigos.

Uso: .venv/bin/python scripts/check_docs_layout.py
"""
from __future__ import annotations

import ast
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

ESPERADOS = [
    "docs/README.md",
    "docs/artigo/en/artigo_2013_2024.md",
    "docs/artigo/pt/artigo_2013_2024_pt.md",
    "docs/artigo/abnt/artigo_2013_2024_abnt.md",
    "docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf",
    "docs/artigo/latex/artigo_2013_2024_pt.tex",
    "docs/artigo/latex/artigo_2013_2024_en.tex",
    "docs/artigo/latex/artigo_2013_2024_abnt.tex",
    "docs/artigo/resumo/resumo_artigo_orientador.md",
    "docs/defesa/guia_estudo_banca.md",
    "docs/defesa/matematica_para_defesa.md",
    "docs/defesa/matematica_para_defesa.tex",
    "docs/defesa/ataque_defesa_passo_a_passo.tex",
    "docs/dados/data_dictionary.md",
    "docs/dados/validacao_cruzada_2013_2024.md",
    "docs/orientacao/decisoes_orientador.md",
    "docs/arquivo/monografia_2006_2024/monografia_v2.md",
    "docs/arquivo/versoes_artigo/teste_estrutura/artigo_2013_2024_teste_estrutura.md",
]

AUSENTES = [
    "docs/artigo_2013_2024.md",
    "docs/artigo_2013_2024_pt.md",
    "docs/artigo_2013_2024_abnt.md",
    "docs/resumo_artigo_orientador.md",
    "docs/guia_estudo_banca.md",
    "docs/matematica_para_defesa.md",
    "docs/data_dictionary.md",
    "docs/validacao_cruzada_2013_2024.md",
    "docs/decisoes_orientador.md",
    "docs/monografia_v2.md",
    "docs/monografia_draft_abnt.docx",
    "docs/analise_cartoes.md",
    "docs/analise_publico_arbitragem.md",
    "docs/fontes_externas.md",
    "docs/qa_final.md",
    "docs/apresentacao_roteiro.md",
    "docs/resumo_orientador.md",
    "docs/artigo_2013_2024_teste_estrutura.md",
    "docs/artigo_2013_2024_teste_estrutura_abnt.md",
    "docs/arquivo/cap1_rascunho.md",
]

ANTIGOS = [
    "docs/artigo_2013_2024",
    "docs/capa_folha_rosto_artigo",
    "docs/resumo_artigo_orientador",
    "docs/guia_estudo_banca",
    "docs/matematica_para_defesa",
    "docs/data_dictionary",
    "docs/auditoria_fase1",
    "docs/auditoria_dados",
    "docs/analise_cartoes",
    "docs/analise_publico_arbitragem",
    "docs/fontes_externas",
    "docs/validacao_",
    "docs/decisoes_orientador",
    "docs/comunicacoes_pendentes",
    "docs/email_orientador_preparado",
    "docs/email_autor_dataset_preparado",
    "docs/monografia_",
    "docs/resumo_orientador",
    "docs/apresentacao_roteiro",
    "docs/qa_final",
    "docs/arquivo/cap1_rascunho.md",
    "docs/arquivo/cap2_rascunho.md",
    "docs/arquivo/cap3_rascunho.md",
    "docs/arquivo/cap4_rascunho.md",
    "docs/arquivo/cap5_rascunho.md",
    "docs/arquivo/cap6_rascunho.md",
    "docs/arquivo/cap7_rascunho.md",
    "docs/arquivo/monografia_esqueleto.md",
    "docs/arquivo/referencial_fichamentos.md",
]

BUILDERS = {
    "scripts/build_artigo.py": {
        "ENTRADA_EN": ("docs", "artigo", "en"),
        "SAIDA_EN": ("docs", "artigo", "en"),
        "ENTRADA_PT": ("docs", "artigo", "pt"),
        "SAIDA_PT": ("docs", "artigo", "pt"),
    },
    "scripts/build_artigo_abnt.py": {
        "ENTRADA": ("docs", "artigo", "abnt"),
        "SAIDA": ("docs", "artigo", "abnt"),
        "SAIDA_P4": ("docs", ".build"),
    },
    "scripts/build_capa_artigo.py": {
        "SAIDA": ("docs", "artigo", "abnt"),
        "ARTIGO": ("docs", "artigo", "abnt"),
        "COMPLETO": ("docs", "artigo", "abnt"),
    },
    "scripts/build_resumo_artigo.py": {
        "ENTRADA": ("docs", "artigo", "resumo"),
        "SAIDA": ("docs", "artigo", "resumo"),
    },
    "scripts/build_guia_banca.py": {
        "ENTRADA": ("docs", "defesa"),
        "SAIDA": ("docs", "defesa"),
    },
    "scripts/build_docx.py": {
        "ENTRADA": ("docs", "arquivo", "monografia_2006_2024"),
        "SAIDA": ("docs", "arquivo", "monografia_2006_2024"),
    },
}

TEXTOS = {
    "scripts/check_monografia.py": (
        "default=RAIZ",
        ("docs", "arquivo", "monografia_2006_2024", "monografia_v2.md"),
    ),
}

ERROS: list[str] = []


def confere(cond: bool, mensagem: str) -> None:
    if not cond:
        ERROS.append(mensagem)


def componentes_expr(node: ast.AST) -> list[str]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        return componentes_expr(node.left) + componentes_expr(node.right)
    return []


def componentes_atribuicao(arvore: ast.AST, nome: str) -> list[str]:
    for node in ast.walk(arvore):
        if isinstance(node, ast.Assign):
            for alvo in node.targets:
                if isinstance(alvo, ast.Name) and alvo.id == nome:
                    return componentes_expr(node.value)
    return []


def cita_componentes(texto: str, partes: tuple[str, ...]) -> bool:
    pos = 0
    for parte in partes:
        alvo = f'"{parte}"'
        idx = texto.find(alvo, pos)
        if idx < 0:
            return False
        pos = idx + len(alvo)
    return True


def cita_na_linha(texto: str, marcador: str, partes: tuple[str, ...]) -> bool:
    for linha in texto.splitlines():
        if marcador in linha and cita_componentes(linha, partes):
            return True
    return False


for rel in ESPERADOS:
    confere((RAIZ / rel).exists(), f"faltando: {rel}")

for rel in AUSENTES:
    confere(not (RAIZ / rel).exists(), f"ainda existe: {rel}")

vivos: list[Path] = []
for pasta in ("scripts", "tests"):
    vivos.extend(sorted((RAIZ / pasta).glob("*.py")))
vivos.extend(
    [
        RAIZ / ".github/workflows/ci.yml",
        RAIZ / "README.md",
        RAIZ / "AGENTS.md",
        RAIZ / "NOTICE.md",
        RAIZ / "app.py",
        RAIZ / "docs/README.md",
        RAIZ / "data/external/README.md",
    ]
)
for pasta in ("docs/artigo", "docs/defesa", "docs/dados", "docs/orientacao", "docs/arquivo"):
    base = RAIZ / pasta
    if base.exists():
        vivos.extend(sorted(base.rglob("*.md")))
        if pasta == "docs/orientacao":
            vivos.extend(sorted(base.rglob("*.txt")))

for arq in vivos:
    if not arq.exists() or arq.name == "check_docs_layout.py":
        continue
    texto = arq.read_text(encoding="utf-8", errors="ignore")
    for antigo in ANTIGOS:
        if antigo in texto:
            ERROS.append(f"referencia antiga em {arq.relative_to(RAIZ)}: {antigo}")

for rel, constantes in BUILDERS.items():
    arq = RAIZ / rel
    if not arq.exists():
        ERROS.append(f"builder ausente: {rel}")
        continue
    texto = arq.read_text(encoding="utf-8", errors="ignore")
    try:
        arvore = ast.parse(texto)
    except SyntaxError as exc:
        ERROS.append(f"builder com sintaxe inválida: {rel}: {exc}")
        continue
    for nome, partes in constantes.items():
        componentes = componentes_atribuicao(arvore, nome)
        if not componentes:
            ERROS.append(f"builder sem constante: {rel}:{nome}")
        elif tuple(componentes[: len(partes)]) != partes:
            ERROS.append(
                f"builder com caminho antigo: {rel}:{nome} -> "
                f"{'/'.join(componentes)}"
            )

for rel, (marcador, partes) in TEXTOS.items():
    arq = RAIZ / rel
    if not arq.exists():
        ERROS.append(f"builder ausente: {rel}")
        continue
    texto = arq.read_text(encoding="utf-8", errors="ignore")
    if not cita_na_linha(texto, marcador, partes):
        ERROS.append(
            f"builder sem caminho novo: {rel} -> {'/'.join(partes)}"
        )

if ERROS:
    print(f"FALHA: {len(ERROS)} problema(s) de organização")
    for erro in ERROS:
        print(f"  - {erro}")
    raise SystemExit(1)

print("OK: organização de docs válida")
