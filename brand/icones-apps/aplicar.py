#!/usr/bin/env python3
"""Aplica os ícones aprovados (Fase 4b, 01/12/2026) nos projetos de ~/Code.

Cada ficheiro de ícone que já existe é substituído pelo ícone novo, com o MESMO tamanho e formato:
- PNG quadrado → ícone completo (Apple: sem transparência); nomes com «round» → círculo com transparência;
- PNG não quadrado (banner Android, Top Shelf da Apple TV) → fundo + símbolo ao centro;
- camadas da Apple TV (Back/Front .imagestacklayer) → fundo / símbolo com transparência;
- .ico → 16+32+48 px;  .svg → SVG com o PNG embutido (favicons).
Também cria ficheiros novos onde o projeto não os tem (lista NOVOS) e o ícone em camadas da Apple TV (criar_tvos).

Uso: python3 aplicar.py <projeto> [...]      (nomes das chaves de PROJETOS)   |   python3 aplicar.py todos
"""
import base64, glob, io, json, os, sys
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.expanduser("~/Code")

PROJETOS = {
    "Songs": ("sonyx-nota", ["public/apple-touch-icon.png", "public/favicon-16.png", "public/favicon-32.png",
              "public/icon-192.png", "public/icon-512.png", "public/icon-maskable-512.png", "public/icon.svg",
              "apps/apple/SonyxApp/Assets.xcassets/AppIcon.appiconset/*.png",
              "apps/android/app/src/main/res/drawable/sonyx_icon.png"]),
    "PokCards": ("tcg", ["brand/icon*.png", "public/brand/icon*.png", "src/app/icon.png"]),
    "Alto Mar": ("altomar", ["public/favicon-16x16.png", "public/favicon-32x32.png", "public/apple-touch-icon.png",
                 "public/icon-192.png", "public/icon-512.png", "public/icon-1024.png", "public/favicon.svg",
                 "apps/apple/AltoMarApp/Assets.xcassets/AppIcon.appiconset/*.png",
                 "apps/android/app/src/main/res/mipmap-*/ic_launcher*.png",
                 "apps/android/app/src/main/res/drawable/banner.png"]),
    "EduAIX": ("eduaix", ["public/favicon.svg", "public/pwa/apple-touch-icon.png", "public/pwa/icon-192.png",
               "public/pwa/icon-512.png", "portal-aulas/src/assets/favicon.svg",
               "apps/apple/Assets.xcassets/AppIcon.appiconset/*.png", "apps/apple/Assets-tvOS.xcassets/**/*.png",
               "apps/android/app/src/main/res/mipmap-*/ic_launcher*.png",
               "apps/android/app/src/main/res/drawable/brand_icon.png"]),
    "EduAIX-Horarios": ("horarios", ["public/apple-touch-icon.png", "public/favicon-32.png", "public/icone-maskable-512.png",
                        "apps/apple/Assets.xcassets/AppIcon.appiconset/*.png",
                        "apps/android/app/src/main/res/mipmap-*/ic_launcher*.png"]),
    "Proxy": ("proxy", ["public/icons/*.png", "public/icons/*.svg"]),
    "PT-PT": ("subtitles", []),
    "OneNote": ("onenote", ["src/app/favicon.ico"]),
    "Porquinho": ("porquinho", []),
    "SudoMurder": ("murdoku", []),
    "Explicações": ("contaexplica", ["favicon.svg"]),
}
# Ficheiros novos (caminho → tamanho) para projetos sem conjunto de ícones completo
NOVOS = {
    "OneNote": {"src/app/icon.png": 512, "src/app/apple-icon.png": 180},
}
TVOS = {"Songs": "apps/apple/SonyxApp/Assets-tvOS.xcassets", "Alto Mar": "apps/apple/Assets-tvOS.xcassets"}


def mestre(nome):
    return Image.open(f"{AQUI}/png/{nome}-1024.png").convert("RGB")


def camadas(nome):
    fundo = Image.open(f"{AQUI}/.camadas/{nome}-fundo.png").convert("RGB")
    frente = Image.open(f"{AQUI}/.camadas/{nome}-frente.png").convert("RGBA")
    return fundo, frente


def cobrir(img, w, h):
    """Redimensiona e recorta ao centro para w×h (como CSS object-fit: cover)."""
    iw, ih = img.size
    k = max(w / iw, h / ih)
    img = img.resize((max(1, round(iw * k)), max(1, round(ih * k))), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def paisagem(nome, w, h, so="tudo", escala=1.15):
    """Imagem não quadrada: fundo a cobrir + símbolo ao centro (altura do quadrado = h*escala)."""
    fundo, frente = camadas(nome)
    lado = round(h * escala)
    f = frente.resize((lado, lado), Image.LANCZOS)
    if so == "fundo":
        return cobrir(fundo, w, h)
    tela = Image.new("RGBA", (w, h), (0, 0, 0, 0)) if so == "frente" else cobrir(fundo, w, h).convert("RGBA")
    tela.alpha_composite(f, ((w - lado) // 2, (h - lado) // 2))
    return tela if so == "frente" else tela.convert("RGB")


def quadrado(nome, lado, redondo=False):
    img = mestre(nome).resize((lado, lado), Image.LANCZOS)
    if not redondo:
        return img
    m = Image.new("L", (lado * 4, lado * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, lado * 4 - 1, lado * 4 - 1), fill=255)
    r = img.convert("RGBA")
    r.putalpha(m.resize((lado, lado), Image.LANCZOS))
    return r


def svg_com_png(nome, lado=256):
    b = io.BytesIO()
    quadrado(nome, lado).save(b, "PNG", optimize=True)
    d = base64.b64encode(b.getvalue()).decode()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {lado} {lado}">'
            f'<image width="{lado}" height="{lado}" href="data:image/png;base64,{d}"/></svg>\n')


def substituir(caminho, nome):
    ext = os.path.splitext(caminho)[1].lower()
    base = os.path.basename(caminho).lower()
    if ext == ".ico":
        quadrado(nome, 256).convert("RGBA").save(caminho, sizes=[(16, 16), (32, 32), (48, 48)])  # o Next.js exige RGBA
        return "ico"
    if ext == ".svg":
        open(caminho, "w").write(svg_com_png(nome))
        return "svg"
    w, h = Image.open(caminho).size
    if ".imagestacklayer" in caminho:
        so = "frente" if "/Front.imagestacklayer/" in caminho else "fundo"
        img = paisagem(nome, w, h, so=so, escala=1.0)
    elif w != h:
        img = paisagem(nome, w, h)
    else:
        img = quadrado(nome, w, redondo="round" in base)
    img.save(caminho, optimize=True)
    return f"{w}x{h}"


def criar_tvos(proj, pasta_rel):
    """Copia a estrutura do ícone em camadas da Apple TV da EduAIX (Contents.json) e gera as imagens."""
    import shutil
    src = f"{CODE}/EduAIX/apps/apple/Assets-tvOS.xcassets"
    dst = f"{CODE}/{proj}/{pasta_rel}"
    if not os.path.exists(dst):
        shutil.copytree(src, dst)
    return dst


def aplicar(proj):
    nome, padroes = PROJETOS[proj]
    raiz = f"{CODE}/{proj}"
    feitos = []
    if proj in TVOS:
        d = criar_tvos(proj, TVOS[proj])
        padroes = padroes + [os.path.relpath(d, raiz) + "/**/*.png"]
    for pad in padroes:
        for c in sorted(glob.glob(f"{raiz}/{pad}", recursive=True)):
            feitos.append((os.path.relpath(c, raiz), substituir(c, nome)))
    for rel, lado in NOVOS.get(proj, {}).items():
        c = f"{raiz}/{rel}"
        os.makedirs(os.path.dirname(c), exist_ok=True)
        quadrado(nome, lado).save(c, optimize=True)
        feitos.append((rel, f"novo {lado}"))
    return feitos


if __name__ == "__main__":
    alvo = list(PROJETOS) if sys.argv[1:] == ["todos"] else sys.argv[1:]
    for p in alvo:
        r = aplicar(p)
        print(f"== {p}: {len(r)} ficheiros")
        for rel, info in r:
            print(f"   {info:>10}  {rel}")
