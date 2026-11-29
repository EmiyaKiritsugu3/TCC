# Organização da pasta `docs/` — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reorganizar `docs/` por finalidade, isolar o legado 2006–2024 e manter builders, testes e CI funcionando.

**Architecture:** A execução é em camadas: primeiro `.gitignore` e um checker de aceite; depois artigo, defesa, dados, orientação e legado; por fim índices e auditoria. Cada camada move arquivos e atualiza todas as referências antes do commit, para que o repositório continue utilizável entre tarefas.

**Tech Stack:** Python 3.11, `pathlib`, `git mv`, pytest, LibreOffice, Poppler (`pdfinfo`, `pdfunite`), Markdown/DOCX/PDF.

**Spec:** `docs/superpowers/specs/2026-11-27-organizacao-docs-design.md`

## Global Constraints

- Não alterar o conteúdo científico do artigo, do resumo ou da monografia; apenas caminhos, links e índices.
- A monografia 2006–2024 continua reproduzível; não removê-la.
- Atualizar `.gitignore` antes de `git mv` de PDFs rastreados.
- Usar `git mv` para arquivos rastreados e `mv` para arquivos não rastreados/ignorados.
- Os caminhos novos são exatamente os da spec; não inventar nomes alternativos.
- Links de figuras: artigo/resumo em `docs/artigo/*/` usam `../../../figuras/...`; versões arquivadas em `docs/arquivo/versoes_artigo/*/` usam `../../../../figuras/...`.
- Testes rápidos: `106 passed, 11 deselected`. Suíte completa: `117 passed` quando a base local existe.
- Nenhum modelo ou serviço pago.

## Review Focus

- `git mv` para destino ignorado falha ou deixa o arquivo fora do Git se o `.gitignore` não for atualizado antes.
- Links de figuras com profundidade errada quebram a geração de DOCX/PDF sem falhar o build.
- Builders, testes e CI ainda apontando para caminhos antigos após a movimentação.
- Testes que leem `docs/monografia_v2.md` diretamente.
- Exceções de PDF no `.gitignore` perdidas, fazendo PDFs rastreados virarem untracked.
- Referências vivas em `docs/` que continuam apontando para o nível raiz antigo.

---

### Task 1: Base segura, `.gitignore` e checker de aceite

**Files:**
- Modify: `.gitignore`
- Create: `scripts/check_docs_layout.py`

**Interfaces:**
- Consumes: nothing.
- Produces: branch `feat/organiza-docs`; `.gitignore` pronto para os novos caminhos; checker que valida a árvore final.

- [ ] **Step 1: Criar a branch de trabalho**

```bash
git switch -c feat/organiza-docs
```

Se a branch já existir, usar `git switch feat/organiza-docs`.

- [ ] **Step 2: Capturar o baseline**

```bash
python3 -m pytest tests/ -q -m "not integration"
python3 scripts/check_monografia.py
for f in docs/artigo_2013_2024.pdf docs/artigo_2013_2024_pt.pdf \
         docs/artigo_2013_2024_abnt.pdf docs/artigo_2013_2024_abnt_completo.pdf \
         docs/resumo_artigo_orientador.pdf docs/guia_estudo_banca.pdf \
         docs/matematica_para_defesa.pdf docs/monografia_draft_abnt.pdf; do
  printf '%s: ' "$f"; pdfinfo "$f" | awk '/^Pages:/ {print $2}'
done
```

Expected: `106 passed, 11 deselected`; `check_monografia.py` exit 0; páginas `9, 10, 16, 19, 2, 12, 7, 57`.

- [ ] **Step 3: Atualizar o bloco de PDFs do `.gitignore`**

Substituir as exceções antigas por:

```gitignore
*.pdf
!apresentacao/apresentacao_tcc.pdf
!apresentacao/apresentacao_artigo_2013_2024.pdf
!apresentacao/apresentacao_banca_2013_2024.pdf
!apresentacao/apresentacao_5min_2013_2024.pdf
!docs/artigo/en/artigo_2013_2024.pdf
!docs/artigo/pt/artigo_2013_2024_pt.pdf
!docs/artigo/abnt/artigo_2013_2024_abnt.pdf
!docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf
!docs/artigo/abnt/capa_folha_rosto_artigo.pdf
!docs/artigo/resumo/resumo_artigo_orientador.pdf
!docs/defesa/guia_estudo_banca.pdf
!docs/defesa/matematica_para_defesa.pdf
!docs/arquivo/monografia_2006_2024/monografia_draft_abnt.pdf
!docs/arquivo/monografia_2006_2024/monografia_final.pdf
!docs/arquivo/versoes_artigo/teste_estrutura/artigo_2013_2024_teste_estrutura.pdf
!docs/arquivo/versoes_artigo/teste_estrutura_abnt/artigo_2013_2024_teste_estrutura_abnt.pdf
```

Na seção do exemplo do orientador, substituir as regras antigas de `p3`/`p4` por:

```gitignore
artigo_exemplo/
docs/.build/
docs/arquivo/versoes_artigo/abnt_p3/
```

- [ ] **Step 4: Criar os diretórios de destino**

```bash
mkdir -p docs/artigo/en docs/artigo/pt docs/artigo/abnt docs/artigo/resumo
mkdir -p docs/defesa docs/dados docs/orientacao/emails
mkdir -p docs/arquivo/capitulos docs/arquivo/monografia_2006_2024/latex
mkdir -p docs/arquivo/versoes_artigo/teste_estrutura
mkdir -p docs/arquivo/versoes_artigo/teste_estrutura_abnt
mkdir -p docs/arquivo/versoes_artigo/abnt_p3 docs/.build
```

- [ ] **Step 5: Escrever `scripts/check_docs_layout.py`**

O script deve:

1. Calcular `RAIZ = Path(__file__).resolve().parent.parent`.
2. Verificar que existem, no mínimo:

```text
docs/README.md
docs/artigo/en/artigo_2013_2024.md
docs/artigo/pt/artigo_2013_2024_pt.md
docs/artigo/abnt/artigo_2013_2024_abnt.md
docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf
docs/artigo/resumo/resumo_artigo_orientador.md
docs/defesa/guia_estudo_banca.md
docs/defesa/matematica_para_defesa.md
docs/dados/data_dictionary.md
docs/dados/validacao_cruzada_2013_2024.md
docs/orientacao/decisoes_orientador.md
docs/arquivo/monografia_2006_2024/monografia_v2.md
docs/arquivo/versoes_artigo/teste_estrutura/artigo_2013_2024_teste_estrutura.md
```

3. Verificar que **não** existem:

```text
docs/artigo_2013_2024.md
docs/artigo_2013_2024_pt.md
docs/artigo_2013_2024_abnt.md
docs/resumo_artigo_orientador.md
docs/guia_estudo_banca.md
docs/matematica_para_defesa.md
docs/data_dictionary.md
docs/validacao_cruzada_2013_2024.md
docs/decisoes_orientador.md
docs/monografia_v2.md
docs/monografia_draft_abnt.docx
docs/analise_cartoes.md
docs/analise_publico_arbitragem.md
docs/fontes_externas.md
docs/qa_final.md
docs/apresentacao_roteiro.md
docs/resumo_orientador.md
docs/artigo_2013_2024_teste_estrutura.md
docs/artigo_2013_2024_teste_estrutura_abnt.md
docs/arquivo/cap1_rascunho.md
```

4. Procurar strings de caminhos antigos nos arquivos vivos: `scripts/*.py`, `tests/*.py`, `.github/workflows/ci.yml`, `README.md`, `AGENTS.md`, `app.py`, `data/external/README.md` e nos markdowns de `docs/artigo`, `docs/defesa`, `docs/dados` e `docs/orientacao`. Ignorar `docs/arquivo/` e `docs/superpowers/` (histórico).
5. Confirmar que os builders citam os caminhos novos: `docs/artigo/en` em `build_artigo.py`, `docs/artigo/abnt` em `build_artigo_abnt.py`, `docs/.build` em `build_capa_artigo.py`, `docs/artigo/resumo` em `build_resumo_artigo.py`, `docs/defesa` em `build_guia_banca.py`, `docs/arquivo/monografia_2006_2024` em `build_docx.py` e `check_monografia.py`.
6. Imprimir `OK: organização de docs válida` e sair com 0, ou listar cada falha e sair com 1.

- [ ] **Step 6: Rodar o checker para confirmar que ele falha**

```bash
python3 scripts/check_docs_layout.py
```

Expected: exit 1, listando caminhos ausentes. Isso é o teste de aceite antes da implementação.

- [ ] **Step 7: Commitar a base**

```bash
git add .gitignore scripts/check_docs_layout.py
git commit -m "chore: prepara organizacao de docs"
```

---

### Task 2: Artigo em inglês e português

**Files:**
- Move: `docs/artigo_2013_2024.md`, `.docx`, `.pdf` → `docs/artigo/en/`
- Move: `docs/artigo_2013_2024_pt.md`, `.docx`, `.pdf` → `docs/artigo/pt/`
- Modify: `scripts/build_artigo.py`
- Modify: `docs/artigo/en/artigo_2013_2024.md`, `docs/artigo/pt/artigo_2013_2024_pt.md` (links de figuras)

**Interfaces:**
- Consumes: `.gitignore` da Task 1.
- Produces: `docs/artigo/en/artigo_2013_2024.{md,docx,pdf}`, `docs/artigo/pt/artigo_2013_2024_pt.{md,docx,pdf}`.

- [ ] **Step 1: Rodar o checker**

```bash
python3 scripts/check_docs_layout.py
```

Expected: falha nos caminhos de `docs/artigo/en` e `docs/artigo/pt`.

- [ ] **Step 2: Mover os arquivos**

```bash
git mv docs/artigo_2013_2024.md docs/artigo/en/
git mv docs/artigo_2013_2024.docx docs/artigo/en/
git mv docs/artigo_2013_2024.pdf docs/artigo/en/
git mv docs/artigo_2013_2024_pt.md docs/artigo/pt/
git mv docs/artigo_2013_2024_pt.docx docs/artigo/pt/
git mv docs/artigo_2013_2024_pt.pdf docs/artigo/pt/
```

- [ ] **Step 3: Atualizar `scripts/build_artigo.py`**

Substituir o bloco de constantes por:

```python
ENTRADA_EN = RAIZ / "docs" / "artigo" / "en" / "artigo_2013_2024.md"
SAIDA_EN = RAIZ / "docs" / "artigo" / "en" / "artigo_2013_2024.docx"
ENTRADA_PT = RAIZ / "docs" / "artigo" / "pt" / "artigo_2013_2024_pt.md"
SAIDA_PT = RAIZ / "docs" / "artigo" / "pt" / "artigo_2013_2024_pt.docx"
```

Antes de `doc.save(saida)`, adicionar `saida.parent.mkdir(parents=True, exist_ok=True)`. Atualizar o docstring para os novos caminhos.

- [ ] **Step 4: Corrigir os links de figuras**

```bash
sed -i 's#](\.\./figuras/#](../../../figuras/#g' \
  docs/artigo/en/artigo_2013_2024.md \
  docs/artigo/pt/artigo_2013_2024_pt.md
```

Expected: cada linha de figura começa com `![...](../../../figuras/...`.

- [ ] **Step 5: Gerar os dois artigos**

```bash
python3 scripts/build_artigo.py
python3 scripts/build_artigo.py --pt
```

- [ ] **Step 6: Verificar páginas e figuras**

```bash
pdfinfo docs/artigo/en/artigo_2013_2024.pdf | awk '/^Pages:/ {print $2}'
pdfinfo docs/artigo/pt/artigo_2013_2024_pt.pdf | awk '/^Pages:/ {print $2}'
pdftotext docs/artigo/en/artigo_2013_2024.pdf - | grep -c "Figure 1"
pdftotext docs/artigo/pt/artigo_2013_2024_pt.pdf - | grep -c "Figura 1"
```

Expected: `9`, `10`, contagem `>= 1` em ambos.

- [ ] **Step 7: Rodar o checker**

```bash
python3 scripts/check_docs_layout.py
```

Expected: ainda falha em outras áreas, mas não em `docs/artigo/en` nem `docs/artigo/pt`.

- [ ] **Step 8: Commitar**

```bash
git add docs/artigo/en docs/artigo/pt scripts/build_artigo.py
git commit -m "refactor: move artigo en e pt"
```

---

### Task 3: Artigo ABNT e pacote completo

**Files:**
- Move: `docs/artigo_2013_2024_abnt.md`, `.docx`, `.pdf` → `docs/artigo/abnt/`
- Move: `docs/artigo_2013_2024_abnt_completo.pdf` → `docs/artigo/abnt/`
- Move: `docs/capa_folha_rosto_artigo.docx`, `.pdf` → `docs/artigo/abnt/`
- Move: `docs/artigo_2013_2024_abnt_p4.docx`, `.pdf` → `docs/.build/`
- Modify: `scripts/build_artigo_abnt.py`, `scripts/build_capa_artigo.py`
- Modify: `docs/artigo/abnt/artigo_2013_2024_abnt.md` (links de figuras)

**Interfaces:**
- Consumes: Task 2 (branch and `.gitignore`).
- Produces: `docs/artigo/abnt/artigo_2013_2024_abnt.{md,docx,pdf}`, `docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf`, `docs/artigo/abnt/capa_folha_rosto_artigo.{docx,pdf}`, `docs/.build/artigo_2013_2024_abnt_p4.*`.

- [ ] **Step 1: Mover os arquivos rastreados**

```bash
git mv docs/artigo_2013_2024_abnt.md docs/artigo/abnt/
git mv docs/artigo_2013_2024_abnt.docx docs/artigo/abnt/
git mv docs/artigo_2013_2024_abnt.pdf docs/artigo/abnt/
git mv docs/artigo_2013_2024_abnt_completo.pdf docs/artigo/abnt/
git mv docs/capa_folha_rosto_artigo.docx docs/artigo/abnt/
git mv docs/capa_folha_rosto_artigo.pdf docs/artigo/abnt/
```

- [ ] **Step 2: Mover o p4 para `.build`**

```bash
mv docs/artigo_2013_2024_abnt_p4.docx docs/.build/ 2>/dev/null || true
mv docs/artigo_2013_2024_abnt_p4.pdf docs/.build/ 2>/dev/null || true
```

Expected: `.build/` contém os dois arquivos, se existirem.

- [ ] **Step 3: Atualizar `scripts/build_artigo_abnt.py`**

Substituir as constantes por:

```python
ENTRADA = RAIZ / "docs" / "artigo" / "abnt" / "artigo_2013_2024_abnt.md"
SAIDA = RAIZ / "docs" / "artigo" / "abnt" / "artigo_2013_2024_abnt.docx"
SAIDA_P4 = RAIZ / "docs" / ".build" / "artigo_2013_2024_abnt_p4.docx"
```

Adicionar `saida.parent.mkdir(parents=True, exist_ok=True)` antes de salvar.

- [ ] **Step 4: Atualizar `scripts/build_capa_artigo.py`**

Substituir as constantes por:

```python
SAIDA = RAIZ / "docs" / "artigo" / "abnt" / "capa_folha_rosto_artigo.docx"
ARTIGO = RAIZ / "docs" / ".build" / "artigo_2013_2024_abnt_p4.pdf"
COMPLETO = RAIZ / "docs" / "artigo" / "abnt" / "artigo_2013_2024_abnt_completo.pdf"
```

Adicionar `SAIDA.parent.mkdir(parents=True, exist_ok=True)` antes de salvar.

- [ ] **Step 5: Corrigir os links de figuras do ABNT**

```bash
sed -i 's#](\.\./figuras/#](../../../figuras/#g' \
  docs/artigo/abnt/artigo_2013_2024_abnt.md
```

- [ ] **Step 6: Gerar o corpo com numeração iniciando em 4 e o pacote completo**

```bash
python3 scripts/build_artigo_abnt.py --inicio 4
python3 scripts/build_capa_artigo.py
```

- [ ] **Step 7: Verificar páginas e capa**

```bash
pdfinfo docs/artigo/abnt/artigo_2013_2024_abnt.pdf | awk '/^Pages:/ {print $2}'
pdfinfo docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf | awk '/^Pages:/ {print $2}'
pdftotext docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf - | head -20 | grep -i "UNIVERSIDADE FEDERAL"
```

Expected: `16`, `19`, e a capa contém a universidade.

- [ ] **Step 8: Commitar**

```bash
git add docs/artigo/abnt scripts/build_artigo_abnt.py scripts/build_capa_artigo.py
git commit -m "refactor: move artigo abnt"
```

---

### Task 4: Resumo para o orientador

**Files:**
- Move: `docs/resumo_artigo_orientador.md`, `.docx`, `.pdf` → `docs/artigo/resumo/`
- Modify: `scripts/build_resumo_artigo.py`
- Modify: `docs/artigo/resumo/resumo_artigo_orientador.md` (links de figuras)

**Interfaces:**
- Consumes: Task 2.
- Produces: `docs/artigo/resumo/resumo_artigo_orientador.{md,docx,pdf}`.

- [ ] **Step 1: Mover os arquivos**

```bash
git mv docs/resumo_artigo_orientador.md docs/artigo/resumo/
git mv docs/resumo_artigo_orientador.docx docs/artigo/resumo/
git mv docs/resumo_artigo_orientador.pdf docs/artigo/resumo/
```

- [ ] **Step 2: Atualizar `scripts/build_resumo_artigo.py`**

Substituir as constantes por:

```python
ENTRADA = RAIZ / "docs" / "artigo" / "resumo" / "resumo_artigo_orientador.md"
SAIDA = RAIZ / "docs" / "artigo" / "resumo" / "resumo_artigo_orientador.docx"
```

Adicionar `SAIDA.parent.mkdir(parents=True, exist_ok=True)` antes de salvar. Atualizar o docstring.

- [ ] **Step 3: Corrigir os links de figuras**

```bash
sed -i 's#](\.\./figuras/#](../../../figuras/#g' \
  docs/artigo/resumo/resumo_artigo_orientador.md
```

- [ ] **Step 4: Gerar o resumo**

```bash
python3 scripts/build_resumo_artigo.py
```

- [ ] **Step 5: Verificar**

```bash
pdfinfo docs/artigo/resumo/resumo_artigo_orientador.pdf | awk '/^Pages:/ {print $2}'
pdftotext docs/artigo/resumo/resumo_artigo_orientador.pdf - | grep -c "Figura 1"
```

Expected: `2`, contagem `>= 1`.

- [ ] **Step 6: Commitar**

```bash
git add docs/artigo/resumo scripts/build_resumo_artigo.py
git commit -m "refactor: move resumo do artigo"
```

---

### Task 5: Materiais de defesa

**Files:**
- Move: `docs/guia_estudo_banca.md`, `.docx`, `.pdf` → `docs/defesa/`
- Move: `docs/matematica_para_defesa.md`, `.docx`, `.pdf` → `docs/defesa/`
- Modify: `scripts/build_guia_banca.py` (constantes + mudança de argparse já presente no working tree)

**Interfaces:**
- Consumes: Task 1.
- Produces: `docs/defesa/guia_estudo_banca.{md,docx,pdf}`, `docs/defesa/matematica_para_defesa.{md,docx,pdf}`.

- [ ] **Step 1: Mover o guia da banca**

```bash
git mv docs/guia_estudo_banca.md docs/defesa/
git mv docs/guia_estudo_banca.docx docs/defesa/
git mv docs/guia_estudo_banca.pdf docs/defesa/
```

- [ ] **Step 2: Mover o guia de matemática**

```bash
mv docs/matematica_para_defesa.md docs/defesa/
mv docs/matematica_para_defesa.docx docs/defesa/
mv docs/matematica_para_defesa.pdf docs/defesa/
git add docs/defesa/matematica_para_defesa.md docs/defesa/matematica_para_defesa.docx docs/defesa/matematica_para_defesa.pdf
```

- [ ] **Step 3: Atualizar `scripts/build_guia_banca.py`**

Substituir as constantes por:

```python
ENTRADA = RAIZ / "docs" / "defesa" / "guia_estudo_banca.md"
SAIDA = RAIZ / "docs" / "defesa" / "guia_estudo_banca.docx"
```

Manter o suporte a `--entrada`, `--saida` e `--titulo` que já está no working tree. Adicionar `args.saida.parent.mkdir(parents=True, exist_ok=True)` antes de salvar. Atualizar o docstring.

- [ ] **Step 4: Gerar os dois guias**

```bash
python3 scripts/build_guia_banca.py
python3 scripts/build_guia_banca.py \
  --entrada docs/defesa/matematica_para_defesa.md \
  --saida docs/defesa/matematica_para_defesa.docx \
  --titulo "Matemática mínima para defender o artigo"
```

- [ ] **Step 5: Verificar**

```bash
pdfinfo docs/defesa/guia_estudo_banca.pdf | awk '/^Pages:/ {print $2}'
pdfinfo docs/defesa/matematica_para_defesa.pdf | awk '/^Pages:/ {print $2}'
```

Expected: `12`, `7`.

- [ ] **Step 6: Commitar**

```bash
git add docs/defesa scripts/build_guia_banca.py
git commit -m "refactor: move materiais de defesa"
```

---

### Task 6: Dados, auditorias e validações

**Files:**
- Move: `docs/data_dictionary.md`, `docs/auditoria_fase1.md`, `docs/auditoria_dados.md`, `docs/analise_cartoes.md`, `docs/analise_publico_arbitragem.md`, `docs/fontes_externas.md`, `docs/validacao_cruzada.md`, `docs/validacao_campeoes.md`, `docs/validacao_cruzada_2013_2024.md`, `docs/validacao_campeoes_2013_2024.md` → `docs/dados/`
- Modify: `scripts/audit_data.py`, `scripts/analyze_cards.py`, `scripts/parse_fbref.py`
- Modify: `.github/workflows/ci.yml`
- Modify: internal links in the moved data docs

**Interfaces:**
- Consumes: Task 2.
- Produces: `docs/dados/*.md`; `RELATORIO` de cartões em `docs/dados/analise_cartoes.md`.

- [ ] **Step 1: Mover os documentos**

```bash
git mv docs/data_dictionary.md docs/dados/
git mv docs/auditoria_fase1.md docs/dados/
git mv docs/auditoria_dados.md docs/dados/
git mv docs/analise_cartoes.md docs/dados/
git mv docs/analise_publico_arbitragem.md docs/dados/
git mv docs/fontes_externas.md docs/dados/
git mv docs/validacao_cruzada.md docs/dados/
git mv docs/validacao_campeoes.md docs/dados/
git mv docs/validacao_cruzada_2013_2024.md docs/dados/
git mv docs/validacao_campeoes_2013_2024.md docs/dados/
```

- [ ] **Step 2: Atualizar `scripts/audit_data.py`**

Trocar apenas a leitura do relatório externo:

```python
report = (RAIZ / "docs" / "dados" / "analise_publico_arbitragem.md").read_text()
mono = (RAIZ / "docs" / "monografia_v2.md").read_text()
```

A linha da monografia continua no caminho antigo até a Task 8, quando será movida.

- [ ] **Step 3: Atualizar `scripts/analyze_cards.py` e `scripts/parse_fbref.py`**

Em `analyze_cards.py`:

```python
RELATORIO = RAIZ / "docs" / "dados" / "analise_cartoes.md"
```

Trocar `docs/fontes_externas.md` por `docs/dados/fontes_externas.md` no docstring e na mensagem de erro.

Em `parse_fbref.py`, trocar `docs/fontes_externas.md` por `docs/dados/fontes_externas.md` no docstring.

- [ ] **Step 4: Atualizar o CI**

Em `.github/workflows/ci.yml`, trocar:

```yaml
docs/analise_cartoes.md
```

por:

```yaml
docs/dados/analise_cartoes.md
```

- [ ] **Step 5: Atualizar links internos dos documentos movidos**

Trocar, nos arquivos de `docs/dados/`:

- `docs/analise_cartoes.md` → `docs/dados/analise_cartoes.md`
- `docs/analise_publico_arbitragem.md` → `docs/dados/analise_publico_arbitragem.md`
- `docs/fontes_externas.md` → `docs/dados/fontes_externas.md`
- `docs/auditoria_fase1.md` → `docs/dados/auditoria_fase1.md`
- `docs/validacao_cruzada.md` → `docs/dados/validacao_cruzada.md`
- `docs/validacao_campeoes.md` → `docs/dados/validacao_campeoes.md`

Não alterar referências dentro de `docs/arquivo/` ou `docs/superpowers/` nesta task.

- [ ] **Step 6: Validar**

```bash
python3 scripts/audit_data.py
python3 -m pytest tests/ -q -m "not integration"
```

Expected: auditoria sem falhas e `106 passed, 11 deselected`.

- [ ] **Step 7: Commitar**

```bash
git add docs/dados scripts/audit_data.py scripts/analyze_cards.py scripts/parse_fbref.py .github/workflows/ci.yml
git commit -m "refactor: move docs de dados"
```

---

### Task 7: Orientação e comunicação

**Files:**
- Move: `docs/decisoes_orientador.md`, `docs/comunicacoes_pendentes.md` → `docs/orientacao/`
- Move: `docs/email_orientador_preparado.txt`, `docs/email_autor_dataset_preparado.txt` → `docs/orientacao/emails/`
- Modify: internal links in these four files

**Interfaces:**
- Consumes: Tasks 2–6.
- Produces: `docs/orientacao/decisoes_orientador.md`, `docs/orientacao/comunicacoes_pendentes.md`, `docs/orientacao/emails/*.txt`.

- [ ] **Step 1: Mover os arquivos**

```bash
git mv docs/decisoes_orientador.md docs/orientacao/
git mv docs/comunicacoes_pendentes.md docs/orientacao/
git mv docs/email_orientador_preparado.txt docs/orientacao/emails/
git mv docs/email_autor_dataset_preparado.txt docs/orientacao/emails/
```

- [ ] **Step 2: Atualizar caminhos nos documentos**

Aplicar o mapa de caminhos da spec a:

- `docs/orientacao/decisoes_orientador.md`
- `docs/orientacao/comunicacoes_pendentes.md`
- `docs/orientacao/emails/email_orientador_preparado.txt`
- `docs/orientacao/emails/email_autor_dataset_preparado.txt`

Links principais: artigo EN/PT/ABNT/completo, resumo, monografia, auditorias e validações.

- [ ] **Step 3: Verificar referências antigas**

```bash
grep -RIn --exclude-dir=.git -E 'docs/(artigo_2013_2024|resumo_artigo_orientador|monografia_v2|analise_cartoes|decisoes_orientador|comunicacoes_pendentes)' docs/orientacao || true
```

Expected: sem saída.

- [ ] **Step 4: Commitar**

```bash
git add docs/orientacao
git commit -m "refactor: move docs de orientacao"
```

---

### Task 8: Legado — monografia, capítulos e versões antigas

**Files:**
- Move: `docs/arquivo/cap1_rascunho.md` … `cap7_rascunho.md`, `monografia_esqueleto.md`, `referencial_fichamentos.md` → `docs/arquivo/capitulos/`
- Move: `docs/monografia_v2.md`, `docs/monografia_draft_abnt.docx`, `.pdf` → `docs/arquivo/monografia_2006_2024/`
- Move: `docs/introducao.tex`, `docs/referencias.bib` → `docs/arquivo/monografia_2006_2024/latex/`
- Move: `docs/artigo_2013_2024_teste_estrutura.*` → `docs/arquivo/versoes_artigo/teste_estrutura/`
- Move: `docs/artigo_2013_2024_teste_estrutura_abnt.*` → `docs/arquivo/versoes_artigo/teste_estrutura_abnt/`
- Move: `docs/artigo_2013_2024_abnt_p3.*` → `docs/arquivo/versoes_artigo/abnt_p3/`
- Move: `docs/resumo_orientador.md`, `docs/apresentacao_roteiro.md`, `docs/qa_final.md` → `docs/arquivo/`
- Modify: `scripts/build_docx.py`, `scripts/check_monografia.py`, `scripts/audit_data.py`, `tests/test_review_fixes.py`, `tests/test_check_monografia_guard.py`, `.github/workflows/ci.yml`
- Modify: legacy internal links and `docs/arquivo/README.md`

**Interfaces:**
- Consumes: Tasks 2–7.
- Produces: todo o legado em `docs/arquivo/`; monografia reproduzível em `docs/arquivo/monografia_2006_2024/`.

- [ ] **Step 1: Mover os capítulos e fichamentos**

```bash
git mv docs/arquivo/cap1_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/cap2_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/cap3_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/cap4_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/cap5_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/cap6_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/cap7_rascunho.md docs/arquivo/capitulos/
git mv docs/arquivo/monografia_esqueleto.md docs/arquivo/capitulos/
git mv docs/arquivo/referencial_fichamentos.md docs/arquivo/capitulos/
```

- [ ] **Step 2: Mover a monografia e o LaTeX**

```bash
git mv docs/monografia_v2.md docs/arquivo/monografia_2006_2024/
git mv docs/monografia_draft_abnt.docx docs/arquivo/monografia_2006_2024/
git mv docs/monografia_draft_abnt.pdf docs/arquivo/monografia_2006_2024/
mv docs/introducao.tex docs/arquivo/monografia_2006_2024/latex/
mv docs/referencias.bib docs/arquivo/monografia_2006_2024/latex/
git add docs/arquivo/monografia_2006_2024/latex/introducao.tex docs/arquivo/monografia_2006_2024/latex/referencias.bib
```

- [ ] **Step 3: Mover as versões antigas do artigo**

```bash
git mv docs/artigo_2013_2024_teste_estrutura.md docs/arquivo/versoes_artigo/teste_estrutura/
git mv docs/artigo_2013_2024_teste_estrutura.docx docs/arquivo/versoes_artigo/teste_estrutura/
git mv docs/artigo_2013_2024_teste_estrutura.pdf docs/arquivo/versoes_artigo/teste_estrutura/
git mv docs/artigo_2013_2024_teste_estrutura_abnt.md docs/arquivo/versoes_artigo/teste_estrutura_abnt/
git mv docs/artigo_2013_2024_teste_estrutura_abnt.docx docs/arquivo/versoes_artigo/teste_estrutura_abnt/
git mv docs/artigo_2013_2024_teste_estrutura_abnt.pdf docs/arquivo/versoes_artigo/teste_estrutura_abnt/
mv docs/artigo_2013_2024_abnt_p3.docx docs/arquivo/versoes_artigo/abnt_p3/ 2>/dev/null || true
mv docs/artigo_2013_2024_abnt_p3.pdf docs/arquivo/versoes_artigo/abnt_p3/ 2>/dev/null || true
```

- [ ] **Step 4: Mover o resumo, o roteiro e o QA antigos**

```bash
git mv docs/resumo_orientador.md docs/arquivo/
git mv docs/apresentacao_roteiro.md docs/arquivo/
git mv docs/qa_final.md docs/arquivo/
```

- [ ] **Step 5: Atualizar `scripts/build_docx.py`**

Substituir as constantes por:

```python
ENTRADA = RAIZ / "docs" / "arquivo" / "monografia_2006_2024" / "monografia_v2.md"
SAIDA = RAIZ / "docs" / "arquivo" / "monografia_2006_2024" / "monografia_draft_abnt.docx"
```

Adicionar `SAIDA.parent.mkdir(parents=True, exist_ok=True)` antes de salvar.

- [ ] **Step 6: Atualizar `scripts/check_monografia.py`**

No `argparse`, trocar o default para:

```python
default=RAIZ / "docs" / "arquivo" / "monografia_2006_2024" / "monografia_v2.md",
```

- [ ] **Step 7: Atualizar `scripts/audit_data.py`**

Trocar a leitura da monografia para:

```python
mono = (RAIZ / "docs" / "arquivo" / "monografia_2006_2024" / "monografia_v2.md").read_text()
```

- [ ] **Step 8: Atualizar os testes**

Em `tests/test_review_fixes.py` e `tests/test_check_monografia_guard.py`, substituir todas as ocorrências de:

```python
RAIZ / "docs" / "monografia_v2.md"
```

por:

```python
RAIZ / "docs" / "arquivo" / "monografia_2006_2024" / "monografia_v2.md"
```

- [ ] **Step 9: Atualizar o CI**

Trocar:

```yaml
cp docs/monografia_draft_abnt.docx /tmp/monografia_antiga.docx
if texto("/tmp/monografia_antiga.docx") != texto("docs/monografia_draft_abnt.docx"):
```

por:

```yaml
cp docs/arquivo/monografia_2006_2024/monografia_draft_abnt.docx /tmp/monografia_antiga.docx
if texto("/tmp/monografia_antiga.docx") != texto("docs/arquivo/monografia_2006_2024/monografia_draft_abnt.docx"):
```

- [ ] **Step 10: Atualizar links internos do legado**

Aplicar o mapa de caminhos da spec em:

- `docs/arquivo/README.md`
- `docs/arquivo/capitulos/*.md`
- `docs/arquivo/monografia_2006_2024/monografia_v2.md`
- `docs/arquivo/qa_final.md`

Atualizar o `docs/arquivo/README.md` para descrever `capitulos/`, `monografia_2006_2024/` e `versoes_artigo/`, e apontar a entrega atual para `docs/artigo/`.

- [ ] **Step 11: Corrigir os links de figuras das versões arquivadas**

```bash
sed -i 's#](\.\./figuras/#](../../../../figuras/#g' \
  docs/arquivo/versoes_artigo/teste_estrutura/artigo_2013_2024_teste_estrutura.md \
  docs/arquivo/versoes_artigo/teste_estrutura_abnt/artigo_2013_2024_teste_estrutura_abnt.md
```

- [ ] **Step 12: Validar**

```bash
python3 scripts/check_monografia.py
python3 scripts/build_docx.py
python3 -m pytest tests/ -q -m "not integration"
python3 -m pytest tests/ -q
```

Expected: auditoria exit 0; DOCX gerado; `106 passed, 11 deselected`; `117 passed` se a base local existir.

- [ ] **Step 13: Commitar**

```bash
git add docs/arquivo scripts/build_docx.py scripts/check_monografia.py scripts/audit_data.py \
  tests/test_review_fixes.py tests/test_check_monografia_guard.py .github/workflows/ci.yml
git commit -m "refactor: arquiva monografia e versoes antigas"
```

---

### Task 9: Índices, README raiz e AGENTS

**Files:**
- Create: `docs/README.md`
- Modify: `README.md`, `AGENTS.md`, `app.py`, `data/external/README.md`
- Modify: `.github/workflows/ci.yml` (adicionar o checker)

**Interfaces:**
- Consumes: Tasks 2–8.
- Produces: índice de `docs/`; documentação raiz apontando para os caminhos novos; checker no CI.

- [ ] **Step 1: Criar `docs/README.md`**

Conteúdo mínimo:

```markdown
# Documentação do TCC

## Entrega atual — artigo 2013–2024
- `artigo/en/` — artigo em inglês
- `artigo/pt/` — artigo em português
- `artigo/abnt/` — artigo ABNT, capa e pacote completo
- `artigo/resumo/` — resumo para o orientador

## Defesa
- `defesa/guia_estudo_banca.*`
- `defesa/matematica_para_defesa.*`

## Dados e validação
- `dados/` — dicionário, auditorias, análises e validações

## Orientação
- `orientacao/` — decisões, pendências e e-mails

## Legado
- `arquivo/` — monografia 2006–2024, capítulos e versões antigas

## Processo
- `superpowers/` — planos e specs históricos
```

- [ ] **Step 2: Atualizar o `README.md` raiz**

Trocar todos os caminhos antigos pelo mapa da spec. Na seção “Monografia”, separar:

- “Artigo (entrega atual)” — `docs/artigo/README` ou `docs/artigo/abnt/`;
- “Monografia 2006–2024 (arquivo)” — `docs/arquivo/monografia_2006_2024/monografia_v2.md`.

Adicionar um link para `docs/README.md` na seção “Estrutura”.

- [ ] **Step 3: Atualizar o `AGENTS.md`**

Atualizar a árvore para mostrar `docs/artigo/`, `docs/defesa/`, `docs/dados/`, `docs/orientacao/` e `docs/arquivo/`.

Nas linhas de “WHERE TO LOOK”:

- “Edit the current article” → `docs/artigo/abnt/artigo_2013_2024_abnt.md` (e equivalentes EN/PT).
- “Edit the legacy monograph” → `docs/arquivo/monografia_2006_2024/monografia_v2.md`.
- “Read validation conclusions” → `docs/dados/validacao_*` e `docs/arquivo/qa_final.md`.

Nas convenções:

- `docs/artigo/` é a entrega atual; `docs/arquivo/` é material histórico.
- Rodar `scripts/check_monografia.py` antes de alterar números da monografia legada.

- [ ] **Step 4: Atualizar `app.py` e `data/external/README.md`**

Trocar:

- `docs/data_dictionary.md` → `docs/dados/data_dictionary.md`
- `docs/auditoria_fase1.md` → `docs/dados/auditoria_fase1.md`
- `docs/analise_publico_arbitragem.md` → `docs/dados/analise_publico_arbitragem.md`
- `docs/fontes_externas.md` → `docs/dados/fontes_externas.md`

- [ ] **Step 5: Adicionar o checker ao CI**

Em `.github/workflows/ci.yml`, depois do passo de smoke tests e antes dos testes, adicionar:

```yaml
      - name: Conferir organizacao de docs
        run: python3 scripts/check_docs_layout.py
```

- [ ] **Step 6: Rodar o checker e o grep de referências antigas**

```bash
python3 scripts/check_docs_layout.py
grep -RIn --exclude-dir=.git --exclude-dir=.venv --exclude-dir=node_modules \
  --exclude=check_docs_layout.py \
  -E 'docs/(artigo_2013_2024|resumo_artigo_orientador|monografia_v2|analise_cartoes|decisoes_orientador|guia_estudo_banca)' \
  scripts tests .github README.md AGENTS.md app.py data/external docs/artigo docs/defesa docs/dados docs/orientacao || true
```

Expected: checker `OK`; grep sem saída.

- [ ] **Step 7: Commitar**

```bash
git add docs/README.md README.md app.py data/external/README.md .github/workflows/ci.yml
git commit -m "docs: atualiza indices e referencias"
```

---

### Task 10: Auditoria final

**Files:**
- No new files; only fixes if a check fails.

**Interfaces:**
- Consumes: all previous tasks.
- Produces: confirmação de que a árvore final funciona de ponta a ponta.

- [ ] **Step 1: Rodar a cadeia completa de builds**

```bash
python3 scripts/build_artigo.py
python3 scripts/build_artigo.py --pt
python3 scripts/build_artigo_abnt.py
python3 scripts/build_artigo_abnt.py --inicio 4
python3 scripts/build_capa_artigo.py
python3 scripts/build_resumo_artigo.py
python3 scripts/build_guia_banca.py
python3 scripts/build_guia_banca.py \
  --entrada docs/defesa/matematica_para_defesa.md \
  --saida docs/defesa/matematica_para_defesa.docx \
  --titulo "Matemática mínima para defender o artigo"
python3 scripts/build_docx.py
```

- [ ] **Step 2: Conferir páginas**

```bash
for f in docs/artigo/en/artigo_2013_2024.pdf \
         docs/artigo/pt/artigo_2013_2024_pt.pdf \
         docs/artigo/abnt/artigo_2013_2024_abnt.pdf \
         docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf \
         docs/artigo/resumo/resumo_artigo_orientador.pdf \
         docs/defesa/guia_estudo_banca.pdf \
         docs/defesa/matematica_para_defesa.pdf \
         docs/arquivo/monografia_2006_2024/monografia_draft_abnt.pdf; do
  printf '%s: ' "$f"; pdfinfo "$f" | awk '/^Pages:/ {print $2}'
done
```

Expected: `9, 10, 16, 19, 2, 12, 7, 57`.

- [ ] **Step 3: Rodar testes e auditoria**

```bash
python3 scripts/check_monografia.py
python3 -m pytest tests/ -q -m "not integration"
python3 -m pytest tests/ -q
python3 scripts/audit_data.py
```

Expected: auditoria exit 0; `106 passed, 11 deselected`; `117 passed`; auditoria de dados sem falhas.

- [ ] **Step 4: Rodar o checker e revisar o status**

```bash
python3 scripts/check_docs_layout.py
git status --short
git diff --stat
```

Expected: `OK: organização de docs válida`; `git status` sem arquivos fora do esperado; `git diff --stat` mostra apenas movimentações e ajustes de caminho.

- [ ] **Step 5: Corrigir e commitar eventuais sobras**

Se houver correções, adicionar apenas os arquivos corrigidos (não usar `git add -A`):

```bash
git add <arquivos-corrigidos>
git commit -m "chore: valida reorganizacao de docs"
```

Se não houver alterações, não criar commit vazio; registrar o resultado na resposta final.
