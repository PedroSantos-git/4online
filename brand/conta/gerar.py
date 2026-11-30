#!/usr/bin/env python3
"""Gera conta-4online.js a partir de conta-4online.src.js, com o ícone 4online (40 px) embutido. Uso: python3 gerar.py"""
import base64, io, os
from PIL import Image
aqui = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(aqui, "..", "4online-icon-64.png")).convert("RGBA").resize((40, 40), Image.LANCZOS)
b = io.BytesIO(); im.save(b, "PNG", optimize=True)
src = open(os.path.join(aqui, "conta-4online.src.js"), encoding="utf-8").read()
open(os.path.join(aqui, "conta-4online.js"), "w", encoding="utf-8").write(src.replace("__ICONE__", base64.b64encode(b.getvalue()).decode()))
print("conta-4online.js gerado")
