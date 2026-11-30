# Vídeo — Como o Poisson calcula ataque e defesa

Explicador de 3:37 sobre como o modelo de Poisson ataque–defesa do artigo
estima `a_i` e `d_i` a partir dos gols brutos.

## Arquivos

- `index.html` — composição HyperFrames (8 cenas, 1920×1080, 30 fps).
- `narracao.json` — roteiro em 8 cenas e 33 beats.
- `build_audio.py` — gera a narração local com Piper (`pt_BR-faber-medium`) e
  escreve `timings.json`.
- `STORYLINES.md` — as três abordagens consideradas; a escolhida é “A ficha do jogo”.
- `SPEC.md` — brief visual e numérico do filme.
- `REVIEW.md` — registro de QA e frames conferidos.
- `renders/` — MP4 renderizado (não versionado).

## Rebuild

```bash
cd apresentacao/video_explicativo
../../tools/viva_voz/.venv/bin/python build_audio.py
npx hyperframes check --json
npx hyperframes preview --background
npx hyperframes render -o renders/video_explicativo.mp4 --quality delivery
```

O áudio usa o modelo local em `tools/viva_voz/models/pt_BR-faber-medium.onnx`.
Nenhum serviço pago é usado.

## Saída

`renders/video_explicativo.mp4` — 1920×1080, 30 fps, H.264/AAC, 3:36,6,
76.098.959 bytes. Voz pt-BR (Piper Faber), sem música; pico de áudio −1,3 dB.
