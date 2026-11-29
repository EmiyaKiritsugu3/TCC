# Arquivo — materiais históricos

Esta pasta reúne o legado do TCC. A entrega atual é o artigo 2013–2024 em
`docs/artigo/`; o conteúdo daqui não deve ser citado como versão vigente.

## Estrutura

- `capitulos/` — rascunhos `cap1`–`cap7`, esqueleto da monografia e
  fichamentos do referencial.
- `monografia_2006_2024/` — texto consolidado da monografia 2006–2024,
  rascunho ABNT em DOCX/PDF e fontes LaTeX.
- `versoes_artigo/` — versões de teste da estrutura do artigo.
  `versoes_artigo/abnt_p3/` é um artefato local de build, ignorado e não
  versionado.
- `resumo_orientador.md` — resumo executivo da monografia antiga.
- `apresentacao_roteiro.md` — roteiro do deck de 2006–2024.
- `qa_final.md` — registro de QA da monografia.

A monografia antiga continua reproduzível:

```bash
.venv/bin/python scripts/build_docx.py
.venv/bin/python scripts/check_monografia.py
```
