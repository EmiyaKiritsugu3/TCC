# Matemática mínima para defender o artigo

> **Objetivo:** entender o suficiente para explicar cada fórmula, saber por que ela existe, interpretar os números e reconhecer o que ela **não** prova. Você não precisa derivar o IRLS, a covariância cluster-robusta ou a teoria assintótica do bootstrap. Precisa saber o que esses instrumentos fazem e como ler o resultado.

---

## 0. O que você precisa saber — e o que não precisa

**Precisa saber explicar:**

1. O índice de Pollard.
2. O modelo de mudança de nível e a escolha de 2019.
3. O modelo de Poisson ataque–defesa, a identificação e a interpretação de `exp(β)`.
4. O ICC como razão de variâncias.
5. O DiD de cartões/pênaltis — se você mantiver essa extensão.
6. O que é bootstrap e por que a diferença pré/pós usa cluster de temporada.
7. O que é Spearman e por que 0,08 ≠ 0,41.

**Não precisa saber derivar:**

- IRLS (mínimos quadrados reponderados iterativamente).
- A fórmula completa da covariância cluster-robusta.
- A prova de consistência do bootstrap.
- A verossimilhança completa do Poisson com 84 parâmetros.
- A derivação da distribuição assintótica do ICC.

Se perguntarem, a resposta honesta é: **“estimei por máxima verossimilhança via IRLS; a implementação está no script; a interpretação não depende de eu derivar o otimizador.”**

---

## 1. Índice de Pollard

### Fórmula

```text
Pollard = 100 × P_H / (P_H + P_A)
```

- `P_H`: pontos totais conquistados pelos mandantes.
- `P_A`: pontos totais conquistados pelos visitantes.
- `100`: transforma a fração em porcentagem.

### O que significa

- **50%**: mandante e visitante ficaram com a mesma parcela dos pontos.
- **63,0%**: o mandante ficou com 63,0% dos pontos, 13,0 p.p. acima da neutralidade.
- **100%**: o mandante venceu tudo.
- **0%**: o visitante venceu tudo.

### Exemplo de lousa

5 vitórias do mandante, 3 empates, 2 vitórias do visitante:

```text
P_H = 5×3 + 3×1 = 18
P_A = 2×3 + 3×1 = 9
Pollard = 100 × 18/27 = 66,7%
```

O mandante venceu 50% dos jogos, mas ficou com 66,7% dos pontos. **Pollard não é taxa de vitória.**

### O que não prova

- Não controla a qualidade das equipes.
- Não é probabilidade de vitória.
- Não é causal.
- É sensível ao número de empates.

### Frase de defesa

“O Pollard é a parcela dos pontos que ficou com o mandante. Cinquenta por cento é neutralidade; 63% significa 63% dos pontos, não 63% de vitórias. É uma medida descritiva; o Poisson entra para separar a qualidade das equipes.”

---

## 2. Modelo de mudança de nível

### Fórmula

```text
y_t = α + β · 1(t ≥ τ) + ε_t
```

- `y_t`: Pollard da temporada `t`.
- `α`: média antes da quebra.
- `β`: mudança de nível depois da quebra.
- `τ`: ano de quebra candidato.
- `1(t ≥ τ)`: vale 1 depois do corte e 0 antes.
- `ε_t`: erro.

### Como o corte é escolhido

Para cada `τ` candidato, o modelo estima duas médias constantes: antes e depois. O `τ` escolhido é o que **minimiza a soma dos quadrados dos resíduos** (SSE). O artigo exige pelo menos três temporadas de cada lado.

O melhor corte é **2019**:

| Corte | Média pré | Média pós | SSE |
|---:|---:|---:|---:|
| 2018 | 64,07 | 62,20 | 116,47 |
| **2019** | **64,98** | **60,98** | **78,78** |
| 2020 | 64,59 | 60,73 | 83,25 |

2019 tem o menor SSE. 2020 tem SSE maior, então o modelo não escolhe 2020.

### O que significa o resultado

- Pré: **65,0%**.
- Pós: **61,0%**.
- Diferença: **4,0 p.p.**
- IC bootstrap por cluster: **0,9–6,6** (ou −6,6 a −0,9 na direção pós − pré).
- O objeto robusto é a **diferença entre as médias**, não a data exata.
- 2019 coincide com o VAR; o modelo **não identifica a causa**.

### Frase de defesa

“O corte não foi escolhido no olho. Eu estimo o ano que minimiza a soma dos quadrados dos resíduos, com pelo menos três temporadas de cada lado. O mínimo é 2019; 2020 tem SSE maior. Mas o ano é impreciso e coincide com o VAR, então não atribuo causalidade.”

---

## 3. Modelo de Poisson ataque–defesa

### 3.1 A distribuição

```text
P(Y = k) = e^(−λ) · λ^k / k!
```

- `Y`: número de gols.
- `λ`: número esperado de gols.
- Média = variância = `λ`.

O modelo não prevê “o placar”; ele estima a **taxa esperada** de gols.

### 3.2 A regressão

Para o mandante `i` contra o visitante `j` na temporada `t`:

```text
log λ_casa = μ + a_i − d_j + γ + δ·1(t ≥ 2019) + θ_t
log λ_fora = μ + a_j − d_i + θ_t
```

- `a_i`: ataque da equipe `i`.
- `d_j`: defesa da equipe `j`; sinal negativo porque defesa melhor reduz o `λ` do adversário.
- `γ`: vantagem de casa antes de 2019.
- `δ`: mudança da vantagem de casa depois de 2019.
- `θ_t`: efeito fixo de temporada.
- `log`: garante que `λ` seja positivo.

### 3.3 Identificação

Ataque e defesa só são identificados **relativos**. O artigo usa uma equipe de referência com `a = d = 0`. Os demais parâmetros são relativos a ela. Também seria possível impor `Σ a_i = Σ d_i = 0`.

Interpretação:

- `a_i = 0,25` → `exp(0,25) = 1,28`: 28% mais gols que a referência, contra a mesma defesa.
- `d_i = 0,20` → `exp(−0,20) = 0,82`: o adversário marca 18% menos contra essa defesa.

### 3.4 Interpretação dos coeficientes

- `exp(γ) − 1 = +56,5%`: antes de 2019, o mandante marcava 56,5% mais gols, controlando ataque, defesa e temporada.
- `exp(γ + δ) − 1 = +37,7%`: depois de 2019.
- `exp(δ) − 1 = −12,0%`: o multiplicador de gols do mandante caiu 12,0%.
- O prêmio em pontos percentuais caiu **18,8 p.p.** (56,5 − 37,7), uma redução relativa de **33,3%**.

**Cuidado:** 12,0% é a queda do **multiplicador** de gols do mandante, não uma queda de 12,0% no total de gols nem na diferença absoluta casa−fora. O total de gols pode até subir; a diferença absoluta depende também do nível das taxas esperadas.

### 3.5 Estimação

- Máxima verossimilhança poissoniana.
- IRLS: mínimos quadrados reponderados iterativamente.
- 4.559 partidas → 9.118 observações de gols.
- 84 parâmetros: 36 equipes × 2 − 2 da referência + intercepto + casa + interação + 11 dummies de temporada.
- Erros-padrão cluster-robustos por partida: os dois placares do mesmo jogo são correlacionados.
- Dispersão de Pearson 0,925: próxima de 1; sem evidência de superdispersão.

### 3.6 O que não precisa

- Não precisa derivar o IRLS.
- Não precisa decorar a matriz de covariância.
- Não precisa defender 84 coeficientes.
- Não precisa dizer que o modelo prevê placares.

### Frase de defesa

“Poisson é um modelo para contagens. Eu trato os gols de cada equipe como Poisson com média λ; o log de λ depende do ataque da equipe, da defesa do adversário, da temporada e do efeito de casa. Uso uma equipe de referência para identificar ataque e defesa. O coeficiente de casa vira o multiplicador de gols; a interação com pós-2019 testa a mudança. É descritivo, não causal.”

---

## 4. ICC — correlação intraclasse

### Fórmula

```text
HA_it = μ + u_i + e_it
ICC = σ²_u / (σ²_u + σ²_e)
```

- `HA_it`: vantagem por equipe-temporada (pontos em casa − pontos fora por jogo).
- `u_i`: efeito de equipe.
- `e_it`: resíduo equipe-temporada.
- `σ²_u`: variância entre equipes.
- `σ²_e`: variância dentro das equipes/temporadas.

### Resultado

- ICC = **0,0223** = **2,2%**.
- Variância entre: 0,0039.
- Variância dentro: 0,1702.
- 97,8% dentro.
- 240 equipe-temporadas; 36 clubes.

### O que significa

Apenas 2,2% da variância da vantagem por equipe-temporada está **entre equipes**. A maior parte é variação equipe-temporada. A vantagem é predominantemente um fenômeno da liga; a decomposição **não** permite afirmar que seja um traço permanente de clube.

### O que não significa

- Não significa “2,2% dos clubes têm vantagem”.
- Não é um ranking de clubes.
- Não estima parâmetros por clube.
- Um modelo hierárquico seria necessário para separar efeito persistente de ruído.

### Frase de defesa

“O ICC é a razão entre a variância entre equipes e a variância total. Deu 2,2%, então o componente entre clubes é pequeno; a maior parte é variação equipe-temporada. Isso não permite rankear clubes; para isso seria preciso um modelo hierárquico.”

---

## 5. DiD de cartões e pênaltis (opcional)

### Fórmula

```text
D_ijt = β_0 + β_1·Post_t + α_i + α_j + ε_ijt
```

- `D_ijt`: diferença de cartões amarelos casa−fora.
- `Post_t = 1` para 2020.
- `α_i`, `α_j`: efeitos fixos de mandante e visitante.
- `β_1`: coeficiente de diferença-em-diferenças; mede a mudança adicional da diferença casa−fora em 2020, relativamente à mudança de 2019, sob a hipótese de tendências paralelas. A amostra é restrita a 2019–2020 (`n = 760`); a leitura causal exige essa hipótese, que não é testada aqui.

### Resultado

- Cartões: `β_1 = +0,35` (EP 0,190; IC −0,03 a +0,72; n = 760).
- Pênaltis convertidos: `+0,05` (EP 0,052; IC −0,06 a +0,15).
- O IC inclui zero; leitura sugestiva, não conclusiva.
- 2020 mistura pandemia, calendário, protocolos e VAR.

### O que não significa

- Não prova viés de arbitragem.
- Não isola o efeito da torcida.
- Pênaltis: só convertidos; sem marcados/perdidos.

### Frase de defesa

“O DiD compara a diferença casa−fora em 2020 com a de 2019, controlando efeitos fixos de equipe. O ponto é +0,35, mas o IC inclui zero e 2020 é um conjunto de tratamentos. É um exercício descritivo, não um teste causal.”

---

## 6. Bootstrap e Spearman

### Bootstrap

- Reamostra partidas com reposição para estimar a incerteza.
- IC percentil 2,5%–97,5%.
- Para a diferença pré/pós, reamostra **temporadas inteiras** dentro de cada período (cluster bootstrap), porque a unidade do corte é a temporada.
- 4.000 reamostragens para o IC geral; 5.000 para a diferença.

**Frase:** “O bootstrap responde ‘quanto esse número varia se eu reamostrar os dados?’. Para a mudança, reamostro temporadas, não partidas soltas, porque a dependência dentro da temporada é o que importa.”

### Spearman

- Correlação entre ranks; mede associação monotônica.
- Público × vantagem: **0,08** (fraca).
- Público × pontos: **0,41** (forte/moderada).
- Excluindo 30 zeros esparsos: 0,08 e 0,39.
- Não é causal; público é endógeno.

**Frase:** “Spearman é uma correlação de ranks. O público tem associação fraca com a vantagem e forte com a força do clube, então ele separa clubes grandes de pequenos, mas não explica a vantagem dentro do clube.”

---

## 7. Como explicar cada fórmula em três frases

1. **Pollard:** “É a fração dos pontos que ficou com o mandante. 50% é neutro. 63% é a parcela de pontos, não de vitórias.”
2. **Mudança:** “Estimamos duas médias, antes e depois de um corte. O corte que minimiza o erro é 2019. A diferença é 4,0 p.p.; a data é imprecisa e não é causal.”
3. **Poisson:** “Gols são contagens; modelamos o log da média. Ataque, defesa e temporada entram como efeitos; a casa é um parâmetro separado. `exp(β)` dá o efeito multiplicativo.”
4. **ICC:** “É a variância entre equipes dividida pela variância total. 2,2% é pequeno; a vantagem é da liga, não um traço de clube.”
5. **DiD:** “Compara a mudança de 2019 para 2020 com efeitos fixos de equipe. O ponto é +0,35, mas o IC inclui zero; é sugestivo, não causal.”

---

## 8. Perguntas de banca sobre a matemática

**1. Por que não usar média de gols em vez de Poisson?**
Porque a média mistura qualidade das equipes, defesa do adversário, temporada e mando. O Poisson separa esses componentes.

**2. O que é `λ`?**
É o número esperado de gols. O modelo estima `log λ` como função de ataque, defesa, temporada e casa.

**3. O que é `exp(β)`?**
É o efeito multiplicativo. Se `β = 0,448`, `exp(0,448) = 1,565`, ou +56,5%.

**4. Por que a equipe de referência?**
Porque ataque e defesa só são identificados relativos. A referência fixa a escala; os demais são diferenças.

**5. Por que erros cluster por partida?**
Porque os dois placares da mesma partida são correlacionados. O cluster absorve essa dependência.

**6. O que é dispersão de Pearson?**
Uma medida de ajuste do Poisson. 0,925 é próxima de 1; não há evidência de superdispersão.

**7. Por que não negative binomial?**
Porque a dispersão está próxima de 1. Se fosse maior, a binomial negativa seria mais adequada.

**8. Por que não Dixon–Coles?**
Porque o foco é o parâmetro de casa, não a previsão exata de placar. A correção de placares baixos é uma extensão.

**9. O que é o ICC?**
A razão entre a variância entre equipes e a variância total. 2,2% significa que o componente entre clubes é pequeno.

**10. O que é o DiD?**
Diferenças-em-diferenças: compara a mudança de um grupo tratado com a mudança de um grupo de comparação. Aqui, 2020 vs. 2019, com efeitos fixos de equipe. É descritivo.

**11. O que é bootstrap por cluster?**
Reamostrar temporadas inteiras, não partidas soltas, para preservar a dependência dentro da temporada.

**12. Por que 2019 e não 2020?**
Porque 2019 minimiza o SSE. 2020 tem SSE maior. Mas o ano é impreciso e coincide com o VAR; não é causal.

**13. O que é Spearman?**
Correlação de ranks; mede associação monotônica. 0,08 é fraca; 0,41 é forte/moderada.

**14. Você derivou o IRLS?**
Não. Estimei por máxima verossimilhança via IRLS, que é o método implementado no script. A interpretação dos coeficientes não exige derivar o otimizador.

**15. Como você sabe que o modelo está bem ajustado?**
Dispersão de Pearson próxima de 1, erros cluster-robustos, e a comparação com o resultado descritivo. O modelo não é usado para prever placares.

---

## 9. O que cortar da apresentação

- A tabela completa de 12 temporadas no palco.
- Os 84 parâmetros.
- A derivação do IRLS.
- A fórmula da covariância cluster.
- A teoria do bootstrap.
- Os detalhes de cartões/pênaltis.
- A literatura além de uma lâmina.

**Mantenha no palco:** Pollard, mudança de nível, Poisson e ICC. **Backup:** DiD, bootstrap, Spearman, tabelas.

---

## 10. Treino de lousa (5 derivações)

1. Calcule o Pollard de 5 vitórias, 3 empates e 2 derrotas do mandante.
2. Explique por que `exp(0,448) − 1 = 56,5%`.
3. Explique por que `exp(−0,128) − 1 = −12,0%`.
4. Calcule o ICC com `σ²_u = 0,0039` e `σ²_e = 0,1702`.
5. Explique a diferença entre “queda de 4,0 p.p.” e “queda de 12,0%”.

Se você conseguir fazer essas cinco sem olhar, a parte matemática da defesa está coberta.

---

## 11. Checklist final

- [ ] Sei escrever a fórmula do Pollard e dar um exemplo.
- [ ] Sei explicar por que 50% é neutralidade.
- [ ] Sei explicar o modelo de mudança e por que 2019.
- [ ] Sei escrever as duas equações do Poisson.
- [ ] Sei explicar ataque, defesa e equipe de referência.
- [ ] Sei interpretar `exp(β)`.
- [ ] Sei diferenciar 4,0 p.p. de 12,0%.
- [ ] Sei explicar o ICC e o que ele não significa.
- [ ] Sei explicar o DiD em uma frase.
- [ ] Sei explicar bootstrap por cluster.
- [ ] Sei dizer “não derivei o IRLS” sem perder a defesa.
