# Rascunho — Capítulo 2. Referencial teórico

> Montado a partir de `docs/arquivo/capitulos/referencial_fichamentos.md` (fichas 1–5).
> [TODO] marca o que exige o aluno.

## 2.1 A vantagem de jogar em casa

Fenômeno documentado em diversos esportes coletivos, define-se operacionalmente,
desde Pollard (1986, *apud* Almeida et al., 2011), pelo percentual de pontos
conquistados pelos mandantes: acima de 50% em competição equilibrada de ida e
volta indica vantagem. O método — incluindo empates no cálculo — é o adotado
neste trabalho (ver §3.4) e está descrito em texto aberto em Matos, Amaro e
Pollard (2020), que o compara a alternativas de quantificação. Fatores
associados na literatura: torcida, arbitragem, familiaridade com o campo e
deslocamentos (Nevill; Holder, 1999, *apud* Almeida et al., 2011).

## 2.2 Evidências no futebol brasileiro

Silva e Moreira (2008) encontraram para a Série A (2002/03–2006/07) 64,9 ± 2,2%,
acima de Alemanha, Argentina, Espanha, Inglaterra, Itália e Portugal (só a França
não diferiu) — primeira âncora numérica nacional. Almeida et al. (2011), em
2003–2009 (n = 5.497), reportaram Série B (69 ± 2,3%) acima da Série A
(65 ± 2,3%), com grande effect size (η² = 0,57), aventando viagens e condições
de campo como explicação; usaram o mandante nominal da CBF, convenção mantida
aqui. Ribeiro et al. (2022), em 2018–2020 (n = 2.280), observaram queda na Série A coincidente
com torcida ausente e estreia do VAR (2019) — sem atribuição causal isolada,
posição também adotada aqui. Atenção às escalas: Ribeiro usa ((H−A)/A)×100%,
não Pollard; os valores não são diretamente comparáveis.

## 2.3 Análise de dados e visualização como apoio à decisão

A análise de negócios descritiva — isto é, BI — é o nível de entrada da taxonomia
analítica, respondendo "O que aconteceu?" (Sharda; Delen; Turban, 2019, Cap. 3),
o que legitima o escopo exclusivamente descritivo deste trabalho. Sua interface
típica é o dashboard: "visual display of the most important information needed to
achieve one or more objectives; consolidated and arranged on a single screen so
the information can be monitored at a glance" (Few, 2006, Cap. 1). O `app.py`
segue a definição — tela única por aba, cartões de KPIs, séries e tabela com
drill-down — e evita os erros catalogados no Cap. 3 (tela estourada, contexto
insuficiente, precisão excessiva, decoração inútil), buscando a simplicidade do
Cap. 5: só o necessário, condensado sem perda de sentido.

## Síntese

VC persistente no Brasil (~65% Pollard), sensível a contexto e sem causa única
estabelecida. Este trabalho não propõe nova teoria: estende a série (2006–2024,
granularidade anual), audita a base e entrega a análise em sistema reproduzível.
