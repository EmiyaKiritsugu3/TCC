# Cartão de fórmulas — defesa 2013–2024

## Pollard

```text
Pollard = 100 × P_H / (P_H + P_A)
```

63,0% (IC 61,7–64,3). **50% é neutralidade.** Não é taxa de vitória; é a fração dos pontos.

## Mudança de nível

```text
y_t = α + β · 1(t ≥ τ) + ε_t
```

65,0% → 61,0%; **4,0 p.p.** (IC 0,9–6,6). `τ = 2019` por menor SSE. A data é imprecisa; o objeto é a diferença pré/pós.

## Poisson ataque–defesa

```text
log λ_casa = μ + a_i − d_j + γ + δ·1(t ≥ 2019) + θ_t
log λ_fora = μ + a_j − d_i + θ_t
```

`exp(γ) − 1 = +56,5%`; `exp(γ + δ) − 1 = +37,7%`; `exp(δ) − 1 = −12,0%` (1,565 → 1,377).

**12,0% é o multiplicador, não a diferença absoluta de gols.** O modelo estima taxa, não placar.

## ICC

```text
ICC = σ²_u / (σ²_u + σ²_e)
```

**2,2%**; 97,8% da variação é dentro de equipes/temporadas. Não rankeia clubes.

## Três frases para decorar

1. Pollard é a fração dos pontos, não a taxa de vitória.
2. O corte é estimado; o objeto é a diferença pré/pós.
3. 12% é o multiplicador; o ICC não é ranking.

## Se perguntarem

- **Bootstrap:** reamostra temporadas inteiras, não partidas soltas.
- **Erros cluster:** os dois placares do mesmo jogo são correlacionados.
- **IRLS:** máxima verossimilhança; não é preciso derivar o otimizador.
- **Causalidade:** não; o desenho é descritivo e observacional.
