# Artigo em LaTeX

Versão tipográfica do artigo em português (2013–2024), com equações
renderizadas, tabelas e figuras.

- Fonte: `artigo_2013_2024.tex`
- PDF: `artigo_2013_2024.pdf` (A4, 14 p.)
- Script: `scripts/build_latex.py`

## Como compilar

```bash
# uma vez
sudo pacman -S --needed tectonic

# sempre que o .tex mudar
python3 scripts/build_latex.py
```

O Tectonic é autocontido: baixa apenas os pacotes que o documento usa, sem
exigir TeX Live completo. O script também aceita `TECTONIC=/caminho/do/binario`.

## Relação com o Markdown

O texto canônico continua em `docs/artigo/pt/artigo_2013_2024_pt.md`, que
alimenta DOCX e PDF pelo pipeline antigo. Esta versão LaTeX reproduz o mesmo
conteúdo e os mesmos números; mudanças de texto precisam ser aplicadas nos dois
arquivos até que o `.tex` seja promovido a fonte única.

## Estrutura

- `mathptmx` + `T1`: Times para texto e matemática.
- A4, margens 3/2/3/2 cm, entrelinha 1,5, recuo 1,25 cm (padrão ABNT).
- `booktabs` nas tabelas, legenda acima; figuras com legenda abaixo.
- Referências em ordem alfabética, com recuo suspenso.
