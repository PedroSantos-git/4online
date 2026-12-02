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
    "PokCards": ("tcg", ["brand/icon*.png", "public/brand/icon*.png", "src/app/icon.png",
                  "apps/apple/TCGApp/Assets.xcassets/AppIcon.appiconset/*.png",
                  "apps/apple/TCGApp/Assets.xcassets/Logo.imageset/*.png"]),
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
TVOS = {"Songs": "apps/apple/SonyxApp/Assets-tvOS.xcassets", "Alto Mar": "apps/apple/Assets-tvOS.xcassets",
        "PokCards": "apps/apple/Assets-tvOS.xcassets"}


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


if __name__ == "__main__" and sys.argv[1:2] != ["kit"]:
    alvo = list(PROJETOS) if sys.argv[1:] == ["todos"] else sys.argv[1:]
    for p in alvo:
        r = aplicar(p)
        print(f"== {p}: {len(r)} ficheiros")
        for rel, info in r:
            print(f"   {info:>10}  {rel}")


# ---------------- Kit completo por projeto (pedido do Pedro, 01/12/2026) ----------------
# Em cada projeto, <repo>/brand/icones/ guarda TODOS os tipos de ícone, mesmo os que esse projeto ainda não usa.
KIT_WEB = {"favicon-16.png": 16, "favicon-32.png": 32, "favicon-48.png": 48, "apple-touch-icon.png": 180,
           "icon-192.png": 192, "icon-512.png": 512, "icon-maskable-512.png": 512, "icon-1024.png": 1024}
KIT_MAC = [16, 32, 64, 128, 256, 512, 1024]
KIT_ANDROID = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
KIT_TV = {"tvos/app-icon-back-400x240.png": (400, 240, "fundo"), "tvos/app-icon-front-400x240.png": (400, 240, "frente"),
          "tvos/app-icon-back-800x480.png": (800, 480, "fundo"), "tvos/app-icon-front-800x480.png": (800, 480, "frente"),
          "tvos/app-store-back-1280x768.png": (1280, 768, "fundo"), "tvos/app-store-front-1280x768.png": (1280, 768, "frente"),
          "tvos/top-shelf-1920x720.png": (1920, 720, "tudo"), "tvos/top-shelf-3840x1440.png": (3840, 1440, "tudo"),
          "tvos/top-shelf-wide-2320x720.png": (2320, 720, "tudo"), "tvos/top-shelf-wide-4640x1440.png": (4640, 1440, "tudo")}

README_KIT = """# Ícones de {app}

Gerados de `~/Code/4online/brand/icones-apps` (`aplicar.py kit`), ícone «{nome}» aprovado pelo Pedro a 01/12/2026.
Todos os tipos ficam aqui, mesmo os que este projeto ainda não usa. Para refazer: `python3 aplicar.py kit {proj}`.

- `web/` — favicon.ico (16+32+48), favicon-16/32/48.png, favicon.svg, apple-touch-icon.png (180), icon-192/512.png,
  icon-maskable-512.png (PWA), icon-1024.png
- `apple/` — ios-1024.png (iPhone/iPad, sem transparência), macos-<16…1024>.png, `tvos/` (camadas back/front do ícone
  da Apple TV 400x240, 800x480, 1280x768 + Top Shelf 1920x720/3840x1440 e Wide 2320x720/4640x1440)
- `android/` — mipmap-<densidade>/ic_launcher.png e ic_launcher_round.png, adaptive/ic_launcher_foreground.png e
  ic_launcher_background.png (432 px), play-store-512.png, tv-banner-320x180.png e tv-banner-640x360.png
"""


def kit(proj):
    nome = PROJETOS[proj][0]
    base = f"{CODE}/{proj}/brand/icones"
    n = 0

    def gravar(rel, img):
        nonlocal n
        c = f"{base}/{rel}"
        os.makedirs(os.path.dirname(c), exist_ok=True)
        img.save(c, optimize=True)
        n += 1
    for f, l in KIT_WEB.items():
        gravar(f"web/{f}", quadrado(nome, l))
    os.makedirs(f"{base}/web", exist_ok=True)
    quadrado(nome, 256).convert("RGBA").save(f"{base}/web/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    open(f"{base}/web/favicon.svg", "w").write(svg_com_png(nome))
    gravar("apple/ios-1024.png", quadrado(nome, 1024))
    for l in KIT_MAC:
        gravar(f"apple/macos-{l}.png", quadrado(nome, l))
    for rel, (w, h, so) in KIT_TV.items():
        gravar(f"apple/{rel}", paisagem(nome, w, h, so=so, escala=1.0 if so != "tudo" else 1.15))
    for dens, l in KIT_ANDROID.items():
        gravar(f"android/mipmap-{dens}/ic_launcher.png", quadrado(nome, l))
        gravar(f"android/mipmap-{dens}/ic_launcher_round.png", quadrado(nome, l, redondo=True))
    fundo, frente = camadas(nome)
    gravar("android/adaptive/ic_launcher_background.png", fundo.resize((432, 432), Image.LANCZOS))
    gravar("android/adaptive/ic_launcher_foreground.png", frente.resize((432, 432), Image.LANCZOS))
    gravar("android/play-store-512.png", quadrado(nome, 512))
    gravar("android/tv-banner-320x180.png", paisagem(nome, 320, 180))
    gravar("android/tv-banner-640x360.png", paisagem(nome, 640, 360))
    app = {"Songs": "Sonyx", "PokCards": "4online TCG", "EduAIX-Horarios": "Horários", "Proxy": "SantosProxy",
           "PT-PT": "Santos Subtitles", "OneNote": "OneNote+", "SudoMurder": "Murdoku", "Explicações": "ContaExplica"}.get(proj, proj)
    open(f"{base}/README.md", "w").write(README_KIT.format(app=app, nome=nome, proj=proj))
    return n + 2


if __name__ == "__main__" and sys.argv[1:2] == ["kit"]:
    for p in (list(PROJETOS) if sys.argv[2:] in ([], ["todos"]) else sys.argv[2:]):
        print(p, kit(p), "ficheiros em brand/icones/")
