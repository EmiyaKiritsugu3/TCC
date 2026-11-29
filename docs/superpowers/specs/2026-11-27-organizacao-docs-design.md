# Organização da pasta `docs/` e separação do legado — Design

**Data:** 2026-11-27
**Status:** design aprovado em conversa; aguardando revisão desta spec
**Responsável:** José Inamar de Medeiros Júnior

## 1. Contexto

A pasta `docs/` acumulou mais de 50 arquivos no nível raiz, misturando:

- entregas atuais do artigo 2013–2024 (inglês, português, ABNT e pacote completo);
- materiais de defesa (guia de estudo e guia de matemática);
- fontes, auditorias e validações de dados;
- comunicação com o orientador (decisões, pendências e e-mails);
- legado da monografia 2006–2024 (texto, rascunho ABNT, capítulos e LaTeX);
- versões antigas e artefatos intermediários do artigo.

O resultado é ambíguo: `resumo_orientador.md` (monografia antiga) convive com
`resumo_artigo_orientador.*` (artigo atual); `validacao_cruzada.md` (2006–2024)
convive com `validacao_cruzada_2013_2024.md`; e `monografia_v2.md` ainda é
tratada por scripts, testes e pelo `AGENTS.md` como texto vigente, embora a
entrega atual seja o artigo 2013–2024.

## 2. Objetivo

Reorganizar `docs/` por finalidade, separar claramente o legado e manter
scripts, testes, CI e documentação funcionando após a movimentação.

## 3. Não objetivos

- Não alterar o conteúdo científico do artigo, do resumo ou da monografia.
- Não remover a monografia 2006–2024; ela continua reproduzível no arquivo.
- Não mudar o recorte 2013–2024 nem o escopo analítico.
- Não renomear `docs/arquivo/` para `docs/legado/`; a pasta existente será
  expandida para evitar churn e preservar referências históricas.
- Não reescrever os planos e specs históricos em `docs/superpowers/`.

## 4. Estrutura alvo

```text
docs/
├── README.md                     # índice: atual x legado
├── artigo/
│   ├── en/                       # artigo em inglês
│   ├── pt/                       # artigo em português
│   ├── abnt/                     # ABNT, capa e pacote completo
│   └── resumo/                   # resumo para o orientador
├── defesa/
│   ├── guia_estudo_banca.*
│   └── matematica_para_defesa.*
├── dados/
│   ├── data_dictionary.md
│   ├── auditoria_fase1.md
│   ├── auditoria_dados.md
│   ├── analise_cartoes.md
│   ├── analise_publico_arbitragem.md
│   ├── fontes_externas.md
│   ├── validacao_cruzada.md
│   ├── validacao_campeoes.md
│   ├── validacao_cruzada_2013_2024.md
│   └── validacao_campeoes_2013_2024.md
├── orientacao/
│   ├── decisoes_orientador.md
│   ├── comunicacoes_pendentes.md
│   └── emails/
│       ├── email_orientador_preparado.txt
│       └── email_autor_dataset_preparado.txt
├── arquivo/
│   ├── README.md
│   ├── capitulos/                # cap1–cap7, esqueleto e fichamentos
│   ├── monografia_2006_2024/     # texto, draft ABNT e LaTeX
│   ├── versoes_artigo/           # testes de estrutura e p3
│   ├── resumo_orientador.md
│   ├── apresentacao_roteiro.md
│   └── qa_final.md
└── superpowers/                  # planos e specs de processo (inalterado)
```

`docs/.build/` é um diretório ignorado, usado apenas para o artefato
intermediário `artigo_2013_2024_abnt_p4.*` consumido por
`build_capa_artigo.py`. Ele não aparece no índice público.

## 5. Mapeamento de arquivos

### 5.1 Artigo atual

| Antigo | Novo |
|---|---|
| `docs/artigo_2013_2024.md` | `docs/artigo/en/artigo_2013_2024.md` |
| `docs/artigo_2013_2024.docx` | `docs/artigo/en/artigo_2013_2024.docx` |
| `docs/artigo_2013_2024.pdf` | `docs/artigo/en/artigo_2013_2024.pdf` |
| `docs/artigo_2013_2024_pt.md` | `docs/artigo/pt/artigo_2013_2024_pt.md` |
| `docs/artigo_2013_2024_pt.docx` | `docs/artigo/pt/artigo_2013_2024_pt.docx` |
| `docs/artigo_2013_2024_pt.pdf` | `docs/artigo/pt/artigo_2013_2024_pt.pdf` |
| `docs/artigo_2013_2024_abnt.md` | `docs/artigo/abnt/artigo_2013_2024_abnt.md` |
| `docs/artigo_2013_2024_abnt.docx` | `docs/artigo/abnt/artigo_2013_2024_abnt.docx` |
| `docs/artigo_2013_2024_abnt.pdf` | `docs/artigo/abnt/artigo_2013_2024_abnt.pdf` |
| `docs/artigo_2013_2024_abnt_completo.pdf` | `docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf` |
| `docs/capa_folha_rosto_artigo.docx` | `docs/artigo/abnt/capa_folha_rosto_artigo.docx` |
| `docs/capa_folha_rosto_artigo.pdf` | `docs/artigo/abnt/capa_folha_rosto_artigo.pdf` |
| `docs/resumo_artigo_orientador.md` | `docs/artigo/resumo/resumo_artigo_orientador.md` |
| `docs/resumo_artigo_orientador.docx` | `docs/artigo/resumo/resumo_artigo_orientador.docx` |
| `docs/resumo_artigo_orientador.pdf` | `docs/artigo/resumo/resumo_artigo_orientador.pdf` |

### 5.2 Defesa

| Antigo | Novo |
|---|---|
| `docs/guia_estudo_banca.md` | `docs/defesa/guia_estudo_banca.md` |
| `docs/guia_estudo_banca.docx` | `docs/defesa/guia_estudo_banca.docx` |
| `docs/guia_estudo_banca.pdf` | `docs/defesa/guia_estudo_banca.pdf` |
| `docs/matematica_para_defesa.md` | `docs/defesa/matematica_para_defesa.md` |
| `docs/matematica_para_defesa.docx` | `docs/defesa/matematica_para_defesa.docx` |
| `docs/matematica_para_defesa.pdf` | `docs/defesa/matematica_para_defesa.pdf` |

### 5.3 Dados e validação

| Antigo | Novo |
|---|---|
| `docs/data_dictionary.md` | `docs/dados/data_dictionary.md` |
| `docs/auditoria_fase1.md` | `docs/dados/auditoria_fase1.md` |
| `docs/auditoria_dados.md` | `docs/dados/auditoria_dados.md` |
| `docs/analise_cartoes.md` | `docs/dados/analise_cartoes.md` |
| `docs/analise_publico_arbitragem.md` | `docs/dados/analise_publico_arbitragem.md` |
| `docs/fontes_externas.md` | `docs/dados/fontes_externas.md` |
| `docs/validacao_cruzada.md` | `docs/dados/validacao_cruzada.md` |
| `docs/validacao_campeoes.md` | `docs/dados/validacao_campeoes.md` |
| `docs/validacao_cruzada_2013_2024.md` | `docs/dados/validacao_cruzada_2013_2024.md` |
| `docs/validacao_campeoes_2013_2024.md` | `docs/dados/validacao_campeoes_2013_2024.md` |

### 5.4 Orientação

| Antigo | Novo |
|---|---|
| `docs/decisoes_orientador.md` | `docs/orientacao/decisoes_orientador.md` |
| `docs/comunicacoes_pendentes.md` | `docs/orientacao/comunicacoes_pendentes.md` |
| `docs/email_orientador_preparado.txt` | `docs/orientacao/emails/email_orientador_preparado.txt` |
| `docs/email_autor_dataset_preparado.txt` | `docs/orientacao/emails/email_autor_dataset_preparado.txt` |

### 5.5 Legado

| Antigo | Novo |
|---|---|
| `docs/arquivo/cap1_rascunho.md` … `cap7_rascunho.md` | `docs/arquivo/capitulos/` |
| `docs/arquivo/monografia_esqueleto.md` | `docs/arquivo/capitulos/monografia_esqueleto.md` |
| `docs/arquivo/referencial_fichamentos.md` | `docs/arquivo/capitulos/referencial_fichamentos.md` |
| `docs/monografia_v2.md` | `docs/arquivo/monografia_2006_2024/monografia_v2.md` |
| `docs/monografia_draft_abnt.docx` | `docs/arquivo/monografia_2006_2024/monografia_draft_abnt.docx` |
| `docs/monografia_draft_abnt.pdf` | `docs/arquivo/monografia_2006_2024/monografia_draft_abnt.pdf` |
| `docs/introducao.tex` | `docs/arquivo/monografia_2006_2024/latex/introducao.tex` |
| `docs/referencias.bib` | `docs/arquivo/monografia_2006_2024/latex/referencias.bib` |
| `docs/resumo_orientador.md` | `docs/arquivo/resumo_orientador.md` |
| `docs/apresentacao_roteiro.md` | `docs/arquivo/apresentacao_roteiro.md` |
| `docs/qa_final.md` | `docs/arquivo/qa_final.md` |
| `docs/artigo_2013_2024_teste_estrutura.md` | `docs/arquivo/versoes_artigo/teste_estrutura/` |
| `docs/artigo_2013_2024_teste_estrutura.docx` | `docs/arquivo/versoes_artigo/teste_estrutura/` |
| `docs/artigo_2013_2024_teste_estrutura.pdf` | `docs/arquivo/versoes_artigo/teste_estrutura/` |
| `docs/artigo_2013_2024_teste_estrutura_abnt.md` | `docs/arquivo/versoes_artigo/teste_estrutura_abnt/` |
| `docs/artigo_2013_2024_teste_estrutura_abnt.docx` | `docs/arquivo/versoes_artigo/teste_estrutura_abnt/` |
| `docs/artigo_2013_2024_teste_estrutura_abnt.pdf` | `docs/arquivo/versoes_artigo/teste_estrutura_abnt/` |
| `docs/artigo_2013_2024_abnt_p3.docx` | `docs/arquivo/versoes_artigo/abnt_p3/` |
| `docs/artigo_2013_2024_abnt_p3.pdf` | `docs/arquivo/versoes_artigo/abnt_p3/` |
| `docs/artigo_2013_2024_abnt_p4.docx` | `docs/.build/artigo_2013_2024_abnt_p4.docx` |
| `docs/artigo_2013_2024_abnt_p4.pdf` | `docs/.build/artigo_2013_2024_abnt_p4.pdf` |

`docs/arquivo/README.md` permanece e passa a descrever toda a estrutura do
legado. `docs/monografia_final.pdf`, quando existir, vai para
`docs/arquivo/monografia_2006_2024/monografia_final.pdf`.

Os arquivos `p3` são artefatos locais de build: ficam no arquivo, mas o
diretório é ignorado e não será versionado. O `p4` é insumo do pacote
completo e fica em `docs/.build/`, também ignorado.

### 5.6 Processo

`docs/superpowers/plans/` e `docs/superpowers/specs/` permanecem onde estão.
São registro histórico do processo, não entrega.

## 6. Ajustes de referências

### 6.1 Builders

| Arquivo | Ajuste |
|---|---|
| `scripts/build_artigo.py` | `ENTRADA_EN`, `SAIDA_EN`, `ENTRADA_PT`, `SAIDA_PT` para `docs/artigo/en` e `docs/artigo/pt`; criar diretórios de saída. |
| `scripts/build_artigo_abnt.py` | `ENTRADA`, `SAIDA` para `docs/artigo/abnt`; `SAIDA_P4` para `docs/.build`; criar diretórios. |
| `scripts/build_capa_artigo.py` | `SAIDA` e `COMPLETO` para `docs/artigo/abnt`; `ARTIGO` para `docs/.build/artigo_2013_2024_abnt_p4.pdf`. |
| `scripts/build_resumo_artigo.py` | `ENTRADA`/`SAIDA` para `docs/artigo/resumo`; criar diretório. |
| `scripts/build_guia_banca.py` | `ENTRADA`/`SAIDA` para `docs/defesa`; criar diretório. |
| `scripts/build_docx.py` | `ENTRADA`/`SAIDA` para `docs/arquivo/monografia_2006_2024`; criar diretório. |
| `scripts/check_monografia.py` | caminho padrão para `docs/arquivo/monografia_2006_2024/monografia_v2.md`. |
| `scripts/audit_data.py` | leituras de `docs/monografia_v2.md` e `docs/analise_publico_arbitragem.md` para os novos caminhos. |
| `scripts/analyze_cards.py` | `RELATORIO` para `docs/dados/analise_cartoes.md`; docstring e mensagem de erro para `docs/dados/fontes_externas.md`. |
| `scripts/parse_fbref.py` | docstring para `docs/dados/fontes_externas.md`. |

Os docstrings e comentários dos builders também devem citar os novos caminhos,
para que a documentação de uso não fique defasada.

### 6.2 Testes

| Arquivo | Ajuste |
|---|---|
| `tests/test_review_fixes.py` | caminho da monografia. |
| `tests/test_check_monografia_guard.py` | caminho da monografia nas quatro leituras. |

### 6.3 CI

`.github/workflows/ci.yml`:

- copiar/comparar `docs/arquivo/monografia_2006_2024/monografia_draft_abnt.docx`;
- comparar `docs/dados/analise_cartoes.md`;
- manter o restante da cadeia inalterado.

### 6.4 Documentação e aplicação

| Arquivo | Ajuste |
|---|---|
| `README.md` | atualizar caminhos, separar “Artigo (entrega atual)” de “Monografia 2006–2024 (arquivo)” e apontar para `docs/README.md`. |
| `AGENTS.md` | atualizar árvore, “where to look”, convenções e comandos; deixar claro que o artigo é a entrega atual e a monografia é legado reproduzível. |
| `app.py` | referências textuais a `docs/data_dictionary.md` e `docs/auditoria_fase1.md`. |
| `data/external/README.md` | referências a `docs/analise_publico_arbitragem.md` e `docs/fontes_externas.md`. |
| `docs/README.md` | novo índice. |
| `docs/arquivo/README.md` | índice do legado. |
| `docs/arquivo/capitulos/*.md` | links internos para `docs/arquivo/capitulos/...`. |
| `docs/arquivo/monografia_2006_2024/monografia_v2.md` | links internos para os novos caminhos. |
| `docs/arquivo/qa_final.md` | links internos para os novos caminhos. |
| `docs/dados/fontes_externas.md` | links para `docs/dados/...`. |
| `docs/dados/analise_cartoes.md` | link para `docs/dados/fontes_externas.md`. |
| `docs/dados/analise_publico_arbitragem.md` | link para `docs/dados/fontes_externas.md`. |
| `docs/dados/auditoria_dados.md` | link para `docs/dados/analise_cartoes.md`. |
| `docs/orientacao/decisoes_orientador.md` | caminhos das entregas e dos e-mails. |
| `docs/orientacao/comunicacoes_pendentes.md` | caminhos dos e-mails e das decisões. |
| `docs/orientacao/emails/*.txt` | links dos PDFs do artigo. |
| `docs/artigo/resumo/resumo_artigo_orientador.md` | links dos PDFs do artigo. |

### 6.5 Links de figuras

Os markdowns do artigo e do resumo usam `../figuras/...` porque estão em
`docs/`. Com a nova profundidade, os links passam a ser:

- `docs/artigo/en/artigo_2013_2024.md`: `../../../figuras/...`
- `docs/artigo/pt/artigo_2013_2024_pt.md`: `../../../figuras/...`
- `docs/artigo/abnt/artigo_2013_2024_abnt.md`: `../../../figuras/...`
- `docs/artigo/resumo/resumo_artigo_orientador.md`: `../../../figuras/...`
- `docs/arquivo/versoes_artigo/teste_estrutura/...`: `../../../../figuras/...`
- `docs/arquivo/versoes_artigo/teste_estrutura_abnt/...`: `../../../../figuras/...`

Os builders `build_artigo.py`, `build_artigo_abnt.py` e
`build_resumo_artigo.py` resolvem imagens relativas ao diretório do markdown,
então esses links precisam estar corretos. `build_docx.py` já resolve
`figuras/...` a partir da raiz e não muda.

### 6.6 `.gitignore`

- Substituir as exceções dos PDFs para os novos caminhos:
  - `docs/artigo/en/artigo_2013_2024.pdf`
  - `docs/artigo/pt/artigo_2013_2024_pt.pdf`
  - `docs/artigo/abnt/artigo_2013_2024_abnt.pdf`
  - `docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf`
  - `docs/artigo/abnt/capa_folha_rosto_artigo.pdf`
  - `docs/artigo/resumo/resumo_artigo_orientador.pdf`
  - `docs/defesa/guia_estudo_banca.pdf`
  - `docs/defesa/matematica_para_defesa.pdf`
  - `docs/arquivo/monografia_2006_2024/monografia_draft_abnt.pdf`
  - `docs/arquivo/monografia_2006_2024/monografia_final.pdf`
  - `docs/arquivo/versoes_artigo/teste_estrutura/artigo_2013_2024_teste_estrutura.pdf`
  - `docs/arquivo/versoes_artigo/teste_estrutura_abnt/artigo_2013_2024_teste_estrutura_abnt.pdf`
- Adicionar `docs/.build/` e `docs/arquivo/versoes_artigo/abnt_p3/` como
  diretórios ignorados.
- Remover as regras antigas de `docs/artigo_2013_2024_abnt_p3.docx` e
  `_p4.docx`.

## 7. Ordem de execução

1. Atualizar `.gitignore` antes dos `git mv`, para que PDFs rastreados não
   sejam tratados como ignorados no destino.
2. Criar os diretórios novos.
3. Mover os arquivos com `git mv` (ou `mv` para os ignorados).
4. Atualizar builders, testes, CI e documentação.
5. Atualizar os links internos e os links de figuras.
6. Rodar a validação.
7. Revisar `git diff --stat` e `git status`.

## 8. Validação

Comandos mínimos:

```bash
python3 scripts/check_monografia.py
python3 -m pytest tests/ -q -m "not integration"
python3 -m pytest tests/ -q          # se a base local existir
python3 scripts/build_artigo.py
python3 scripts/build_artigo.py --pt
python3 scripts/build_artigo_abnt.py
python3 scripts/build_artigo_abnt.py --inicio 4
python3 scripts/build_capa_artigo.py
python3 scripts/build_resumo_artigo.py
python3 scripts/build_guia_banca.py
python3 scripts/build_docx.py
```

Conferências:

- contagens de páginas: EN 9, PT 10, ABNT 16, completo 19, resumo 2,
  guia 12, matemática 7, monografia draft 57;
- `grep -R` por caminhos antigos em `scripts/`, `tests/`, `.github/`,
  `README.md`, `AGENTS.md` e `docs/` não deve encontrar referências vivas;
- `git status` deve mostrar renames, não pares de deleção/adição;
- `docs/` na raiz deve conter apenas `README.md`, `artigo/`, `defesa/`,
  `dados/`, `orientacao/`, `arquivo/` e `superpowers/`.

## 9. Riscos e mitigações

| Risco | Mitigação |
|---|---|
| `git mv` falhar porque o destino é ignorado | Atualizar `.gitignore` antes de mover. |
| Testes quebrarem por caminho antigo da monografia | Atualizar os dois arquivos de teste e rodar a suíte completa. |
| CI quebrar no DOCX da monografia | Atualizar `ci.yml` e validar o caminho novo. |
| Imagens do artigo não aparecerem no DOCX/PDF | Atualizar os links relativos e regenerar os três formatos. |
| `build_capa_artigo.py` não achar o p4 | Mover o p4 para `docs/.build/` e atualizar o builder. |
| Perda de histórico no Git | Usar `git mv` para arquivos rastreados e revisar `git status` antes de commitar. |
| Links históricos em `docs/superpowers/` ficarem obsoletos | Aceitável: são registro de processo, não documentação viva; não serão reescritos. |

## 10. Critérios de aceite

- `docs/` raiz limpa e navegável, com `README.md` explicando atual x legado.
- Artigo, defesa, dados, orientação e legado separados por finalidade.
- Monografia 2006–2024 e versões antigas em `docs/arquivo/`.
- Nenhum script, teste ou workflow apontando para caminho antigo.
- Builders regeneram os artefatos nos novos caminhos.
- Suíte de testes e auditoria da monografia passam.
- Nenhuma alteração de conteúdo científico; apenas caminhos, links e índices.

## 11. Premissas

- A monografia 2006–2024 é legado, mas continua reproduzível e auditável.
- O artigo 2013–2024 é a entrega atual.
- `docs/arquivo/` é o nome definitivo da área de legado.
- `docs/superpowers/` permanece como registro de processo.
- O guia `matematica_para_defesa` passa a ser versionado junto com o guia da
  banca.
