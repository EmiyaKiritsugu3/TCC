# Review — vídeo do Poisson

## Check

`npx hyperframes check` passou com **0 erros**.

- 10 avisos de lint: arquivo único de 604 linhas, 68 elementos cronometrados e
  estrutura aninhada. Aceitos porque o filme foi montado como uma composição
  única para manter a linha do tempo sincronizada com a narração.
- 1 aviso de craft: textos auxiliares abaixo de 28 px (tabelas, ICs, rótulos).
  Os títulos, números, fórmulas e frases de leitura estão acima do piso; o
  vídeo é para tela/projetor, não para celular.

## Render

- `renders/video_explicativo.mp4`
- 1920×1080, 30 fps, H.264/AAC, 216,6 s (3:36,6), 76.098.959 bytes.
- Áudio: voz pt-BR (Piper Faber), sem música; média −17,8 dB, pico −1,3 dB.
- Render: 45 s com captura `beginframe`, GPU de hardware, 6 workers.

## Frames conferidos

5 s, 35 s, 75 s, 115 s, 150 s e 210 s: ficha, base, equações, IRLS, ledger de
coeficientes, tabela top-5 e fechamento. As equações e os números principais
estão legíveis; o ledger foi ajustado para separar o valor do IC.

## Observações

- A narração é gerada localmente; não há dependência de serviço pago.
- O áudio e os renders são ignorados pelo git; o projeto é reproduzível com
  `build_audio.py` e `npx hyperframes render`.
