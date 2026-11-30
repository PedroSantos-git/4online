#!/usr/bin/env python3
"""Gera os ícones 4online a partir de original-icon.jpg, com o «4» centrado no quadrado.

No original o «4» está ~138 px (em 2048) acima do centro do quadrado arredondado. Para o centrar sem recortar o vidro:
- deformação só vertical do quadrado: a zona acima do «4» estica, a zona abaixo encolhe, ambas com rampas suaves
  (cosseno), e o «4» em si só é transladado (sem deformação);
- os bordos de cima e de baixo do quadrado ficam no mesmo sítio; o cinzento fora dos cantos é substituído pela cor do
  bordo mais próximo antes de deformar, e no fim aplicam-se de novo os cantos arredondados (raio 365).

Uso: python3 gerar-icone.py   (só precisa de Pillow)
"""
import math
from PIL import Image, ImageDraw

ORIG = "original-icon.jpg"
CROP = (292, 290, 1758, 1757)  # quadrado no original (1466 x 1466)
RAIO = 365
FUNDO = (5, 8, 22)  # #050816


def caixa_glifo(img):
    """Caixa dos pixels claros do «4» (longe dos bordos)."""
    w, h = img.size
    px = img.load()
    xs, ys = [], []
    for y in range(150, h - 150, 2):
        for x in range(150, w - 150, 2):
            r, g, b = px[x, y]
            if max(r, g, b) > 215 and min(r, g, b) > 155:
                xs.append(x)
                ys.append(y)
    xs.sort()
    ys.sort()
    q = lambda a, p: a[int(p * (len(a) - 1))]
    return q(xs, 0.003), q(ys, 0.003), q(xs, 0.997), q(ys, 0.997)


def preencher_cantos(img):
    """Substitui o que está fora do quadrado arredondado pela cor do bordo mais próximo, na mesma linha."""
    w, h = img.size
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=RAIO, fill=255)
    out = img.copy()
    o, mk = out.load(), m.load()
    for y in range(h):
        if mk[0, y] == 255 and mk[w - 1, y] == 255:
            continue
        xs = [x for x in range(w) if mk[x, y] == 255]
        if not xs:
            continue
        a, b = min(xs[0] + 40, w - 1), max(xs[-1] - 40, 0)
        ca, cb = o[a, y], o[b, y]
        for x in range(0, a):
            o[x, y] = ca
        for x in range(b + 1, w):
            o[x, y] = cb
    return out


def main():
    src = Image.open(ORIG).convert("RGB").crop(CROP)
    W, H = src.size
    x0, y0, x1, y1 = caixa_glifo(src)
    d = round(H / 2 - (y0 + y1) / 2)
    print(f"«4» em {(x0, y0, x1, y1)}; centro x {((x0 + x1) / 2 - W / 2):+.0f} px; descer {d} px")

    src = preencher_cantos(src)

    # deslocamento s(y): 0 no topo -> d em y0 (rampa cosseno), d constante sobre o «4», d -> 0 de y1 até ao fundo.
    def s(y):
        if y <= 0:
            return 0.0
        if y < y0:
            return d * (1 - math.cos(math.pi * y / y0)) / 2
        if y <= y1:
            return float(d)
        if y < H - 1:
            return d * (1 + math.cos(math.pi * (y - y1) / (H - 1 - y1))) / 2
        return 0.0

    # tabela inversa: para cada linha de destino, a linha de origem (fracionária)
    ida = []
    y = 0.0
    while y <= H - 1:
        ida.append((y + s(y), y))
        y += 0.05
    inv = [0.0] * H
    j = 0
    for yd in range(H):
        while j < len(ida) - 2 and ida[j + 1][0] < yd:
            j += 1
        (a0, b0), (a1, b1) = ida[j], ida[j + 1]
        inv[yd] = b0 if a1 == a0 else b0 + (b1 - b0) * (yd - a0) / (a1 - a0)

    final = Image.new("RGB", (W, H))
    for yd in range(H):
        ys = min(max(inv[yd], 0), H - 1)
        ya = int(ys)
        yb = min(ya + 1, H - 1)
        f = ys - ya
        la = src.crop((0, ya, W, ya + 1))
        lb = src.crop((0, yb, W, yb + 1))
        final.paste(Image.blend(la, lb, f) if f > 1e-6 else la, (0, yd))

    alfa = Image.new("L", (W * 4, H * 4), 0)
    ImageDraw.Draw(alfa).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), radius=RAIO * 4, fill=255)
    alfa = alfa.resize((W, H), Image.LANCZOS)
    icone = final.convert("RGBA")
    icone.putalpha(alfa)

    mestre = icone.resize((1024, 1024), Image.LANCZOS)
    mestre.save("4online-icon-1024.png", optimize=True)
    for t in (512, 192, 120, 64, 32):
        mestre.resize((t, t), Image.LANCZOS).save(f"4online-icon-{t}.png", optimize=True)
    at = Image.new("RGB", (W, H), FUNDO)
    at.paste(icone, (0, 0), icone)
    at.resize((180, 180), Image.LANCZOS).save("apple-touch-icon.png", optimize=True)
    mestre.save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print("feito")


if __name__ == "__main__":
    main()
