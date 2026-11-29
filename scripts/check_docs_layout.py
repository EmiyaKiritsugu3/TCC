#!/usr/bin/env python3
"""Confere a organização final de `docs/` e a ausência de caminhos antigos.

Uso: .venv/bin/python scripts/check_docs_layout.py
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

ESPERADOS = [
    "docs/README.md",
    "docs/artigo/en/artigo_2013_2024.md",
    "docs/artigo/pt/artigo_2013_2024_pt.md",
    "docs/artigo/abnt/artigo_2013_2024_abnt.md",
    "docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf",
    "docs/artigo/resumo/resumo_artigo_orientador.md",
    "docs/defesa/guia_estudo_banca.md",
    "docs/defesa/matematica_para_defesa.md",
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
]

BUILDERS = {
    "scripts/build_artigo.py": ["docs", "artigo", "en"],
    "scripts/build_artigo_abnt.py": ["docs", "artigo", "abnt"],
    "scripts/build_capa_artigo.py": ["docs", ".build"],
    "scripts/build_resumo_artigo.py": ["docs", "artigo", "resumo"],
    "scripts/build_guia_banca.py": ["docs", "defesa"],
    "scripts/build_docx.py": ["docs", "arquivo", "monografia_2006_2024"],
    "scripts/check_monografia.py": ["docs", "arquivo", "monografia_2006_2024"],
}


def cita_componentes(texto: str, partes: list[str]) -> bool:
    """Confere a sequência de componentes literais usada nos builders."""
    pos = 0
    for parte in partes:
        alvo = f'"{parte}"'
        idx = texto.find(alvo, pos)
        if idx < 0:
            return False
        pos = idx + len(alvo)
    return True

ERROS: list[str] = []


def confere(cond: bool, mensagem: str) -> None:
    if not cond:
        ERROS.append(mensagem)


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
        RAIZ / "app.py",
        RAIZ / "data/external/README.md",
    ]
)
for pasta in ("docs/artigo", "docs/defesa", "docs/dados", "docs/orientacao"):
    base = RAIZ / pasta
    if base.exists():
        vivos.extend(sorted(base.rglob("*.md")))

for arq in vivos:
    if not arq.exists() or arq.name == "check_docs_layout.py":
        continue
    texto = arq.read_text(encoding="utf-8", errors="ignore")
    for antigo in ANTIGOS:
        if antigo in texto:
            ERROS.append(f"referencia antiga em {arq.relative_to(RAIZ)}: {antigo}")

for rel, partes in BUILDERS.items():
    arq = RAIZ / rel
    if not arq.exists():
        ERROS.append(f"builder ausente: {rel}")
        continue
    texto = arq.read_text(encoding="utf-8", errors="ignore")
    if not cita_componentes(texto, partes):
        ERROS.append(
            f"builder sem caminho novo: {rel} -> {'/'.join(partes)}"
        )

if ERROS:
    print(f"FALHA: {len(ERROS)} problema(s) de organização")
    for erro in ERROS:
        print(f"  - {erro}")
    raise SystemExit(1)

print("OK: organização de docs válida")
