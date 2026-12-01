"""Vidro líquido 3D para os ícones (usado por gerar.py). Precisa de numpy, scipy e Pillow.

compor(prefixo, destino): lê <prefixo>-fundo.png, -mascara.png e -detalhe.png (2048 px) e grava o ícone a 1024 px.
- Relevo: altura em cúpula (secção circular) a partir da distância à borda do glifo → normais da superfície.
- Cor: o fundo vê-se através do vidro (refratado pelas normais e desfocado), misturado com branco-lilás; mais opaco
  nas bordas (Fresnel). Luz de cima à esquerda: difusa + dois reflexos especulares (um forte e estreito, um largo).
- Sombra suave por baixo do glifo e um halo lilás à volta, como no ícone do Sonyx.
"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd

LUZ = np.array([-0.55, -0.65, 0.52])
LILAS = np.array([236, 230, 255], dtype=float) / 255
LILAS_FUNDO = np.array([196, 181, 253], dtype=float) / 255


def _carregar(p, modo):
    return np.asarray(Image.open(p).convert(modo), dtype=float) / 255


def compor(prefixo, destino):
    fundo = _carregar(f"{prefixo}-fundo.png", "RGB")
    a = _carregar(f"{prefixo}-mascara.png", "L")
    det = _carregar(f"{prefixo}-detalhe.png", "RGBA")
    H, W = a.shape

    # Relevo: distância à borda → cúpula. r0 = meia largura típica do traço.
    dentro = a > 0.5
    d = nd.distance_transform_edt(dentro)
    r0 = max(np.percentile(d[dentro], 97), 8.0)
    t = np.clip(d / r0, 0, 1)
    alt = np.sqrt(1 - (1 - t) ** 2)
    alt = nd.gaussian_filter(alt, 2.5) * r0 * 0.9
    gy, gx = np.gradient(alt)
    n = np.dstack([-gx, -gy, np.ones_like(gx)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)

    luz = LUZ / np.linalg.norm(LUZ)
    meio = luz + np.array([0, 0, 1.0])
    meio /= np.linalg.norm(meio)
    ndl = np.clip((n * luz).sum(2), 0, 1)
    ndh = np.clip((n * meio).sum(2), 0, 1)
    ndv = np.clip(n[..., 2], 0, 1)
    fresnel = (1 - ndv) ** 2.2

    # Fundo com sombra e halo (antes do vidro)
    sombra = nd.gaussian_filter(np.roll(a, int(H * 0.028), axis=0), H * 0.022)
    halo = nd.gaussian_filter(a, H * 0.035)
    base = fundo * (1 - 0.55 * sombra[..., None]) + LILAS_FUNDO * (0.28 * halo[..., None])

    # Vidro: fundo refratado e desfocado, misturado com branco-lilás
    desl = 0.22 * r0
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    turvo = np.dstack([nd.gaussian_filter(fundo[..., c], H * 0.012) for c in range(3)])
    refr = np.dstack([nd.map_coordinates(turvo[..., c], [yy - n[..., 1] * desl * 4, xx - n[..., 0] * desl * 4],
                                         order=1, mode="nearest") for c in range(3)])
    opac = np.clip(0.80 + 0.25 * fresnel, 0, 0.97)[..., None]
    # tom do vidro: branco em cima à esquerda → lilás-rosado em baixo à direita (como o «S» do Sonyx)
    ys, xs = np.nonzero(dentro)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    tt = np.clip(((yy - y0) / max(y1 - y0, 1) * 0.65 + (xx - x0) / max(x1 - x0, 1) * 0.35), 0, 1)[..., None]
    tom = np.array([1.0, 1.0, 1.0]) * (1 - tt) + np.array([0.86, 0.80, 0.99]) * tt
    cor = refr * (1 - opac) + tom * opac
    cor = cor * (0.92 + 0.20 * ndl[..., None])                       # difusa
    cor += (ndh ** 70)[..., None] * 1.1                               # reflexo forte
    cor += (ndh ** 9)[..., None] * 0.18                               # reflexo largo
    cor += fresnel[..., None] * np.array([0.35, 0.32, 0.45])          # borda luminosa
    # sombra interior em baixo à direita (dá volume)
    cor *= (1 - 0.12 * np.clip((n * -luz).sum(2), 0, 1))[..., None]
    cor = np.clip(cor, 0, 1)

    out = base * (1 - a[..., None]) + cor * a[..., None]
    # Detalhe por cima (alpha)
    da = det[..., 3:4]
    out = out * (1 - da) + det[..., :3] * da
    img = Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8), "RGB")
    img.resize((W // 2, H // 2), Image.LANCZOS).save(destino, optimize=True)
    # Camada da frente (vidro + detalhe, com transparência) para os ícones em camadas da Apple TV
    alfa = np.clip(a + da[..., 0] * (1 - a), 0, 1)
    rgb = (cor * (a * (1 - da[..., 0]))[..., None] + det[..., :3] * da) / np.maximum(alfa, 1e-6)[..., None]
    frente = np.dstack([np.clip(rgb, 0, 1), alfa[..., None]])
    Image.fromarray((frente * 255 + 0.5).astype(np.uint8), "RGBA").save(f"{prefixo}-frente.png", optimize=True)
