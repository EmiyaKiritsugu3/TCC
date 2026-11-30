# Artigo em LaTeX

Fontes canônicas da renderização final do artigo 2013–2024, nas três versões.
O Markdown em `docs/artigo/{pt,en,abnt}/` continua como texto de trabalho; os
PDFs oficiais saem daqui.

| Versão | Fonte | PDF final |
|---|---|---|
| Português | `artigo_2013_2024_pt.tex` | `docs/artigo/pt/artigo_2013_2024_pt.pdf` |
| Inglês | `artigo_2013_2024_en.tex` | `docs/artigo/en/artigo_2013_2024.pdf` |
| ABNT | `artigo_2013_2024_abnt.tex` | `docs/artigo/abnt/artigo_2013_2024_abnt.pdf` |
| ABNT completo | ABNT + `capa_folha_rosto_artigo.pdf` | `docs/artigo/abnt/artigo_2013_2024_abnt_completo.pdf` |

## Como compilar

```bash
# uma vez
sudo pacman -S --needed tectonic

# todas as versões
python3 scripts/build_latex.py

# uma versão
python3 scripts/build_latex.py --target pt
python3 scripts/build_latex.py --target en
python3 scripts/build_latex.py --target abnt

# ABNT + capa, folha de rosto e folha de avaliação
python3 scripts/build_latex.py --target abnt --completo
```

O Tectonic é autocontido: baixa apenas os pacotes que o documento usa, sem
exigir TeX Live completo. O script aceita `TECTONIC=/caminho/do/binario` e
`--check` para validar o ambiente.

## Estrutura

- `mathptmx` + `T1`: Times para texto e matemática.
- A4, margens 3/2/3/2 cm, entrelinha 1,5, recuo 1,25 cm (padrão ABNT).
- `booktabs` nas tabelas, legenda acima; figuras com legenda abaixo.
- Referências em ordem alfabética, com recuo suspenso.
- A versão ABNT usa seções primárias em caixa alta, citações AUTOR (ano),
  referências NBR 6023, abstract e fonte sob cada figura.

## Relação com o Markdown

O `.tex` reproduz o conteúdo e os números do Markdown correspondente. Ao mudar
o texto, atualize os dois: o Markdown alimenta o DOCX e o `.tex` gera o PDF
final. `scripts/build_artigo.py` e `scripts/build_artigo_abnt.py` continuam
existindo apenas para o DOCX.
