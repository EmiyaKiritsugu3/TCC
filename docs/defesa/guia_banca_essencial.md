# Guia essencial da banca — Artigo 2013–2024

**A tese em três frases.**

1. O mandante conquistou **63,0%** dos pontos (IC 95% 61,7–64,3).
2. A vantagem caiu de **65,0%** para **61,0%** (4,0 p.p.; IC 0,9–6,6), com quebra estimada em **2019**.
3. Em espaço de gols, o multiplicador do mandante caiu **12,0%** (1,565 → 1,377); o **ICC de 2,2%** indica fenômeno da liga, não traço permanente de clube.

## 1. Pollard

**Fórmula**

```text
Pollard = 100 × P_H / (P_H + P_A)
```

`P_H` são os pontos do mandante; `P_A`, os do visitante. **50% é neutralidade**; 63,0% significa 63% dos pontos, não 63% de vitórias.

**Exemplo de lousa:** 5 vitórias, 3 empates e 2 derrotas do mandante → `P_H = 18`, `P_A = 9`, Pollard = `100 × 18/27 = 66,7%`.

**Resultado:** 63,0% (61,7–64,3). É descritivo: não controla qualidade, não é probabilidade de vitória e não é causal.

## 2. Mudança de nível

**Fórmula**

```text
y_t = α + β · 1(t ≥ τ) + ε_t
```

`y_t` é o Pollard da temporada; `α` é a média antes; `β`, a mudança depois; `τ`, o ano de quebra. O corte escolhido minimiza a soma dos quadrados dos resíduos (SSE), com pelo menos três temporadas de cada lado. O mínimo é **2019**.

| Período | Pollard |
|---|---:|
| 2013–2018 | 65,0% |
| 2019–2024 | 61,0% |
| Diferença | 4,0 p.p. (0,9–6,6) |

**Cuidado:** a data é imprecisa. O objeto robusto é a **diferença pré/pós**, não o ano exato. 2019 coincide com o VAR, mas o modelo não identifica a causa.

## 3. Poisson ataque–defesa

**Equações**

```text
log λ_casa = μ + a_i − d_j + γ + δ·1(t ≥ 2019) + θ_t
log λ_fora = μ + a_j − d_i + θ_t
```

`λ` é o número esperado de gols; `a_i` é o ataque da equipe; `d_j`, a defesa do adversário; `γ`, a vantagem de casa antes de 2019; `δ`, a mudança depois; `θ_t`, a temporada. A equipe de referência fixa a escala: ataque e defesa são relativos.

| Coeficiente | Leitura |
|---|---:|
| `exp(γ) − 1` | +56,5% |
| `exp(γ + δ) − 1` | +37,7% |
| `exp(δ) − 1` | −12,0% |

**Cuidado:** 12,0% é a queda do **multiplicador**, não da diferença absoluta de gols. O total de gols pode até subir; a diferença absoluta depende do nível das taxas esperadas. O modelo estima taxa, não placar.

**Estimação:** máxima verossimilhança (IRLS); 4.559 partidas e 9.118 observações de gols; erros cluster-robustos por partida; dispersão de Pearson 0,925.

## 4. ICC

**Fórmula**

```text
HA_it = μ + u_i + e_it
ICC = σ²_u / (σ²_u + σ²_e)
```

**Resultado:** ICC = **2,2%**; variância entre equipes 0,0039; dentro 0,1702; 240 equipe-temporadas e 36 clubes. Cerca de **97,8%** da variação é dentro de equipes/temporadas. A vantagem é predominantemente da liga, não um traço permanente de clube.

**Cuidado:** o ICC não rankeia clubes e não estima um efeito por clube. Para isso seria preciso um modelo hierárquico.

## 5. Incerteza

- **Bootstrap por cluster:** reamostra temporadas inteiras para a diferença pré/pós; 5.000 reamostragens.
- **Poisson:** erros cluster-robustos por partida, porque os dois placares do mesmo jogo são correlacionados.
- **ICs principais:** 0,9–6,6 p.p. para a diferença; −18,1% a −5,5% para o multiplicador.

## 6. O que ficou de fora

- **DiD de cartões/pênaltis:** +0,35 (IC −0,03 a +0,72) e +0,05 (−0,06 a +0,15); o IC inclui zero e 2020 mistura pandemia, calendário e protocolos.
- **Público:** ρ = 0,08 com a vantagem e 0,41 com os pontos; separa força de clube, não explica a vantagem.
- **2006–2012:** fora do recorte; a base não tem cartões nesse período.
- **Modelo hierárquico, Dixon–Coles e binomial negativa:** não são necessários para a pergunta.

## 7. Dez perguntas de banca

1. **O que é Pollard?** A fração dos pontos que ficou com o mandante; 50% é neutralidade.
2. **Por que 2019?** É o corte que minimiza o SSE; a data é imprecisa.
3. **O que é o Poisson?** Um modelo para contagens de gols; o log da média depende de ataque, defesa, temporada e casa.
4. **O que é `exp(β)`?** O efeito multiplicativo; `exp(0,448) = 1,565` = +56,5%.
5. **Por que a equipe de referência?** Porque ataque e defesa só são identificados relativos.
6. **Por que erros cluster?** Porque os dois placares do mesmo jogo são correlacionados.
7. **O que é o ICC?** A razão entre a variância entre equipes e a variância total; 2,2% é pequeno.
8. **12,0% é queda de gols?** Não: é a queda do multiplicador; a diferença absoluta depende dos níveis.
9. **O estudo prova causalidade?** Não. É descritivo e observacional; 2019 coincide com o VAR, mas não isola a causa.
10. **O que ficou de fora?** DiD, cartões, pênaltis, público e 2006–2012; são extensões exploratórias.
