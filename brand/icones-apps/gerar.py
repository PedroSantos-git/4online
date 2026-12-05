#!/usr/bin/env python3
"""Ícones das apps 4online ao estilo do Sonyx (regra do Pedro, D12 do ~/Code/PLANO-GERAL.md).

Cada ícone: letra/símbolo grande em vidro líquido branco-lilás translúcido com relevo 3D (filtros de luz SVG), sobre
fundo escuro #050816 com manchas desfocadas violeta #7C3AED, magenta #EC4899 e ciano #22D3EE, e um pequeno detalhe a
brilhar que lembra a função da app. Desenho em SVG (svg/<app>.svg, 1024x1024, quadrado cheio: o iOS/Android recortam)
O Chrome headless desenha 3 camadas a 2048 px (fundo, máscara do glifo, detalhe); o vidro é calculado em vidro.py
(relevo em cúpula pela distância à borda, luz difusa, reflexo especular, borda de Fresnel e refração do fundo) e o
resultado reduzido para png/<app>-1024.png. Folha de aprovação: folha.png (com o Sonyx como referência).

Uso: python3 gerar.py            (todos)   |   python3 gerar.py eduaix horarios   (só alguns)
"""
import os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTE = "SFR,'SF Pro Display','Helvetica Neue',Arial,sans-serif"
ESTILO = ("<style>@font-face{font-family:SFR;src:url('file:///System/Library/Fonts/SFNSRounded.ttf');font-weight:100 1000}"
          "text{font-family:SFR}</style>")

# Fundo comum (manchas como no Sonyx: violeta em cima à direita, magenta em baixo à esquerda, ciano na direita)
FUNDO = """
  <rect width="1024" height="1024" fill="#050816"/>
  <rect width="1024" height="1024" fill="url(#fV)"/>
  <rect width="1024" height="1024" fill="url(#fM)"/>
  <rect width="1024" height="1024" fill="url(#fC)"/>"""

DEFS = """
 <defs>
  <radialGradient id="fV" cx="{vx}" cy="{vy}" r="620" gradientUnits="userSpaceOnUse">
    <stop offset="0%" stop-color="#8b5cf6"/><stop offset="35%" stop-color="#7C3AED" stop-opacity="0.85"/>
    <stop offset="70%" stop-color="#2a1259" stop-opacity="0.55"/><stop offset="100%" stop-color="#050816" stop-opacity="0"/></radialGradient>
  <radialGradient id="fM" cx="{mx}" cy="{my}" r="560" gradientUnits="userSpaceOnUse">
    <stop offset="0%" stop-color="#EC4899" stop-opacity="0.9"/><stop offset="45%" stop-color="#be2a7a" stop-opacity="0.5"/>
    <stop offset="100%" stop-color="#050816" stop-opacity="0"/></radialGradient>
  <radialGradient id="fC" cx="{cx}" cy="{cy}" r="330" gradientUnits="userSpaceOnUse">
    <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.8"/><stop offset="55%" stop-color="#1a8fb0" stop-opacity="0.3"/>
    <stop offset="100%" stop-color="#050816" stop-opacity="0"/></radialGradient>
  <filter id="desfoque" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="130"/></filter>
  <linearGradient id="vidroCor" x1="15%" y1="5%" x2="85%" y2="95%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.92"/>
    <stop offset="45%" stop-color="#e9e3ff" stop-opacity="0.72"/>
    <stop offset="100%" stop-color="#b9a6fb" stop-opacity="0.55"/>
  </linearGradient>
  <filter id="vidro" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
    <feGaussianBlur in="SourceAlpha" stdDeviation="30" result="b"/>
    <feDiffuseLighting in="b" surfaceScale="16" diffuseConstant="1.1" lighting-color="#ffffff" result="dif">
      <feDistantLight azimuth="225" elevation="52"/></feDiffuseLighting>
    <feComposite in="dif" in2="SourceAlpha" operator="in" result="difIn"/>
    <feBlend in="SourceGraphic" in2="difIn" mode="multiply" result="sombreado"/>
    <feSpecularLighting in="b" surfaceScale="16" specularConstant="1.5" specularExponent="18" lighting-color="#ffffff" result="esp">
      <feDistantLight azimuth="225" elevation="40"/></feSpecularLighting>
    <feComposite in="esp" in2="SourceAlpha" operator="in" result="espIn"/>
    <feComposite in="espIn" in2="sombreado" operator="arithmetic" k2="0.9" k3="1" result="luz"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="5" result="b2"/>
    <feComposite in="SourceAlpha" in2="b2" operator="arithmetic" k2="1" k3="-1" result="borda"/>
    <feFlood flood-color="#ffffff" flood-opacity="0.85"/><feComposite in2="borda" operator="in" result="bordaLuz"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="26" result="s"/><feOffset in="s" dy="30" result="so"/>
    <feFlood flood-color="#0b0420" flood-opacity="0.7"/><feComposite in2="so" operator="in" result="sombra"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="40" result="h"/>
    <feFlood flood-color="#c4b5fd" flood-opacity="0.35"/><feComposite in2="h" operator="in" result="halo"/>
    <feMerge><feMergeNode in="sombra"/><feMergeNode in="halo"/><feMergeNode in="luz"/><feMergeNode in="bordaLuz"/></feMerge>
  </filter>
  <filter id="brilho" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur in="SourceGraphic" stdDeviation="10" result="g"/>
    <feMerge><feMergeNode in="g"/><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
 </defs>"""


def letra(ch, x=512, y=690, tam=520, peso=820):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONTE}" style="font-weight:{peso};font-variation-settings:&quot;wght&quot; {peso}" font-size="{tam}" fill="url(#vidroCor)">{ch}</text>'


C1, C2 = "#e0f2fe", "#bae6fd"   # cores do detalhe (iguais às barras do Sonyx)

ICONES = {
    # Appyx — grelha 2×2 de apps em vidro + seta de instalação a brilhar
    "appyx": dict(fundo=(820, 170, 170, 860, 990, 560),
        glifo='''<g fill="url(#vidroCor)">
          <rect x="210" y="210" width="268" height="268" rx="68"/>
          <rect x="546" y="210" width="268" height="268" rx="68"/>
          <rect x="210" y="546" width="268" height="268" rx="68"/>
          <rect x="546" y="546" width="268" height="268" rx="68" opacity="0.55"/></g>''',
        detalhe=f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#brilho)">
          <path d="M680 598 V746 M622 692 L680 752 L738 692" stroke="{C1}" stroke-width="30"/>
          <path d="M618 780 H742" stroke="{C2}" stroke-width="22"/></g>'''),
    # Taskyx — linha de comando em vidro (> _) + visto de aprovação
    "taskyx": dict(fundo=(820, 170, 170, 860, 990, 560),
        glifo='''<g fill="none" stroke="url(#vidroCor)" stroke-linecap="round" stroke-linejoin="round" stroke-width="112">
          <path d="M270 330 L470 512 L270 694"/><path d="M560 700 H760"/></g>''',
        detalhe=f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#brilho)">
          <path d="M610 370 l62 62 l126 -140" stroke="{C1}" stroke-width="30"/></g>'''),
    # Sonyx (A) — «S» em vidro + barras de equalizador (como o atual, no novo vidro)
    "sonyx": dict(fundo=(820, 170, 170, 860, 980, 560), glifo=letra("S", tam=560, y=705),
        detalhe=f'''<g stroke-linecap="round" filter="url(#brilho)">
          <path d="M220 470 V560" stroke="{C1}" stroke-width="24"/><path d="M268 488 V542" stroke="{C2}" stroke-width="20"/>
          <path d="M804 430 V520" stroke="{C1}" stroke-width="24"/><path d="M756 448 V502" stroke="{C2}" stroke-width="20"/>
          <path d="M172 498 V532" stroke="{C2}" stroke-width="16"/><path d="M852 458 V492" stroke="{C2}" stroke-width="16"/></g>'''),
    # Sonyx (B) — nota musical dupla em vidro + ondas de som
    "sonyx-nota": dict(fundo=(820, 170, 170, 860, 980, 560),
        glifo='''<g fill="url(#vidroCor)">
          <ellipse cx="350" cy="700" rx="92" ry="70" transform="rotate(-22 350 700)"/>
          <ellipse cx="640" cy="640" rx="92" ry="70" transform="rotate(-22 640 640)"/>
          <rect x="400" y="300" width="44" height="400" rx="22"/><rect x="690" y="240" width="44" height="400" rx="22"/>
          <path d="M400 300 L734 220 V330 L400 410 Z"/></g>''',
        detalhe=f'''<g fill="none" stroke-linecap="round" filter="url(#brilho)">
          <path d="M800 450 q40 60 0 120" stroke="{C1}" stroke-width="16"/><path d="M850 410 q66 100 0 200" stroke="{C2}" stroke-width="14"/>
          <path d="M210 380 q-34 50 0 100" stroke="{C2}" stroke-width="14"/></g>'''),
    # 4online TCG — cartas colecionáveis em vidro + raio (original, sem personagens de terceiros)
    "tcg": dict(fundo=(820, 170, 170, 860, 980, 560),
        glifo='''<g fill="url(#vidroCor)">
          <rect x="196" y="262" width="330" height="460" rx="40" transform="rotate(-16 361 492)"/>
          <rect x="430" y="300" width="330" height="460" rx="40" transform="rotate(9 595 530)" stroke="#000" stroke-width="18"/></g>''',
        detalhe=f'''<g filter="url(#brilho)">
          <rect x="234" y="302" width="254" height="380" rx="24" transform="rotate(-16 361 492)" fill="none" stroke="#7c3aed" stroke-width="10" opacity="0.55"/>
          <rect x="468" y="340" width="254" height="380" rx="24" transform="rotate(9 595 530)" fill="none" stroke="#7c3aed" stroke-width="12" opacity="0.75"/>
          <path d="M620 380 L520 560 H600 L560 700 L690 500 H606 L650 380 Z" fill="#fde68a" stroke="#fef3c7" stroke-width="6" stroke-linejoin="round"/>
          <path d="M250 200 q7 36 40 43 q-33 7 -40 43 q-7 -36 -40 -43 q33 -7 40 -43z" fill="{C1}"/></g>'''),
    # Alto Mar — veleiro (duas velas + casco) + ondas
    "altomar": dict(fundo=(820, 170, 170, 860, 980, 560),
        glifo='''<g fill="url(#vidroCor)">
          <path d="M490 170 C420 300 330 470 250 610 L490 610 Z"/>
          <path d="M534 250 C600 380 680 500 744 610 L534 610 Z"/>
          <path d="M210 660 H814 C786 750 712 794 626 794 H398 C312 794 238 750 210 660 Z"/></g>''',
        detalhe=f'''<g fill="none" stroke-linecap="round" filter="url(#brilho)">
          <path d="M250 866 q33 -28 66 0 t66 0 t66 0 t66 0 t66 0 t66 0 t66 0 t66 0" stroke="{C1}" stroke-width="15"/></g>'''),
    # Edyx — capelo (faculdade) + borla + estrela de IA
    "eduaix": dict(fundo=(800, 160, 160, 860, 990, 520),
        glifo='''<g fill="url(#vidroCor)">
          <path d="M512 240 L812 366 L512 492 L212 366 Z"/>
          <path d="M352 452 L512 520 L672 452 V570 C672 622 600 662 512 662 C424 662 352 622 352 570 Z"/></g>''',
        detalhe=f'''<g fill="none" stroke-linecap="round" filter="url(#brilho)">
          <path d="M512 366 L770 420 V590" stroke="{C1}" stroke-width="12"/>
          <path d="M770 590 l-22 64 h44 z" fill="{C2}" stroke="{C2}" stroke-width="8" stroke-linejoin="round"/>
          <path d="M812 180 q9 46 52 55 q-43 9 -52 55 q-9 -46 -52 -55 q43 -9 52 -55z" fill="{C1}" stroke="none"/></g>'''),
    # Horários — calendário com argolas, grelha de dias e relógio
    "horarios": dict(fundo=(830, 180, 150, 870, 980, 600),
        glifo='''<g fill="url(#vidroCor)">
          <rect x="384" y="196" width="46" height="96" rx="23"/><rect x="594" y="196" width="46" height="96" rx="23"/>
          <path d="M318 262 H366 V292 a32 32 0 0 0 82 0 V262 H576 V292 a32 32 0 0 0 82 0 V262 H706 a72 72 0 0 1 72 72 V720 a72 72 0 0 1 -72 72 H318 a72 72 0 0 1 -72 -72 V334 a72 72 0 0 1 72 -72 Z"/></g>''',
        detalhe=f'''<g filter="url(#brilho)">
          <path d="M290 396 H734" stroke="#6d28d9" stroke-width="16" stroke-linecap="round" opacity="0.8"/>
          <g fill="#7c3aed" opacity="0.85">
            <rect x="306" y="450" width="70" height="56" rx="14"/><rect x="402" y="450" width="70" height="56" rx="14"/><rect x="498" y="450" width="70" height="56" rx="14"/>
            <rect x="306" y="532" width="70" height="56" rx="14"/><rect x="402" y="532" width="70" height="56" rx="14"/>
            <rect x="306" y="614" width="70" height="56" rx="14"/><rect x="402" y="614" width="70" height="56" rx="14"/><rect x="498" y="614" width="70" height="56" rx="14"/></g>
          <circle cx="652" cy="600" r="76" fill="#1e1136" opacity="0.55"/>
          <circle cx="652" cy="600" r="62" fill="none" stroke="{C1}" stroke-width="13"/>
          <path d="M652 562 v40 l28 18" fill="none" stroke="{C2}" stroke-width="12" stroke-linecap="round"/></g>'''),
    # Tunyx (antes SantosProxy) — globo (rede) + setas de ida e volta
    "proxy": dict(fundo=(800, 150, 190, 880, 990, 560),
        glifo='''<circle cx="500" cy="500" r="262" fill="url(#vidroCor)"/>''',
        detalhe=f'''<g fill="none" stroke-linecap="round" filter="url(#brilho)">
          <g stroke="#6d28d9" stroke-width="15" opacity="0.8">
            <ellipse cx="500" cy="500" rx="112" ry="250"/><path d="M500 250 V750 M252 500 H748"/>
            <path d="M286 372 Q500 430 714 372 M286 628 Q500 570 714 628"/></g>
          <g stroke="{C1}" stroke-width="15" stroke-linejoin="round">
            <path d="M640 790 H850 M806 748 l44 42 l-44 42"/><path d="M850 870 H640 M684 828 l-44 42 l44 42"/></g></g>'''),
    "subtitles": dict(fundo=(820, 170, 170, 860, 990, 600),
        glifo='<path d="M300 250 h424 a96 96 0 0 1 96 96 v220 a96 96 0 0 1 -96 96 h-210 l-120 104 v-104 h-94 a96 96 0 0 1 -96 -96 v-220 a96 96 0 0 1 96 -96z" fill="url(#vidroCor)"/>',
        detalhe=f'''<g stroke-linecap="round" filter="url(#brilho)">
          <path d="M330 420 h250" stroke="#6d28d9" stroke-width="30" opacity="0.85"/><path d="M620 420 h74" stroke="#6d28d9" stroke-width="30" opacity="0.85"/>
          <path d="M330 500 h120" stroke="#7c3aed" stroke-width="30" opacity="0.8"/><path d="M490 500 h204" stroke="#7c3aed" stroke-width="30" opacity="0.8"/></g>'''),
    # Inkyx — folha de notas com canto dobrado + linhas + «+»
    "onenote": dict(fundo=(800, 160, 170, 860, 990, 540),
        glifo='''<g fill="url(#vidroCor)">
          <path d="M300 196 H592 L716 320 V772 a56 56 0 0 1 -56 56 H300 a56 56 0 0 1 -56 -56 V252 a56 56 0 0 1 56 -56 Z"/></g>''',
        detalhe=f'''<g stroke-linecap="round" filter="url(#brilho)">
          <path d="M592 196 V290 a30 30 0 0 0 30 30 H716" fill="none" stroke="#ddd6fe" stroke-width="10" opacity="0.9"/>
          <g stroke="#6d28d9" stroke-width="22" opacity="0.8"><path d="M316 430 H640"/><path d="M316 510 H640"/><path d="M316 590 H560"/><path d="M316 670 H600"/></g>
          <path d="M812 600 v132 M746 666 h132" stroke="{C1}" stroke-width="24"/></g>'''),
    "porquinho": dict(fundo=(820, 180, 170, 870, 980, 600),
        glifo='''<g fill="url(#vidroCor)">
          <path d="M330 360 c-90 -40 -110 -150 -70 -190 c60 10 140 70 170 120z"/><path d="M694 360 c90 -40 110 -150 70 -190 c-60 10 -140 70 -170 120z"/>
          <ellipse cx="512" cy="550" rx="260" ry="235"/></g>''',
        detalhe=f'''<g filter="url(#brilho)">
          <ellipse cx="512" cy="610" rx="108" ry="76" fill="none" stroke="{C1}" stroke-width="14"/>
          <ellipse cx="476" cy="610" rx="18" ry="26" fill="{C2}"/><ellipse cx="548" cy="610" rx="18" ry="26" fill="{C2}"/>
          <circle cx="410" cy="470" r="22" fill="#4c1d95"/><circle cx="614" cy="470" r="22" fill="#4c1d95"/></g>'''),
    # Murdyx — lupa de detetive com «?» dentro
    "murdoku": dict(fundo=(800, 170, 170, 860, 990, 560),
        glifo='''<g fill="url(#vidroCor)">
          <path fill-rule="evenodd" d="M450 236 a210 210 0 1 0 0.1 0 Z M450 316 a130 130 0 1 1 -0.1 0 Z"/>
          <line x1="630" y1="616" x2="800" y2="786" stroke="url(#vidroCor)" stroke-width="86" stroke-linecap="round"/></g>''',
        detalhe=f'''<g filter="url(#brilho)"><text x="450" y="500" text-anchor="middle" font-family="{FONTE}" style="font-weight:800" font-size="190" fill="{C1}">?</text></g>'''),
    # Contyx — calculadora minimalista (Opção B, aprovada pelo Pedro)
    "contyx": dict(fundo=(820, 170, 170, 860, 990, 560),
        glifo='''<g fill="url(#vidroCor)"><rect x="220" y="180" width="584" height="664" rx="112"/></g>''',
        detalhe=f'''<g filter="url(#brilho)">
          <rect x="306" y="264" width="412" height="132" rx="34" fill="#0f172a" opacity="0.55"/>
          <rect x="306" y="264" width="412" height="132" rx="34" fill="none" stroke="{C1}" stroke-width="14"/>
          <path d="M580 330 h86" fill="none" stroke="{C1}" stroke-width="18" stroke-linecap="round"/>
          <circle cx="364" cy="500" r="38" fill="{C1}"/><circle cx="512" cy="500" r="38" fill="{C1}"/><circle cx="660" cy="500" r="38" fill="{C2}"/>
          <circle cx="364" cy="636" r="38" fill="{C1}"/><circle cx="512" cy="636" r="38" fill="{C1}"/>
          <circle cx="364" cy="736" r="38" fill="{C1}"/><circle cx="512" cy="736" r="38" fill="{C1}"/>
          <rect x="622" y="598" width="76" height="176" rx="38" fill="{C2}"/></g>'''),
    # Deployx — foguete em vidro + chama (opção B de 4, escolhida pelo Pedro a 05/12/2026)
    "deployx-foguete": dict(fundo=(820, 170, 170, 860, 990, 560),
        glifo='''<g fill="url(#vidroCor)">
          <path d="M512 150 C612 230 650 340 650 470 V650 H374 V470 C374 340 412 230 512 150 Z"/>
          <path d="M374 500 L276 640 V730 L374 670 Z"/><path d="M650 500 L748 640 V730 L650 670 Z"/></g>''',
        detalhe=f'''<g filter="url(#brilho)">
          <circle cx="512" cy="410" r="62" fill="#1e1136" opacity="0.5"/><circle cx="512" cy="410" r="62" fill="none" stroke="{C1}" stroke-width="14"/>
          <path d="M440 680 Q512 900 584 680 Z" fill="#fde68a" stroke="#fef3c7" stroke-width="6" stroke-linejoin="round"/>
          <path d="M812 200 q9 46 52 55 q-43 9 -52 55 q-9 -46 -52 -55 q43 -9 52 -55z" fill="{C1}"/></g>'''),
}

NOMES = {"appyx": "Appyx", "taskyx": "Taskyx", "sonyx": "Sonyx (A: S)", "sonyx-nota": "Sonyx (B: nota)", "tcg": "Tradyx", "altomar": "Nautyx", "eduaix": "Edyx", "horarios": "Horyx", "proxy": "Tunyx", "subtitles": "Subyx",
         "onenote": "Inkyx", "porquinho": "Bolotyx", "murdoku": "Murdyx", "contyx": "Contyx", "deployx-foguete": "Deployx"}


def camadas(nome):
    """SVG de 3 camadas (2048 px): fundo, máscara do glifo (branco sobre preto) e detalhe (fundo transparente)."""
    i = ICONES[nome]
    vx, vy, mx, my, cx, cy = i["fundo"]
    defs = DEFS
    for k, v in dict(vx=vx, vy=vy, mx=mx, my=my, cx=cx, cy=cy).items():
        defs = defs.replace("{" + k + "}", str(v))
    cab = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="2048" height="2048">{ESTILO}{defs}'
    glifo = i["glifo"].replace('url(#vidroCor)', '#ffffff')
    return {"fundo": f"{cab}{FUNDO}</svg>",
            "mascara": f'{cab}<rect width="1024" height="1024" fill="#000"/>{glifo}</svg>',
            "detalhe": f"{cab}{i['detalhe']}</svg>"}


def chrome_png(html, destino, w, h):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", f"--screenshot={destino}", "--default-background-color=00000000",
                    "file://" + f.name], check=True, capture_output=True)
    os.unlink(f.name)


def main():
    import vidro
    escolhidos = sys.argv[1:] or list(ICONES)
    for d in ("svg", "png", ".camadas"):
        os.makedirs(f"{AQUI}/{d}", exist_ok=True)
    for n in escolhidos:
        cam = camadas(n)
        for k, v in cam.items():
            open(f"{AQUI}/svg/{n}-{k}.svg", "w").write(v)
            fundo_html = "#000" if k == "mascara" else "transparent"
            chrome_png(f'<html><body style="margin:0;background:{fundo_html}">{v}</body></html>', f"{AQUI}/.camadas/{n}-{k}.png", 2048, 2048)
        vidro.compor(f"{AQUI}/.camadas/{n}", f"{AQUI}/png/{n}-1024.png")
        print("ok", n)
    # Folha de aprovação: 3x3, cantos arredondados como no iPhone, com o nome por baixo (+ Sonyx como referência)
    atuais = {"4online": ("4online (atual)", "~/Code/4online/brand/4online-icon-512.png"),
              "sonyx": ("Sonyx (atual)", "~/Code/Sonyx/public/icon-512.png"),
              "tcg": ("4online TCG (atual)", "~/Code/PokCards/public/brand/icon-512.png")}
    itens = [(t, "file://" + os.path.expanduser(f)) for t, f in atuais.values()]
    itens += [(NOMES[n], f"file://{AQUI}/png/{n}-1024.png") for n in ICONES]
    cel = "".join(f'<figure><img src="{u}"><figcaption>{t}</figcaption></figure>' for t, u in itens)
    folha = f'''<html><body style="margin:0;background:#111;font-family:-apple-system,Helvetica;color:#eee">
      <div style="display:grid;grid-template-columns:repeat(4,260px);gap:26px;padding:34px">{cel}</div>
      <style>figure{{margin:0;text-align:center}} img{{width:260px;height:260px;border-radius:58px}} figcaption{{margin-top:10px;font-size:19px}}</style></body></html>'''
    chrome_png(folha, f"{AQUI}/folha.png", 1186, 68 + 319 * -(-len(itens) // 4))
    print("folha", f"{AQUI}/folha.png")


if __name__ == "__main__":
    main()
