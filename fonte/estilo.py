"""Moldura das artes do Canedo (4:3, 1440x1080) seguindo o design system Canedo."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyBboxPatch, Circle, Rectangle, Polygon
from PIL import Image
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 1440, 1080
M = 96
ROXO, VERDE, VERDE_ESCURO = "#400078", "#16DE37", "#00AB48"
TEXTO, TEXTO_2, CINZA, LINHA, FUNDO_SUTIL = "#141414", "#5C5C5C", "#CFCFCF", "#E3E3E3", "#F5F5F5"
plt.rcParams.update({"font.family": "Poppins", "text.color": TEXTO})


def pt(px):
    return px * 0.72


def novo():
    fig = plt.figure(figsize=(14.4, 10.8), dpi=100)
    fig.patch.set_facecolor("white")
    base = fig.add_axes([0, 0, 1, 1], zorder=-5)
    base.set_xlim(0, W); base.set_ylim(H, 0); base.axis("off"); base.patch.set_alpha(0)
    fig._base = base
    return fig


def texto(fig, x, y, s, px, peso="normal", cor=TEXTO, ha="left", va="top", **kw):
    return fig.text(x / W, 1 - y / H, s, fontsize=pt(px), fontweight=peso, color=cor, ha=ha, va=va, **kw)


def largura(fig, t):
    return t.get_window_extent(fig.canvas.get_renderer()).width


def segmentos_cabem(fig, x, y, partes, px, limite, peso="normal", va="top"):
    r = fig.canvas.get_renderer()
    while True:
        xs, ts = x, []
        for s, cor in partes:
            t = texto(fig, xs, y, s, px, peso=peso, cor=cor, va=va); ts.append(t)
            xs += t.get_window_extent(r).width
        if xs - x <= limite or px <= 20:
            segmentos_cabem.px = px
            return xs
        for t in ts:
            t.remove()
        px -= 2


_cache = {}


def img(nome):
    if nome not in _cache:
        im = Image.open(os.path.join(AQUI, "esc", nome + ".png")).convert("RGBA")
        bb = im.getbbox()
        _cache[nome] = im.crop(bb) if bb else im
    return _cache[nome]


def tem_escudo(nome):
    return os.path.exists(os.path.join(AQUI, "esc", nome + ".png"))


FALTANDO = set()


def imagem(fig, nome, xc, yc, h, maxw=None, alpha=1.0):
    b = fig._base
    if not tem_escudo(nome):
        FALTANDO.add(nome)
        r = (maxw or h) / 2 * 0.9
        b.add_patch(Circle((xc, yc), r, fc=FUNDO_SUTIL, ec=CINZA, lw=1.5, zorder=6, alpha=alpha))
        ini = "".join(p[0] for p in nome.replace("'", "").split()[:2]).upper()
        texto(fig, xc, yc, ini, max(12, r * 0.8), peso="bold", cor=TEXTO_2, ha="center", va="center_baseline", zorder=7)
        return 2 * r
    im = img(nome)
    w = h * im.width / im.height
    if maxw and w > maxw:
        h = h * maxw / w; w = maxw
    arr = np.asarray(im).astype(float) / 255
    if alpha < 1:
        arr[..., 3] *= alpha
    b.imshow(arr, extent=(xc - w / 2, xc + w / 2, yc + h / 2, yc - h / 2), zorder=6, interpolation="lanczos")
    b.set_xlim(0, W); b.set_ylim(H, 0); b.set_aspect("auto")
    return w


def caixa(fig, x0, y0, x1, y1, cor=FUNDO_SUTIL, raio=14, borda=None, lw=0, z=1):
    fig._base.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={raio}",
                                       fc=cor, ec=borda or cor, lw=lw, zorder=z))


def linha(fig, xs, ys, cor=LINHA, lw=2, z=2, **kw):
    fig._base.plot(xs, ys, color=cor, lw=lw, zorder=z, solid_capstyle="round", **kw)


def bandeira(fig, pais, xc, yc, h=30):
    """Bandeiras simplificadas (proporção 3:2), com borda fina."""
    b = fig._base
    w = h * 1.5
    x0, y0 = xc - w / 2, yc - h / 2
    if pais == "BRA":
        b.add_patch(Rectangle((x0, y0), w, h, fc="#009C3B", ec="none", zorder=7))
        b.add_patch(Polygon([(xc, y0 + h * .1), (x0 + w * .92, yc), (xc, y0 + h * .9), (x0 + w * .08, yc)],
                            fc="#FFDF00", ec="none", zorder=8))
        b.add_patch(Circle((xc, yc), h * .23, fc="#002776", ec="none", zorder=9))
    elif pais == "ARG":
        for i, c in enumerate(["#74ACDF", "white", "#74ACDF"]):
            b.add_patch(Rectangle((x0, y0 + i * h / 3), w, h / 3, fc=c, ec="none", zorder=7))
        b.add_patch(Circle((xc, yc), h * .09, fc="#F6B40E", ec="none", zorder=8))
    elif pais == "URU":
        for i in range(9):
            b.add_patch(Rectangle((x0, y0 + i * h / 9), w, h / 9, fc="white" if i % 2 == 0 else "#0038A8",
                                  ec="none", zorder=7))
        b.add_patch(Rectangle((x0, y0), w * .4, h * 5 / 9, fc="white", ec="none", zorder=8))
        b.add_patch(Circle((x0 + w * .2, y0 + h * 5 / 18), h * .14, fc="#FCD116", ec="none", zorder=9))
    elif pais == "MEX":
        for i, c in enumerate(["#006847", "white", "#CE1126"]):
            b.add_patch(Rectangle((x0 + i * w / 3, y0), w / 3, h, fc=c, ec="none", zorder=7))
        b.add_patch(Circle((xc, yc), h * .1, fc="#8B5A2B", ec="none", zorder=8))
    elif pais == "CHI":
        b.add_patch(Rectangle((x0, y0), w, h / 2, fc="white", ec="none", zorder=7))
        b.add_patch(Rectangle((x0, y0 + h / 2), w, h / 2, fc="#D52B1E", ec="none", zorder=7))
        b.add_patch(Rectangle((x0, y0), w / 3, h / 2, fc="#0039A6", ec="none", zorder=8))
        b.add_patch(Circle((x0 + w / 6, y0 + h / 4), h * .08, fc="white", ec="none", zorder=9))
    elif pais == "PAR":
        for i, c in enumerate(["#D52B1E", "white", "#0038A8"]):
            b.add_patch(Rectangle((x0, y0 + i * h / 3), w, h / 3, fc=c, ec="none", zorder=7))
        b.add_patch(Circle((xc, yc), h * .1, fc="white", ec="#3A7728", lw=1, zorder=8))
    elif pais == "POR":
        b.add_patch(Rectangle((x0, y0), w, h, fc="#FF0000", ec="none", zorder=7))
        b.add_patch(Rectangle((x0, y0), w * .4, h, fc="#006600", ec="none", zorder=8))
        b.add_patch(Circle((x0 + w * .4, yc), h * .17, fc="#FFCC00", ec="none", zorder=9))
    elif pais in ("COL", "ECU"):
        b.add_patch(Rectangle((x0, y0), w, h / 2, fc="#FCD116", ec="none", zorder=7))
        b.add_patch(Rectangle((x0, y0 + h / 2), w, h / 4, fc="#003893", ec="none", zorder=7))
        b.add_patch(Rectangle((x0, y0 + h * .75), w, h / 4, fc="#CE1126", ec="none", zorder=7))
        if pais == "ECU":
            b.add_patch(Circle((xc, yc), h * .14, fc="#8B5A2B", ec="none", zorder=8))
    b.add_patch(Rectangle((x0, y0), w, h, fc="none", ec=CINZA, lw=1, zorder=10))
    return w


def moldura(fig, titulo, subtitulo, notas=(), fonte=None, dx=0, limite=None):
    b = fig._base
    c = 40
    b.plot([c, c + 110], [c, c], color=LINHA, lw=2)
    b.plot([c, c], [c, c + 110], color=LINHA, lw=2)
    b.add_patch(Arc((c, c), 80, 80, theta1=0, theta2=90, color=VERDE, lw=4 * 0.72))
    partes = titulo if isinstance(titulo, list) else [(titulo, TEXTO)]
    segmentos_cabem(fig, M + dx, M, partes, 64, limite or (W - 2 * M - dx), peso="bold")
    sub = subtitulo if isinstance(subtitulo, list) else [(subtitulo, TEXTO_2)]
    ytit = M + round(segmentos_cabem.px * 1.08) + 18
    segmentos_cabem(fig, M + dx, ytit, sub, 34, limite or (W - 2 * M - dx))
    regua = 916
    b.plot([M, W - M], [regua, regua], color=LINHA, lw=2)
    y = regua + 22
    linhas = list(notas) + ([fonte] if fonte else [])
    for l in linhas:
        texto(fig, M, y, l, 22, cor=TEXTO_2); y += 30
    meio = regua + 22 + (len(linhas) * 30) / 2 - 2
    logo = Image.open(os.path.join(AQUI, "simbolo-roxo.png"))
    h = 56; w = round(logo.width * h / logo.height)
    logo = logo.resize((w, h), Image.LANCZOS)
    fig.figimage(np.asarray(logo), xo=W - M - w, yo=H - (meio + h / 2), zorder=10)


def salvar(fig, nome):
    caminho = os.path.join(AQUI, "saida", nome)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    fig.savefig(caminho, dpi=100, facecolor="white")
    plt.close(fig)
    return caminho
