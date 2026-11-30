#!/usr/bin/env python3
"""Gera a narração local (Piper) e o arquivo de tempos do vídeo.

Uso: .venv/bin/python apresentacao/video_explicativo/build_audio.py
"""
from __future__ import annotations

import json
import subprocess
import wave
from pathlib import Path

PROJETO = Path(__file__).resolve().parents[2]
AQUI = Path(__file__).resolve().parent
MODELO = PROJETO / "tools" / "viva_voz" / "models" / "pt_BR-faber-medium.onnx"
PIPER = PROJETO / "tools" / "viva_voz" / ".venv" / "bin" / "piper"
AUDIO = AQUI / "assets" / "audio"
BEATS = AUDIO / "beats"
PAUSA = 0.25
RABO = 0.55


def _ler_wav(caminho: Path) -> tuple[bytes, int, int, int]:
    with wave.open(str(caminho), "rb") as w:
        return w.readframes(w.getnframes()), w.getframerate(), w.getnchannels(), w.getsampwidth()


def _sintetizar(texto: str, saida: Path) -> None:
    subprocess.run(
        [str(PIPER), "-m", str(MODELO), "--length-scale", "1.08", "-f", str(saida)],
        input=texto.encode("utf-8"),
        check=True,
    )


def main() -> None:
    AUDIO.mkdir(parents=True, exist_ok=True)
    BEATS.mkdir(parents=True, exist_ok=True)
    dados = json.loads((AQUI / "narracao.json").read_text(encoding="utf-8"))
    cenas = []
    total = 0.0
    for cena in dados["scenes"]:
        cid = cena["id"]
        partes = []
        for i, texto in enumerate(cena["beats"], start=1):
            arq = BEATS / f"{cid}-{i:02d}.wav"
            _sintetizar(texto, arq)
            partes.append((arq, texto))
        frames, rate, canais, largura = _ler_wav(partes[0][0])
        if canais != 1 or largura != 2:
            raise SystemExit(f"formato inesperado em {partes[0][0]}: {canais} canais, {largura} bytes")
        pausa = b"\x00\x00" * int(rate * PAUSA)
        rabo = b"\x00\x00" * int(rate * RABO)
        saida = AUDIO / f"{cid}.wav"
        beats = []
        pos = 0
        with wave.open(str(saida), "wb") as out:
            out.setnchannels(1)
            out.setsampwidth(2)
            out.setframerate(rate)
            for idx, (arq, texto) in enumerate(partes):
                bframes, brate, bcanais, blargura = _ler_wav(arq)
                if (brate, bcanais, blargura) != (rate, 1, 2):
                    raise SystemExit(f"formato inconsistente em {arq}")
                dur = len(bframes) / 2 / rate
                beats.append({"indice": idx + 1, "texto": texto,
                              "inicio": round(pos, 3), "duracao": round(dur, 3)})
                out.writeframes(bframes)
                pos += dur
                if idx < len(partes) - 1:
                    out.writeframes(pausa)
                    pos += PAUSA
            out.writeframes(rabo)
            pos += RABO
        cenas.append({
            "id": cid,
            "titulo": cena["title"],
            "audio": f"assets/audio/{cid}.wav",
            "duracao": round(pos, 3),
            "beats": beats,
        })
        total += pos
    (AQUI / "timings.json").write_text(
        json.dumps({"total": round(total, 3), "cenas": cenas},
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"total: {total:.2f}s")
    for cena in cenas:
        print(f"{cena['id']}: {cena['duracao']:.2f}s -> {cena['audio']}")


if __name__ == "__main__":
    main()
