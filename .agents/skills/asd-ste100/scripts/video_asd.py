#!/usr/bin/env python3
# /// script
# requires-python = "==3.12.*"
# dependencies = ["manim>=0.19,<1", "piper-tts>=1.5,<2"]
# ///
"""Gera um vídeo explicativo curto, narrado, a partir de um roteiro em frases curtas.

    uv run video_asd.py roteiro.toml [video.mp4] [--conferir] [--limite 25] [--voz NOME]
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import tomllib
import wave
from pathlib import Path

LIMITE = 20  # palavras por frase; o ASD-STE100 permite 25 em texto descritivo
VOZ = "pt_BR-faber-medium"
PASTA_VOZES = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "piper-voices"


def frases(texto):
    return [f for f in re.split(r"(?<=[.!?])\s+", texto.strip()) if f]


def frases_longas(texto, limite=LIMITE):
    contadas = ((len(f.split()), f) for f in frases(texto))
    return [(n, f) for n, f in contadas if n > limite]


def carregar_roteiro(caminho):
    roteiro = tomllib.loads(Path(caminho).read_text(encoding="utf-8"))
    cenas = roteiro.get("cenas")
    if not roteiro.get("titulo") or not cenas:
        raise ValueError("o roteiro precisa de `titulo` e de ao menos uma [[cenas]]")
    for numero, cena in enumerate(cenas, 1):
        if not cena.get("titulo") or not str(cena.get("texto", "")).strip():
            raise ValueError(f"a cena {numero} precisa de `titulo` e `texto`")
    return roteiro


def conferir(roteiro, limite=LIMITE):
    return [
        f"cena {numero}: {palavras} palavras (limite {limite}): {frase}"
        for numero, cena in enumerate(roteiro["cenas"], 1)
        for palavras, frase in frases_longas(cena["texto"], limite)
    ]


def narrar(texto, arquivo, voz):
    modelo = PASTA_VOZES / f"{voz}.onnx"
    if not modelo.is_file():
        PASTA_VOZES.mkdir(parents=True, exist_ok=True)
        subprocess.run([sys.executable, "-m", "piper.download_voices", voz,
                        "--data-dir", str(PASTA_VOZES)], check=True)
    # o Piper é chamado como programa separado (GPL-3.0)
    subprocess.run([sys.executable, "-m", "piper", "-m", str(modelo), "-f", str(arquivo),
                    "--", texto], check=True)
    with wave.open(str(arquivo)) as audio:
        return audio.getnframes() / audio.getframerate()


def animar(roteiro, audios, saida, pasta):
    from manim import UP, Scene, Text, tempconfig

    class Explicacao(Scene):
        def construct(self):
            capa = Text("\n".join(textwrap.wrap(roteiro["titulo"], 30)), font_size=48)
            self.add(capa)
            self.wait(1.5)
            self.remove(capa)
            for cena, (arquivo, segundos) in zip(roteiro["cenas"], audios):
                titulo = Text(cena["titulo"], font_size=40).to_edge(UP)
                linhas = [l for f in frases(cena["texto"]) for l in textwrap.wrap(f, 46)]
                corpo = Text("\n".join(linhas), font_size=28, line_spacing=1.0)
                self.add(titulo, corpo)
                self.add_sound(str(arquivo))
                self.wait(segundos + 0.6)
                self.remove(titulo, corpo)

    with tempconfig({"media_dir": str(pasta), "output_file": "explicacao",
                     "quality": "medium_quality", "disable_caching": True,
                     "verbosity": "WARNING"}):
        cena = Explicacao()
        cena.render()
        shutil.copyfile(cena.renderer.file_writer.movie_file_path, saida)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("roteiro", type=Path)
    parser.add_argument("saida", type=Path, nargs="?", default=Path("explicacao.mp4"))
    parser.add_argument("--conferir", action="store_true", help="só confere o tamanho das frases")
    parser.add_argument("--limite", type=int, default=LIMITE)
    parser.add_argument("--voz", default=VOZ, help="voz do Piper")
    args = parser.parse_args()
    try:
        roteiro = carregar_roteiro(args.roteiro)
    except (OSError, ValueError) as erro:
        parser.error(str(erro))
    problemas = conferir(roteiro, args.limite)
    if problemas:
        print("Frases longas demais:\n  " + "\n  ".join(problemas))
        return 1
    if args.conferir:
        print("Roteiro dentro do limite.")
        return 0
    with tempfile.TemporaryDirectory() as pasta:
        audios = []
        for numero, cena in enumerate(roteiro["cenas"], 1):
            arquivo = Path(pasta) / f"cena{numero}.wav"
            audios.append((arquivo, narrar(cena["texto"], arquivo, args.voz)))
        animar(roteiro, audios, args.saida, pasta)
    print(f"Vídeo gravado em {args.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
