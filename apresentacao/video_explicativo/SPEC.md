# SPEC — Como o Poisson calcula ataque e defesa

**GOAL:** ao final, o espectador entende que `a_i` e `d_i` não são médias brutas: são coeficientes estimados que fazem os gols observados baterem com os esperados, descontando adversário, mando e temporada.

**OUTPUT:** HyperFrames, 1920×1080, 30 fps, 216,593 s (3:37), MP4 H.264/AAC, narração pt-BR.

**TIME:** 216,593 s × 30 fps = 6.498 frames. Sem música; a voz é o relógio.

**LOOK:**
- Papel `#F3EFE4`, tinta `#14231B`, verde `#0B6B4F`, quadro `#0E3B2E`, vermelho `#B5452F`, linha `#CFC8B8`.
- Display `Archivo Black`; corpo `Inter` 400/700; código `JetBrains Mono` 500.
- Margem de 96 px; grade de 1 px a ~2,7%; sombra dura de 10 px; sem gradientes/glow.
- Números grandes em verde; defesa negativa/atenção em vermelho; sem cards arredondados.

**OBJECTS:** ficha de partida, duas linhas de gols, matriz 9.118×84, duas equações, ciclo IRLS, ledger de coeficientes, tabelas top-5, cartão final.

**MOTION:** entradas `power4.out` de 0,35–0,55 s; wipes de `clipPath`; barras com `scaleX`/`scaleY`; cortes duros nos limites das cenas; sem loops de respiração/flutuação.

**SHOTS:**
1. `00:00–00:12` — o número 1,611 e a pergunta.
2. `00:12–00:40` — a partida vira duas linhas.
3. `00:40–01:08` — a matriz e os 84 coeficientes.
4. `01:08–01:36` — as duas equações, termo a termo.
5. `01:36–02:19` — verossimilhança, IRLS, exemplo 60/55 e 60/62, dispersão e cluster.
6. `02:19–02:48` — ataque do Palmeiras, defesa do Corinthians e referência América-MG.
7. `02:48–03:14` — top-5 ataques e defesas.
8. `03:14–03:37` — “não é média de gols; é o desvio esperado”.

**BANNED:** fundo preto/void, glow, partículas, gradientes roxo/azul, cards de vidro, três cards em linha, slides de bullets, tudo entrando com fade+slide, logo dockado.

**QA:** conferir frames em 12, 40, 68, 96, 139, 168, 194 e 216 s; verificar as equações, os números 1,611 / 0,692 / 1,000, os ICs e a tabela. O check pode manter um aviso de texto auxiliar abaixo de 28 px; os títulos, números e fórmulas estão acima do piso.
