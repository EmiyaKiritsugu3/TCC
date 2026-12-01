# Contas passo a passo — Poisson ataque–defesa

**Objetivo:** mostrar de onde vêm os números **1,611** (ataque do Palmeiras) e **0,692** (defesa do Corinthians) a partir dos gols brutos.

> **Versão detalhada e corrigida:** `ataque_defesa_passo_a_passo.pdf` refaz esta conta com a matriz completa, as equações de escore, o IRLS e um jogo real de 2024.

## 1. O dado bruto

A base tem **4.559 partidas** da Série A, de 2013 a 2024. Cada partida tem mandante, visitante e gols.

Exemplo real, Vasco 1 × 0 Portuguesa, em 2013:

| temporada | data | mandante | visitante | gols |
|---|---|---|---:|---:|
| 2013 | 25/05 | Vasco | Portuguesa | 1–0 |

O modelo não usa só o placar. Cada partida vira **duas linhas**:

```text
y = 1   ataque Vasco        defesa Portuguesa   casa = 1
y = 0   ataque Portuguesa   defesa Vasco        casa = 0
```

## 2. A equação da partida

Para o mandante `i` contra o visitante `j` na temporada `t`:

```text
log λ_casa = μ + a_i − d_j + γ + δ·1(t ≥ 2019) + θ_t
log λ_fora = μ + a_j − d_i + θ_t
```

No modelo ajustado:

```text
μ = −0,1441
γ = +0,4482
δ = −0,1282
a_Vasco = +0,0967
d_Portuguesa = +0,1207
a_Portuguesa = +0,2773
d_Vasco = +0,0212
θ_2013 = 0   (temporada de referência)
```

### 2.1 De onde saíram esses números

O CSV não tem `μ`, `γ`, `a_Vasco`... Esses valores são o `beta` final do IRLS. O modelo começa com todos os coeficientes iguais a zero, exceto o intercepto, que começa em `log(média de gols) = 0,1687`.

A cada iteração, ele calcula `λ = exp(Xβ)`, mede `y − λ` e resolve um sistema ponderado que atualiza os 84 coeficientes. Para os seis coeficientes da partida, o caminho é:

```text
iter      μ        γ        a_Vasco   d_Port    a_Port    d_Vasco
0      0,1687    0         0         0         0         0
1     -0,0725    0,4375    0,0755    0,1334    0,2525    0,0222
2     -0,1418    0,4477    0,0957    0,1213    0,2762    0,0212
3     -0,1441    0,4482    0,0967    0,1208    0,2773    0,0212
4     -0,1441    0,4482    0,0967    0,1207    0,2773    0,0212
5     convergiu
```

O critério de parada é `max|β_novo − β_antigo| < 1e-9`. O IRLS converge em 5 iterações.

No ótimo, os totais de Vasco e Portuguesa fecham:

| Equipe | Marcados obs. | Marcados esp. | Sofridos obs. | Sofridos esp. |
|---|---:|---:|---:|---:|
| Vasco | 319 | 319,000 | 418 | 418,000 |
| Portuguesa | 50 | 50,000 | 46 | 46,000 |

Esses totais são o que define os coeficientes: não são um número escolhido, são o valor que zera a soma dos resíduos de cada equipe.

Como 2013 é a temporada de referência e o jogo é antes de 2019:

```text
λ_casa = exp(−0,1441 + 0,0967 − 0,1207 + 0,4482)
       = exp(0,2800)
       = 1,323

λ_fora = exp(−0,1441 + 0,2773 − 0,0212)
       = exp(0,1120)
       = 1,119
```

O modelo esperava **1,323 gol** do Vasco e **1,119 gol** da Portuguesa. O observado foi **1** e **0**. Resíduos: `−0,323` e `−1,119`.

Uma partida isolada tem muito ruído. O coeficiente não vem de um jogo: vem de **todas as partidas** da equipe.

## 3. O ataque do Palmeiras

O Palmeiras atacou em **418 partidas** (2014–2024; em 2013 estava na Série B) e marcou **641 gols**.

No modelo ajustado, o coeficiente é `a_Palmeiras = 0,4770`. Mas de onde vem esse número?

Para cada uma das 209 partidas, o modelo calcula o `λ` esperado. Se **congelarmos** todos os outros coeficientes e forçarmos `a_Palmeiras = 0`, a soma dos gols esperados fica:

```text
base sem a = 397,812 gols
```

A condição de máxima verossimilhança para o ataque é:

```text
soma dos gols observados = soma dos gols esperados
641 = exp(a_Palmeiras) × 397,812
```

Logo:

```text
exp(a_Palmeiras) = 641 / 397,812 = 1,6113
a_Palmeiras = ln(1,6113) = 0,4770
```

É exatamente o **1,611** da tabela. O ataque do Palmeiras vale **61,1% acima da referência** (América-MG), controlando adversário, mando e temporada.

## 4. A defesa do Corinthians

O Corinthians defendeu em **228 partidas** e sofreu **435 gols**.

Com `d_Corinthians = 0` e todos os outros coeficientes fixos, a soma dos gols esperados sofridos é:

```text
base sem d = 628,872 gols
```

A condição para a defesa é:

```text
soma dos gols sofridos = soma dos gols esperados sofridos
435 = exp(−d_Corinthians) × 628,872
```

Logo:

```text
exp(−d_Corinthians) = 435 / 628,872 = 0,6917
−d_Corinthians = ln(0,6917) = −0,3686
d_Corinthians = +0,3686
```

É o **0,692** da tabela: o adversário marca cerca de **30,8% menos** que contra a defesa de referência.

### 4.1 O que é `ln`

`ln` é o logaritmo natural, na base `e ≈ 2,71828`. Ele é o inverso do `exp`:

```text
ln(x) = y   ⇔   e^y = x
exp(ln(x)) = x
```

Aqui:

```text
46 / 51,904 = 0,8863
ln(0,8863) = −0,1207
exp(−0,1207) = 0,8863
```

O modelo tem `−d` no expoente. Por isso:

```text
−d_Portuguesa = −0,1207
d_Portuguesa = +0,1207
```

O sinal positivo indica boa defesa: ela reduz o `λ` do adversário. O `ln` é usado porque o modelo é multiplicativo nos gols e aditivo no log; ele converte o multiplicador de volta no coeficiente.

## 5. Mais equipes, mesma conta

| Equipe | Fator | Gols observados | Base sem o fator | Razão | Coeficiente | Multiplicador |
|---|---|---:|---:|---:|---:|---:|
| Palmeiras | ataque | 641 | 397,812 | 1,6113 | 0,4770 | 1,611 |
| Flamengo | ataque | 694 | 434,494 | 1,5973 | 0,4683 | 1,597 |
| Vasco | ataque | 319 | 289,608 | 1,1015 | 0,0967 | 1,101 |
| Portuguesa | ataque | 50 | 37,891 | 1,3196 | 0,2773 | 1,320 |
| Corinthians | defesa | 435 | 628,872 | 0,6917 | 0,3686 | 0,692 |

As contas de Vasco e Portuguesa:

```text
a_Vasco      = ln(319 / 289,608)  = ln(1,1015) = 0,0967
a_Portuguesa = ln(50 / 37,891)    = ln(1,3196) = 0,2773
d_Portuguesa = −ln(46 / 51,904)   = −ln(0,8863) = 0,1207
d_Vasco      = −ln(418 / 426,957) = −ln(0,9790) = 0,0212
```

Para ataque: `a = ln(observado / base)`. Para defesa: `d = −ln(sofridos / base)`.

## 6. Por que o modelo “itera”

O `a_Palmeiras` não é calculado sozinho. A base de 397,812 depende das defesas dos adversários, do mando, da temporada e do nível geral. Quando o `a_Palmeiras` muda, os outros coeficientes também se ajustam. A tabela da seção 2.1 mostra esse caminho para os coeficientes da partida Vasco × Portuguesa.

O modelo resolve **84 equações ao mesmo tempo**:

- 35 de ataque;
- 35 de defesa;
- intercepto, casa e interação casa × pós-2019;
- 11 efeitos de temporada.

O IRLS é o algoritmo que atualiza os 84 coeficientes até que, para cada equipe, a soma dos gols observados bata com a soma dos esperados. No fim, a conta do Palmeiras fecha:

```text
641 = exp(0,4770) × 397,812
```

## 7. O que isso não é

- **Não é a média de gols.** A média bruta do Palmeiras é `641/418 = 1,533`; o coeficiente é o multiplicador **ajustado** pelo adversário, mando e temporada.
- **Não é um ranking absoluto.** Os valores são relativos à equipe de referência América-MG (`a = d = 0`). Outra referência mudaria a escala, não as diferenças.
- **Não é causal.** O modelo descreve associações condicionais; não identifica a causa da vantagem.
- **Não prevê o placar.** Estima a taxa esperada de gols.

## 8. Resumo em cinco linhas

1. Cada partida vira duas linhas de gols.
2. Cada linha entra na equação com ataque, defesa, casa, pós-2019 e temporada.
3. O modelo estima 84 coeficientes por máxima verossimilhança.
4. Para o ataque, `exp(a_i) = gols observados / gols esperados com a_i = 0`.
5. Para o Palmeiras: `641 / 397,812 = 1,6113`; `ln(1,6113) = 0,4770`.
