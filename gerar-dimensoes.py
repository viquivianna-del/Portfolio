#!/usr/bin/env python3
"""Gera fotos/dims.js com a largura e altura de cada foto dos álbuns.
O site usa isso para reservar o espaço de cada foto antes de ela carregar
(sem 'pulos' na galeria). Rode de novo sempre que adicionar um álbum:
    python3 gerar-dimensoes.py
"""
import glob, json, os
from PIL import Image, ImageOps

out = {}
for pasta in sorted(glob.glob("fotos/*/")):
    nome = pasta.rstrip("/")
    if os.path.basename(nome) in ("videos", "destaque"):
        continue
    dims = []
    for f in sorted(glob.glob(nome + "/[0-9][0-9].jpg")):
        im = ImageOps.exif_transpose(Image.open(f))  # igual ao que o navegador mostra
        dims.append([im.width, im.height])
    if dims:
        out[nome] = dims
open("fotos/dims.js", "w").write("window.AR=" + json.dumps(out, separators=(",", ":")) + ";\n")
print(len(out), "álbuns,", sum(len(v) for v in out.values()), "fotos")
