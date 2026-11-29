"""Artes do vídeo Brasil passa a Argentina na Libertadores (28/11/2026)."""
from estilo import *
from dados import *

FONTE = "Fonte: Conmebol."
AZUL_AR, AZUL_URU = "#2F80C9", "#0E2F66"
COR = {"BRA": VERDE_ESCURO, "ARG": AZUL_AR, "URU": AZUL_URU}
NOME = {"BRA": "Brasil", "ARG": "Argentina", "URU": "Uruguai"}


_moldura = moldura


def moldura(fig, *args, logo=True, **kw):
    """Moldura do canal com o logo da Libertadores no canto superior direito."""
    if logo:
        kw.setdefault("limite", W - 2 * M - kw.get("dx", 0) - 140)
        imagem(fig, "Libertadores", W - M - 58, M + 46, 92, maxw=116)
    _moldura(fig, *args, **kw)


def moldura_sem_logo(fig, *args, **kw):
    moldura(fig, *args, logo=False, **kw)


def pill(fig, xc, yc, s, cor, cor_txt="white", px=20, w=None):
    t = texto(fig, xc, yc, s, px, peso="bold", cor=cor_txt, ha="center", va="center_baseline")
    tw = w or largura(fig, t) + 28
    caixa(fig, xc - tw / 2, yc - 17, xc + tw / 2, yc + 17, cor=cor, raio=17, z=3)
    t.set_zorder(8)


# ------------------------------------------------------------------ 01
def a01():
    fig = novo()
    moldura(fig, [("O Brasil passa a Argentina ", TEXTO), ("62 anos depois", ROXO)],
            "Títulos da Libertadores acumulados por país, 1960 a 2026",
            fonte=FONTE)
    b = fig._base
    x0, x1, y0, y1 = 150, 1090, 270, 740   # área do gráfico
    X = lambda a: x0 + (a - 1960) * (x1 - x0) / (2027 - 1960)
    Y = lambda n: y1 - n * (y1 - y0) / 28
    # faixas de era
    caixa(fig, X(1962), y0 - 6, X(1988), y1, cor=FUNDO_SUTIL, raio=0, z=0)
    caixa(fig, X(2017), y0 - 6, X(2027), y1, cor="#E8F8EC", raio=0, z=0)
    texto(fig, X(1962) + 14, y0 + 30, "campeão entrava na semifinal", 18, peso="bold", cor=TEXTO_2)
    texto(fig, X(2022), y1 - 14, "ano todo", 18, peso="bold", cor=VERDE_ESCURO, ha="center", va="bottom")
    # grade
    for n in range(0, 29, 5):
        linha(fig, [x0, x1], [Y(n), Y(n)], cor=LINHA, lw=1, z=0.5)
        texto(fig, x0 - 16, Y(n), str(n), 20, cor=TEXTO_2, ha="right", va="center_baseline")
    for a in range(1960, 2027, 10):
        texto(fig, X(a), y1 + 16, str(a), 20, cor=TEXTO_2, ha="center")
        linha(fig, [X(a), X(a)], [y1, y1 + 8], cor=CINZA, lw=1.5)
    # séries (degraus)
    ac = acumulado()
    for p, lw in (("URU", 3.5), ("ARG", 5), ("BRA", 6.5)):
        xs, ys = [X(1960)], [Y(0)]
        for a, c in ac:
            xs += [X(a), X(a)]; ys += [ys[-1], Y(c[p])]
        xs.append(X(2027)); ys.append(ys[-1])
        b.plot(xs, ys, color=COR[p], lw=lw, zorder=4 if p != "BRA" else 5, solid_joinstyle="miter")
    # marcos
    def marco(a, n, txt, dx, dy, cor=TEXTO, ha="left"):
        b.add_patch(Circle((X(a + 0.5), Y(n)), 9, fc="white", ec=cor, lw=3, zorder=7))
        t = texto(fig, X(a + 0.5) + dx, Y(n) + dy, txt, 20, peso="bold", cor=cor, ha=ha, va="center_baseline")
        t.set_bbox(dict(fc="white", ec="none", pad=2)); t.set_zorder(9)
    marco(1963, 2, "1963: Brasil 2 x 0", -6, -60, cor=VERDE_ESCURO, ha="left")
    # maior vantagem argentina (10, de 1986 a 1991) e 2009 (9)
    import matplotlib.patheffects as pe
    def vao(a, txt, lado, yl):
        n_ar, n_br = dict(ac)[a]["ARG"], dict(ac)[a]["BRA"]
        xg = X(a + 0.5)
        b.plot([xg, xg], [Y(n_ar) + 6, Y(n_br) - 6], color=TEXTO, lw=2, zorder=6)
        for yy in (Y(n_ar) + 6, Y(n_br) - 6):
            b.plot([xg - 7, xg + 7], [yy, yy], color=TEXTO, lw=2, zorder=6)
        t = texto(fig, xg + (12 if lado else -12), Y(yl), txt, 18, peso="bold",
                  ha="left" if lado else "right", va="center_baseline", linespacing=1.15)
        t.set_path_effects([pe.withStroke(linewidth=5, foreground="white")]); t.set_zorder(9)
    ac_ = acumulado()
    marco(2018, 25, "2018: 25 x 18", -18, -16, ha="right")
    vao(1991, "1991: 10 de vantagem\n(15 x 5)", True, 13.3)
    vao(2009, "2009: 9 de vantagem\n(22 x 13)", True, 19.8)
    # marcos de regulamento (como na página)
    MARCOS = [(1962, "campeão entra direto na semi (até 1987)"), (1988, "mata-mata; campeão entra nas oitavas"),
              (1992, "São Paulo de Telê: começa o equilíbrio"), (1998, "mexicanos entram"),
              (2000, "32 times; campeão joga os grupos"), (2017, "47 times, ano todo, sem mexicanos"), (2019, "final em jogo único")]
    for k, (a_, t_) in enumerate(MARCOS):
        col, row = divmod(k, 4)
        lx, ly = M + col * 640, 800 + row * 28
        b.add_patch(Circle((lx + 11, ly), 11, fc=ROXO, ec="white", lw=1, zorder=9))
        texto(fig, lx + 11, ly, str(k + 1), 13, peso="bold", cor="white", ha="center", va="center_baseline", zorder=10)
        tt = texto(fig, lx + 30, ly, str(a_), 18, peso="bold", va="center_baseline")
        texto(fig, lx + 30 + largura(fig, tt) + 8, ly, t_, 18, cor=TEXTO_2, va="center_baseline")
    for i, a_ in enumerate((1962, 1988, 1992, 1998, 2000, 2017, 2019), 1):
        xm = X(a_ + 0.5)
        b.plot([xm, xm], [y0 + 22, y1], color=ROXO, lw=1.2, ls=(0, (2, 3)), alpha=.55, zorder=3)
        b.add_patch(Circle((xm, y0 + 8), 12, fc=ROXO, ec="white", lw=1.5, zorder=9))
        texto(fig, xm, y0 + 8, str(i), 15, peso="bold", cor="white", ha="center", va="center_baseline", zorder=10)
    # 2026
    b.add_patch(Circle((X(2026.5), Y(26)), 13, fc=VERDE_ESCURO, ec="white", lw=3, zorder=8))
    # rótulos finais
    for p, n, dy in (("BRA", 26, -24), ("ARG", 25, 22), ("URU", 8, 0)):
        yc = Y(n) + dy
        bandeira(fig, p, x1 + 52, yc, h=26)
        texto(fig, x1 + 86, yc, f"{NOME[p]} ", 22, peso="bold", cor=COR[p], va="center_baseline")
        texto(fig, W - M, yc, str(n), 30, peso="bold", cor=COR[p], ha="right", va="center_baseline")
    return salvar(fig, "01_linha_do_tempo_br_ar.png")




def a01b():
    """Versão limpa da linha do tempo: só as três curvas."""
    fig = novo()
    moldura(fig, [("O Brasil passa a Argentina ", TEXTO), ("62 anos depois", ROXO)],
            "Títulos da Libertadores acumulados por país, 1960 a 2026", fonte=FONTE)
    b = fig._base
    x0, x1, y0, y1 = 150, 1090, 280, 850
    X = lambda a: x0 + (a - 1960) * (x1 - x0) / (2027 - 1960)
    Y = lambda n: y1 - n * (y1 - y0) / 28
    for n in range(0, 29, 5):
        linha(fig, [x0, x1], [Y(n), Y(n)], cor=LINHA, lw=1, z=0.5)
        texto(fig, x0 - 16, Y(n), str(n), 20, cor=TEXTO_2, ha="right", va="center_baseline")
    for a in range(1960, 2027, 10):
        texto(fig, X(a), y1 + 16, str(a), 20, cor=TEXTO_2, ha="center")
        linha(fig, [X(a), X(a)], [y1, y1 + 8], cor=CINZA, lw=1.5)
    ac = acumulado()
    for p, lw in (("URU", 3.5), ("ARG", 5), ("BRA", 6.5)):
        xs, ys = [X(1960)], [Y(0)]
        for a, c in ac:
            xs += [X(a), X(a)]; ys += [ys[-1], Y(c[p])]
        xs.append(X(2027)); ys.append(ys[-1])
        b.plot(xs, ys, color=COR[p], lw=lw, zorder=4 if p != "BRA" else 5, solid_joinstyle="miter")
    b.add_patch(Circle((X(2026.5), Y(26)), 13, fc=VERDE_ESCURO, ec="white", lw=3, zorder=8))
    for p, n, dy in (("BRA", 26, -24), ("ARG", 25, 22), ("URU", 8, 0)):
        yc = Y(n) + dy
        bandeira(fig, p, x1 + 52, yc, h=26)
        texto(fig, x1 + 86, yc, f"{NOME[p]} ", 22, peso="bold", cor=COR[p], va="center_baseline")
        texto(fig, W - M, yc, str(n), 30, peso="bold", cor=COR[p], ha="right", va="center_baseline")
    return salvar(fig, "01b_linha_do_tempo_limpa.png")

def quadrados(fig, x, y, n, cor, lado=30, gap=6, por_linha=5):
    for i in range(n):
        r, c = divmod(i, por_linha)
        caixa(fig, x + c * (lado + gap), y + r * (lado + gap), x + c * (lado + gap) + lado,
              y + r * (lado + gap) + lado, cor=cor, raio=5, z=3)


# ------------------------------------------------------------------ 02
DECADAS = [(1960, 1969, "Anos 1960"), (1970, 1979, "Anos 1970"), (1980, 1989, "Anos 1980"), (1990, 1999, "Anos 1990"),
           (2000, 2009, "Anos 2000"), (2010, 2019, "Anos 2010"), (2020, 2026, "Anos 2020"), (2017, 2026, "Desde 2017")]


def a02():
    fig = novo()
    moldura(fig, [("Década a década: ", TEXTO), ("7 x 0 nos anos 2020", ROXO)],
            "Títulos da Libertadores por década: Brasil x Argentina",
            notas=["Anos 2020: 7 edições (2020 a 2026). \"Desde 2017\": desde a mudança de formato (47 times, ano todo).",
                   "Os outros títulos são de Uruguai, Paraguai, Colômbia, Chile e Equador."],
            fonte=FONTE)
    b = fig._base
    x0, x1, yb, yt = M + 40, W - M, 830, 330
    cw = (x1 - x0 - 30) / 8
    Y = lambda n: yb - n * (yb - yt) / 10
    for n in (0, 2, 4, 6, 8, 10):
        linha(fig, [x0, x1], [Y(n), Y(n)], cor=LINHA, lw=1, z=0.5)
        texto(fig, x0 - 14, Y(n), str(n), 18, cor=TEXTO_2, ha="right", va="center_baseline")
    for i, (a0, a1, rot) in enumerate(DECADAS):
        s_ = [CAMPEAO[y] for y in range(a0, a1 + 1)]
        br, ar = s_.count("BRA"), s_.count("ARG")
        xi = x0 + i * cw + (30 if i == 7 else 0)
        xc = xi + cw / 2
        if i == 7:
            caixa(fig, xi + 4, yt - 60, xi + cw - 4, yb + 80, cor="#E8F8EC", raio=10, z=0)
            b.plot([xi - 15, xi - 15], [yt - 40, yb + 60], color=CINZA, lw=1.5, ls=(0, (3, 3)))
        for k, (p, n) in enumerate((("BRA", br), ("ARG", ar))):
            bx = xc - 42 + k * 44
            if n:
                caixa(fig, bx, Y(n), bx + 38, yb, cor=COR[p], raio=4, z=3)
            texto(fig, bx + 19, Y(n) - 10, str(n), 28, peso="bold", cor=COR[p], ha="center", va="bottom")
        venc = "BRA" if br > ar else "ARG" if ar > br else None
        texto(fig, xc, yb + 22, rot, 19, peso="bold", ha="center")
        if venc:
            bandeira(fig, venc, xc, yb + 70, h=24)
    lx = M + 40
    for k, p in enumerate(("BRA", "ARG")):
        caixa(fig, lx + k * 180, 268, lx + k * 180 + 22, 290, cor=COR[p], raio=4)
        texto(fig, lx + k * 180 + 32, 279, NOME[p], 20, peso="bold", va="center_baseline")
    texto(fig, lx + 380, 279, "bandeira: quem ganhou mais na década", 18, cor=TEXTO_2, va="center_baseline")
    return salvar(fig, "02_titulos_por_decada.png")


# ------------------------------------------------------------------ 03
def faixa(fig, y, anos, pais, rot, periodo):
    bw, gap = 114, 12
    bandeira(fig, pais, M + 24, y - 40, h=30)
    texto(fig, M + 58, y - 40, rot, 30, peso="bold", va="center_baseline")
    texto(fig, M + 58 + 190, y - 40, periodo, 24, cor=TEXTO_2, va="center_baseline")
    total = 0
    for i, a in enumerate(anos):
        x = M + i * (bw + gap)
        clube = [c for (aa, p, c, *_) in FINAIS if aa == a][0]
        ok = CAMPEAO[a] == pais; total += ok
        caixa(fig, x, y, x + bw, y + 48, cor=COR[pais] if ok else FUNDO_SUTIL, raio=10, z=2)
        cor_t = "white" if ok else TEXTO_2
        texto(fig, x + bw / 2, y + 25, str(a), 24, peso="bold", cor=cor_t, ha="center", va="center_baseline")
        imagem(fig, clube, x + bw / 2, y + 92, 56, maxw=56, alpha=1 if ok else 0.35)
        if ok and a <= 1987 and a >= 1962 and CLUBE_DE[a] == CLUBE_DE[a - 1]:
            pill(fig, x + bw / 2, y + 144, "direto na semi", AZUL_AR, px=13, w=bw - 4)
    texto(fig, W - M, y - 40, f"{total} de 10", 40, peso="bold", cor=COR[pais], ha="right", va="center_baseline")
    return total


def a03():
    fig = novo()
    moldura(fig, [("Nem a Argentina dominou ", TEXTO), ("assim", ROXO)],
            "Melhor sequência de 10 edições da Libertadores de cada país",
            notas=["Direto na semi: defendia o título e entrou na semifinal (regra de 1962 a 1987). A Argentina também",
                   "fez 8 em 10 de 1966 a 1975 e de 1969 a 1978. Brasileiros não disputaram 1966, 1969 e 1970."],
            fonte=FONTE)
    faixa(fig, 320, list(range(2017, 2027)), "BRA", "Brasil", "2017 a 2026")
    faixa(fig, 540, list(range(1967, 1977)), "ARG", "Argentina", "1967 a 1976")
    caixa(fig, M, 760, W - M, 880, cor="white", borda=ROXO, lw=2.5)
    texto(fig, M + 36, 802, "Os 9 títulos brasileiros vieram de 5 clubes, todos jogando a fase de grupos.", 26, peso="bold", va="center_baseline")
    texto(fig, M + 36, 844, "Os 8 argentinos, de 3 clubes; em 5 deles, o campeão entrou direto na semifinal.", 23, cor=TEXTO_2, va="center_baseline")
    return salvar(fig, "03_janela_de_10.png")


# ------------------------------------------------------------------ 04
def barra_finais(fig, x, y, larg, pais, t, v):
    tot = t + v
    caixa(fig, x, y, x + larg * t / tot, y + 54, cor=COR[pais], raio=8, z=3)
    caixa(fig, x + larg * t / tot + 4, y, x + larg, y + 54, cor=CINZA, raio=8, z=3)
    texto(fig, x + 16, y + 27, f"{t} títulos", 22, peso="bold", cor="white", va="center_baseline", zorder=8)
    texto(fig, x + larg - 16, y + 27, f"{v} vices", 20, peso="bold", cor=TEXTO, ha="right", va="center_baseline", zorder=8)
    texto(fig, x + larg + 24, y + 27, f"{round(100 * t / tot)}%", 40, peso="bold", cor=COR[pais], va="center_baseline")


def a04():
    fig = novo()
    moldura(fig, [("O argentino decidia melhor. ", TEXTO), ("Decidia.", ROXO)],
            "Títulos e vices em finais da Libertadores, por era",
            notas=["De 1988 a 2026, sem as finais entre clubes do mesmo país (7 do Brasil e 1 da Argentina), em que o",
                   "vice daquele país é garantido. Percentual: títulos sobre finais disputadas."],
            fonte=FONTE)
    blocos = [(1960, 1987, False, "1960 a 1987", "o campeão entrava na semifinal"),
              (1988, 2026, True, "1988 a 2026", "contra clubes de outros países")]
    for k, (a0, a1, sem, rot, sub) in enumerate(blocos):
        y = 280 + k * 300
        texto(fig, M, y, rot, 34, peso="bold")
        texto(fig, M + 230, y + 8, sub, 24, cor=TEXTO_2)
        ordem = ("ARG", "BRA") if k == 0 else ("BRA", "ARG")
        for j, p in enumerate(ordem):
            t, v = finais_stats(p, a0, a1, sem)
            yy = y + 74 + j * 86
            bandeira(fig, p, M + 24, yy + 27, h=30)
            texto(fig, M + 60, yy + 27, NOME[p], 24, peso="bold", va="center_baseline")
            barra_finais(fig, M + 230, yy, 820, p, t, v)
    return salvar(fig, "04_quem_decide_melhor.png")


# ------------------------------------------------------------------ 05
def a05():
    fig = novo()
    h2h = [(a, pc, cc, cv) for a, pc, cc, pv, cv in FINAIS if {pc, pv} == {"ARG", "BRA"}]
    ar = sum(p == "ARG" for _, p, _, _ in h2h); br = len(h2h) - ar
    moldura(fig, [("Desde 2012, ", TEXTO), ("5 x 0", ROXO), (" para o Brasil", TEXTO)],
            f"Todas as finais da Libertadores entre clubes do Brasil e da Argentina",
            notas=["O último argentino a vencer um brasileiro numa final foi o Estudiantes, contra o Cruzeiro, em 2009."],
            fonte=FONTE)
    col = [h2h[:9], h2h[9:]]
    for c, lista in enumerate(col):
        x0 = M + c * 640
        for i, (a, p, camp, vice) in enumerate(lista):
            y = 304 + i * 64
            recente = p == "BRA"
            if recente:
                caixa(fig, x0 - 14, y - 29, x0 + 610, y + 29, cor="#E8F8EC", raio=8, z=0)
            texto(fig, x0, y, str(a), 26, peso="bold", cor=VERDE_ESCURO if recente else TEXTO, va="center_baseline")
            bandeira(fig, p, x0 + 106, y, h=24)
            imagem(fig, camp, x0 + 158, y - 2, 38, maxw=38)
            t = texto(fig, x0 + 186, y, camp, 24, peso="bold", va="center_baseline")
            xv = x0 + 186 + largura(fig, t) + 14
            texto(fig, xv, y, "x", 20, cor=TEXTO_2, va="center_baseline")
            imagem(fig, vice, xv + 36, y - 2, 30, maxw=30, alpha=0.7)
            texto(fig, xv + 58, y, vice, 22, cor=TEXTO_2, va="center_baseline")
    for c in range(2):
        texto(fig, M + c * 640 + 186, 264, "campeão  x  vice", 18, peso="bold", cor=TEXTO_2, va="center_baseline")
    yb = 304 + 8 * 64 - 28
    caixa(fig, M + 626, yb, W - M, yb + 92, cor="white", borda=LINHA, lw=2, raio=12)
    xc = (M + 626 + W - M) / 2
    texto(fig, xc, yb + 48, "x", 30, peso="bold", cor=TEXTO, ha="center", va="center_baseline")
    texto(fig, xc - 24, yb + 48, f"Argentina {ar}", 32, peso="bold", cor=AZUL_AR, ha="right", va="center_baseline")
    texto(fig, xc + 24, yb + 48, f"{br} Brasil", 32, peso="bold", cor=VERDE_ESCURO, ha="left", va="center_baseline")
    return salvar(fig, "05_finais_br_x_ar.png")


# ------------------------------------------------------------------ 06
def a06():
    fig = novo()
    moldura(fig, [("Mesmo estádio, ", TEXTO), ("58 anos depois", ROXO)],
            "Palmeiras e Estudiantes nas finais da Libertadores de 1968 e 2026",
            notas=["Em 1968, o saldo de gols não desempatava: uma vitória para cada lado levou a um terceiro jogo."],
            fonte="Fonte: Conmebol e Estádio Centenário.")
    gap = 32; cw = (W - 2 * M - gap) / 2
    cards = [("1968", "três jogos", [("2/5", "La Plata", "Estudiantes", 2, 1, "Palmeiras"),
                                     ("7/5", "Pacaembu", "Palmeiras", 3, 1, "Estudiantes"),
                                     ("16/5", "Centenário", "Palmeiras", 0, 2, "Estudiantes")], "Estudiantes"),
             ("2026", "jogo único", [("28/11", "Centenário", "Palmeiras", 1, 0, "Estudiantes")], "Palmeiras")]
    for k, (ano, sub, jogos, camp) in enumerate(cards):
        x0 = M + k * (cw + gap); x1 = x0 + cw
        caixa(fig, x0, 262, x1, 880, cor=FUNDO_SUTIL)
        texto(fig, x0 + 32, 292, ano, 60, peso="bold", cor=ROXO if k else TEXTO)
        texto(fig, x0 + 200, 330, sub, 24, cor=TEXTO_2, va="center_baseline")
        for i, (data, est, m, gm, gv, v) in enumerate(jogos):
            y = 440 + i * 120 if k == 0 else 680
            cen = est == "Centenário"
            if cen:
                caixa(fig, x0 + 16, y - 52, x1 - 16, y + 60, cor="white", borda=ROXO, lw=2, raio=12, z=1)
            texto(fig, x0 + 36, y - 30, f"{data} · {est}", 20, peso="bold" if cen else "normal",
                  cor=ROXO if cen else TEXTO_2, va="center_baseline")
            xm = x0 + cw / 2
            imagem(fig, m, xm - 140, y + 20, 56, maxw=56)
            texto(fig, xm, y + 20, f"{gm} x {gv}", 40, peso="bold", ha="center", va="center_baseline")
            imagem(fig, v, xm + 140, y + 20, 56, maxw=56)
        texto(fig, x0 + 32, 836, "Campeão:", 24, cor=TEXTO_2, va="center_baseline")
        imagem(fig, camp, x0 + 208, 828, 44, maxw=44)
        texto(fig, x0 + 244, 836, camp, 26, peso="bold", va="center_baseline")
        if k == 1:
            for j, (num, txt) in enumerate((("4º", "título do Palmeiras"), ("8º", "título brasileiro seguido"))):
                yy = 440 + j * 80
                texto(fig, x0 + 32, yy, num, 44, peso="bold", cor=VERDE_ESCURO, va="center_baseline")
                texto(fig, x0 + 120, yy, txt, 26, va="center_baseline")
    return salvar(fig, "06_1968_x_2026.png")


# ------------------------------------------------------------------ 07
TECNICOS = [("Carlos Bianchi", "ARG", [(1994, "Vélez"), (2000, "Boca"), (2001, "Boca"), (2003, "Boca")]),
            ("Osvaldo Zubeldía", "ARG", [(1968, "Estudiantes"), (1969, "Estudiantes"), (1970, "Estudiantes")]),
            ("Abel Ferreira", "POR", [(2020, "Palmeiras"), (2021, "Palmeiras"), (2026, "Palmeiras")])]


def a07():
    fig = novo()
    moldura(fig, [("Abel iguala ", TEXTO), ("Zubeldía", ROXO)],
            "Técnicos com mais títulos da Libertadores",
            notas=["Zubeldía era o técnico do Estudiantes que venceu o Palmeiras na final de 1968.",
                   "Nos 8 títulos brasileiros seguidos: 5 com técnico português e 3 com brasileiro."],
            fonte="Fonte: Conmebol e RSSSF.")
    for i, (nome, pais, tit) in enumerate(TECNICOS):
        y = 300 + i * 190
        abel = nome.startswith("Abel")
        caixa(fig, M, y, W - M, y + 160, cor="#E8F8EC" if abel else FUNDO_SUTIL)
        texto(fig, M + 36, y + 58, nome, 34, peso="bold", va="center_baseline", cor=VERDE_ESCURO if abel else TEXTO)
        bandeira(fig, pais, M + 52, y + 99, h=22)
        texto(fig, M + 80, y + 106, "Argentina" if pais == "ARG" else "Portugal", 22, cor=TEXTO_2, va="center_baseline")
        texto(fig, M + 470, y + 80, str(len(tit)), 80, peso="bold", ha="center", va="center_baseline",
              cor=VERDE_ESCURO if abel else TEXTO)
        for j, (ano, clube) in enumerate(tit):
            x = M + 580 + j * 165
            caixa(fig, x, y + 26, x + 150, y + 134, cor="white", borda=LINHA, lw=2, raio=10, z=2)
            texto(fig, x + 75, y + 56, str(ano), 26, peso="bold", ha="center", va="center_baseline")
            imagem(fig, clube, x + 75, y + 98, 42, maxw=42)
    return salvar(fig, "07_tecnicos_mais_titulos.png")


PAISES = {"BRA": "Brasil", "ARG": "Argentina", "URU": "Uruguai", "COL": "Colômbia", "PAR": "Paraguai",
          "ECU": "Equador", "CHI": "Chile"}


# ------------------------------------------------------------------ 08
def a08():
    fig = novo()
    moldura(fig, [("8 edições sem título: ", TEXTO), ("recorde da Argentina", ROXO)],
            "Edições seguidas sem campeão na Libertadores, por país",
            notas=["Escudo: último campeão de cada país. A seca mais longa da Argentina tinha sido de 7 edições (1987 a 1993)."],
            fonte=FONTE)
    dados = []
    for p in PAISES:
        anos = [a for a, pc, *_ in FINAIS if pc == p]
        ult = max(anos); clube = [c for a, pc, c, *_ in FINAIS if a == ult][0]
        dados.append((2026 - ult, p, len(anos), ult, clube))
    dados.sort(key=lambda d: -d[0])
    xb, xmax = 640, W - M - 70
    for i, (seca, p, n, ult, clube) in enumerate(dados):
        y = 300 + i * 84
        arg = p == "ARG"
        if arg:
            caixa(fig, M - 14, y - 36, W - M + 14, y + 36, cor="#E6F0FA", raio=10, z=0)
        bandeira(fig, p, M + 24, y, h=30)
        texto(fig, M + 62, y - 10, PAISES[p], 26, peso="bold", va="center_baseline")
        texto(fig, M + 62, y + 20, f"{n} título{'s' if n > 1 else ''}", 18, cor=TEXTO_2, va="center_baseline")
        imagem(fig, clube, 352, y, 46, maxw=46)
        texto(fig, 388, y, f"{clube}, {ult}", 20, cor=TEXTO_2, va="center_baseline")
        if seca:
            larg = (xmax - xb) * seca / 38
            caixa(fig, xb, y - 18, xb + larg, y + 18, cor=AZUL_AR if arg else TEXTO, raio=6, z=2)
            texto(fig, xb + larg + 14, y, str(seca), 30, peso="bold", cor=AZUL_AR if arg else TEXTO, va="center_baseline")
        else:
            pill(fig, xb + 120, y, "campeão em 2026", VERDE_ESCURO, w=240)
    return salvar(fig, "08_secas_por_pais.png")


# ------------------------------------------------------------------ 09
def a09():
    fig = novo()
    moldura(fig, [("8 seguidas: ", TEXTO), ("o dobro", ROXO), (" do recorde argentino", TEXTO)],
            "Maior sequência de títulos seguidos da Libertadores, por país",
            fonte=FONTE)
    seq = [("BRA", [range(2019, 2027)], "2019 a 2026"), ("ARG", [range(1967, 1971), range(1972, 1976)], "1967–70 e 1972–75"),
           ("URU", [range(1960, 1962), range(1987, 1989)], "1960–61 e 1987–88"),
           ("PAR", [], ""), ("COL", [], ""), ("CHI", [], ""), ("ECU", [], "")]
    sq, gap = 84, 12
    y = 280
    for p, faixas, per in seq[:3]:
        n = len(faixas[0])
        bandeira(fig, p, M + 24, y + 48, h=30)
        texto(fig, M + 62, y + 48, PAISES[p], 30, peso="bold", va="center_baseline")
        for r, anos in enumerate(faixas):
            yy = y + r * 100
            texto(fig, 488, yy + 48, f"{anos[0]}–{str(anos[-1])[2:]}", 20, peso="bold", cor=COR[p], ha="right", va="center_baseline")
            for j, a in enumerate(anos):
                x = 500 + j * (sq + gap)
                caixa(fig, x, yy + 6, x + sq, yy + 90, cor="white", borda=COR[p], lw=3, raio=10, z=2)
                imagem(fig, CLUBE_DE[a], x + sq / 2, yy + 48, 58, maxw=60)
        texto(fig, 500 + n * (sq + gap) + 10, y + 50, str(n), 60, peso="bold", cor=COR[p], va="center_baseline")
        y += 100 * len(faixas) + 24
    y = 870
    texto(fig, M, y, "1 título seguido no máximo:", 24, peso="bold", va="center_baseline")
    x = M + 380
    for p, *_ in seq[3:]:
        bandeira(fig, p, x + 22, y - 6, h=26)
        t = texto(fig, x + 52, y, PAISES[p], 24, va="center_baseline")
        x += 52 + largura(fig, t) + 40
    return salvar(fig, "09_sequencias_por_pais.png")


# ------------------------------------------------------------------ 10
CAMPEOES_19 = [(2019, "Flamengo", "River"), (2020, "Palmeiras", "Santos"), (2021, "Palmeiras", "Flamengo"),
               (2022, "Flamengo", "Athletico"), (2023, "Fluminense", "Boca"), (2024, "Botafogo", "Atlético-MG"),
               (2025, "Flamengo", "Palmeiras"), (2026, "Palmeiras", "Estudiantes")]


def a10():
    fig = novo()
    moldura(fig, [("Dos 8 títulos, ", TEXTO), ("6 são de Flamengo e Palmeiras", ROXO)],
            "Campeões da Libertadores desde 2019",
            notas=["Nas finais desde 2019, Flamengo e Palmeiras só perderam um para o outro (2021 e 2025)."],
            fonte=FONTE)
    bw, gap = 144, 14
    for i, (a, camp, vice) in enumerate(CAMPEOES_19):
        x = M + i * (bw + gap)
        top = camp in ("Flamengo", "Palmeiras")
        caixa(fig, x, 290, x + bw, 560, cor="#E8F8EC" if top else FUNDO_SUTIL, raio=12)
        texto(fig, x + bw / 2, 330, str(a), 28, peso="bold", ha="center", va="center_baseline",
              cor=VERDE_ESCURO if top else TEXTO_2)
        imagem(fig, camp, x + bw / 2, 420, 100, maxw=100, alpha=1 if top else 0.55)
        texto(fig, x + bw / 2, 504, camp, 18, peso="bold", ha="center", va="center_baseline", cor=TEXTO if top else TEXTO_2)
        texto(fig, x + bw / 2, 534, f"x {vice}", 16, ha="center", va="center_baseline", cor=TEXTO_2)
    blocos = [("3", "títulos do Flamengo", "2019, 2022 e 2025", "Flamengo"),
              ("3", "títulos do Palmeiras", "2020, 2021 e 2026", "Palmeiras"),
              ("2", "de outros brasileiros", "Fluminense 2023 e Botafogo 2024", None)]
    cw = (W - 2 * M - 2 * 24) / 3
    for k, (num, l1, l2, esc) in enumerate(blocos):
        x0 = M + k * (cw + 24)
        caixa(fig, x0, 600, x0 + cw, 870, cor="white", borda=LINHA, lw=2)
        texto(fig, x0 + 30, 620, num, 96, peso="bold", cor=VERDE_ESCURO if esc else TEXTO_2)
        if esc:
            imagem(fig, esc, x0 + cw - 70, 680, 80, maxw=80)
        else:
            imagem(fig, "Fluminense", x0 + cw - 130, 680, 70, maxw=70)
            imagem(fig, "Botafogo", x0 + cw - 55, 680, 70, maxw=70)
        texto(fig, x0 + 30, 790, l1, 26, peso="bold")
        texto(fig, x0 + 30, 828, l2, 20, cor=TEXTO_2)
    return salvar(fig, "10_flamengo_palmeiras.png")


# ------------------------------------------------------------------ 11
ABEL = [(2020, "Campeão", "x Santos, no Maracanã"), (2021, "Campeão", "x Flamengo, em Montevidéu"),
        (2022, "Semifinal", "eliminado pelo Athletico"), (2023, "Semifinal", "eliminado pelo Boca, nos pênaltis"),
        (2024, "Oitavas", "eliminado pelo Botafogo"), (2025, "Vice", "perdeu a final para o Flamengo"),
        (2026, "Campeão", "x Estudiantes, em Montevidéu")]


CAMP_FP = {  # ano: (fase, adversário que eliminou / da final, detalhe)
    "Flamengo": {2019: ("Campeão", "River", ""), 2020: ("Oitavas", "Racing", "pênaltis"), 2021: ("Vice", "Palmeiras", ""),
                 2022: ("Campeão", "Athletico", ""), 2023: ("Oitavas", "Olimpia", ""), 2024: ("Quartas", "Peñarol", ""),
                 2025: ("Campeão", "Palmeiras", ""), 2026: ("Semifinal", "Estudiantes", "pênaltis")},
    "Palmeiras": {2019: ("Quartas", "Grêmio", ""), 2020: ("Campeão", "Santos", ""), 2021: ("Campeão", "Flamengo", ""),
                  2022: ("Semifinal", "Athletico", ""), 2023: ("Semifinal", "Boca", "pênaltis"), 2024: ("Oitavas", "Botafogo", ""),
                  2025: ("Vice", "Flamengo", ""), 2026: ("Campeão", "Estudiantes", "")}}


def a11():
    fig = novo()
    moldura(fig, [("Flamengo e Palmeiras: ", TEXTO), ("11 semifinais em 8 anos", ROXO)],
            "Campanhas na Libertadores desde 2019 e quem cruzou o caminho de cada um",
            notas=["Escudo: adversário da final ou quem eliminou. Abel Ferreira assumiu o Palmeiras nas oitavas de 2020.",
                   "Melhor dos outros brasileiros: Atlético-MG e Fluminense, 2 semis cada; os outros 7 clubes somam 9."],
            fonte=FONTE)
    cor_fase = {"Campeão": VERDE_ESCURO, "Vice": TEXTO, "Semifinal": "#7A7A7A", "Quartas": CINZA, "Oitavas": CINZA}
    cols = {"Flamengo": 300, "Palmeiras": 830}
    for cl, x0 in cols.items():
        semis = sum(1 for f, *_ in CAMP_FP[cl].values() if f in ("Campeão", "Vice", "Semifinal"))
        imagem(fig, cl, x0 + 22, 284, 48, maxw=48)
        texto(fig, x0 + 56, 284, cl, 28, peso="bold", va="center_baseline")
        texto(fig, x0 + 470, 284, f"{semis} semis", 26, peso="bold", cor=ROXO, ha="right", va="center_baseline")
    for i, a in enumerate(range(2019, 2027)):
        y = 350 + i * 68
        if i:
            linha(fig, [M, W - M], [y - 34, y - 34], cor=LINHA, lw=1.5)
        texto(fig, M, y, str(a), 28, peso="bold", va="center_baseline")
        for cl, x0 in cols.items():
            fase, adv, det = CAMP_FP[cl][a]
            pill(fig, x0 + 75, y - 9 + 9, fase, cor_fase[fase], cor_txt="white" if fase in ("Campeão", "Vice", "Semifinal") else TEXTO, px=18, w=150)
            texto(fig, x0 + 170, y, "x", 18, cor=TEXTO_2, va="center_baseline")
            imagem(fig, adv, x0 + 210, y - 1, 40, maxw=42)
            texto(fig, x0 + 240, y, adv + (f" · {det}" if det else ""), 18, cor=TEXTO_2, va="center_baseline")
            if cl == "Palmeiras" and a == 2020:
                pill(fig, x0 + 420, y, "Abel chega", ROXO, px=15, w=120)
    return salvar(fig, "11_flamengo_palmeiras_campanhas.png")


# ------------------------------------------------------------------ 12
def a12():
    fig = novo()
    moldura_sem_logo(fig, [("O Palmeiras lidera sozinho ", TEXTO), ("5 de 6 rankings", ROXO)],
            "Palmeiras na história da Libertadores, entre os clubes brasileiros",
            notas=["Dados até 28/11/2026, incluindo fases preliminares. Em títulos, lidera empatado com o Flamengo."],
            fonte="Fonte: oGol (bate com Julio Cesar Cardoso, @SheeDJulio) e Conmebol.", limite=W - 2 * M - 130)
    imagem(fig, "Palmeiras", W - M - 48, M + 56, 96, maxw=96)
    cards = [("4", "títulos", "1999, 2020, 2021 e 2026", "1º, com o Flamengo"),
             ("8", "finais", "4 títulos e 4 vices", "recorde brasileiro"),
             ("26", "participações", "de 1961 a 2026", "1º entre brasileiros"),
             ("153", "vitórias", "37 a mais que o 2º", "1º entre brasileiros"),
             ("512", "pontos", "em 268 jogos, 3 por vitória", "1º entre brasileiros"),
             ("516", "gols", "saldo de +253", "1º entre brasileiros")]
    gap = 24; cw = (W - 2 * M - 2 * gap) / 3; ch = 290
    for k, (num, l1, l2, tag) in enumerate(cards):
        r, c = divmod(k, 3)
        x0 = M + c * (cw + gap); y0 = 270 + r * (ch + 22)
        caixa(fig, x0, y0, x0 + cw, y0 + ch, cor=FUNDO_SUTIL)
        texto(fig, x0 + 30, y0 + 20, num, 96, peso="bold", cor=VERDE_ESCURO if k else TEXTO)
        texto(fig, x0 + 30, y0 + 150, l1, 28, peso="bold")
        texto(fig, x0 + 30, y0 + 190, l2, 20, cor=TEXTO_2)
        pill(fig, x0 + 30 + 120, y0 + 248, tag, VERDE_ESCURO if k else TEXTO, px=17, w=240)
    return salvar(fig, "12_palmeiras_recordes.png")



def anota(fig, x, y, ano, cor, frase, jogo=None, ha="left"):
    """Anotação padrão: ano colorido + frase em preto; embaixo, escudos do jogo (mandante, placar, visitante)."""
    r = fig.canvas.get_renderer()
    t1 = texto(fig, 0, 0, ano + " ", 19, peso="bold", cor=cor, va="center_baseline")
    t2 = texto(fig, 0, 0, frase, 19, peso="bold", cor=TEXTO, va="center_baseline")
    w1, w2 = largura(fig, t1), largura(fig, t2)
    t1.remove(); t2.remove()
    larg = w1 + w2
    jw = 0
    if jogo:
        e1, plac, e2 = jogo
        tp = texto(fig, 0, 0, plac, 18, peso="bold", va="center_baseline"); wp = largura(fig, tp); tp.remove()
        jw = 36 + 10 + wp + 10 + 36
        larg = max(larg, jw)
    x0 = x if ha == "left" else x - larg
    caixa(fig, x0 - 6, y - 18, x0 + larg + 6, y + (50 if jogo else 12), cor="white", raio=4, z=5)
    texto(fig, x0, y, ano + " ", 19, peso="bold", cor=cor, va="center_baseline", zorder=9)
    texto(fig, x0 + w1, y, frase, 19, peso="bold", cor=TEXTO, va="center_baseline", zorder=9)
    if jogo:
        jx = x0 if ha == "left" else x0 + larg - jw
        imagem(fig, e1, jx + 18, y + 30, 32, maxw=34)
        texto(fig, jx + 46, y + 36, plac, 18, peso="bold", va="center_baseline", zorder=9)
        imagem(fig, e2, jx + 46 + wp + 28, y + 30, 32, maxw=34)


# ------------------------------------------------------------------ 13
from matamatas import MM

NOTA_MM = ["Mata-mata: ida e volta, jogo único ou desempate, com preliminares e finais; sem as semifinais",
           "em grupo de 1966 a 1987. Contagem confere com a da Placar (Brasil 44 x 41 até set/2025)."]
FONTE_MM = "Fonte: Wikipedia e RSSSF, edição por edição."


def a13():
    fig = novo()
    moldura(fig, [("Nos mata-matas, de 11 atrás ", TEXTO), ("a 6 na frente", ROXO)],
            "Classificações brasileiras menos argentinas, mata-mata a mata-mata",
            notas=NOTA_MM, fonte=FONTE_MM)
    b = fig._base
    saldo = []; s = 0
    for m in MM:
        s += 1 if m[4] == "BR" else -1; saldo.append(s)
    n = len(MM)
    x0, x1, y0, y1 = 150, 1020, 300, 860
    vmin, vmax = -15, 8
    X = lambda i: x0 + i * (x1 - x0) / n
    Y = lambda v: y0 + (vmax - v) * (y1 - y0) / (vmax - vmin)
    # faixas
    caixa(fig, x0, Y(vmax), x1, Y(0), cor="#E8F8EC", raio=0, z=0)
    caixa(fig, x0, Y(0), x1, Y(vmin), cor=FUNDO_SUTIL, raio=0, z=0)
    bandeira(fig, "BRA", x0 + 34, Y(vmax) + 26, h=24)
    bandeira(fig, "ARG", x0 + 34, Y(vmin) - 26, h=24)
    for v in range(-15, 9, 5):
        linha(fig, [x0, x1], [Y(v), Y(v)], cor=LINHA if v else CINZA, lw=1 if v else 2, z=0.5)
        texto(fig, x0 - 14, Y(v), f"{abs(v)}" if v else "0", 18, cor=TEXTO_2, ha="right", va="center_baseline")
    # anos no eixo
    for alvo in (1960, 1988, 2000, 2010, 2020):
        i = next(k for k, m in enumerate(MM) if m[0] >= alvo)
        texto(fig, X(i), y1 + 14, str(MM[i][0]), 18, cor=TEXTO_2, ha="center")
        linha(fig, [X(i), X(i)], [y1, y1 + 8], cor=CINZA, lw=1.5)
    # linha em degraus
    prev = 0
    for i, v in enumerate(saldo):
        cor = VERDE_ESCURO if v > 0 else (AZUL_AR if v < 0 else "#8A8A8A")
        b.plot([X(i), X(i)], [Y(prev), Y(v)], color=cor, lw=3.5, zorder=4, solid_capstyle="butt")
        b.plot([X(i), X(i + 1)], [Y(v), Y(v)], color=cor, lw=3.5, zorder=4, solid_capstyle="butt")
        prev = v
    def ponto(i, cor):
        b.add_patch(Circle((X(i + 0.5), Y(saldo[i])), 8, fc="white", ec=cor, lw=3, zorder=7))
    i63 = next(k for k, m in enumerate(MM) if m[0] == 1963)
    ipico = saldo.index(min(saldo))
    ivir = next(k for k in range(ipico, n) if saldo[k] > 0)
    for i, c in ((i63, VERDE_ESCURO), (ipico, AZUL_AR), (ivir, VERDE_ESCURO)):
        ponto(i, c)
    anota(fig, X(i63 + 0.5) + 14, Y(saldo[i63]) - 64, "1963", VERDE_ESCURO, "final: Brasil 2 x 1", ("Santos", "x", "Boca"))
    anota(fig, X(ipico + 0.5) - 14, Y(saldo[ipico]) + 26, "2020", AZUL_AR, "oitavas: Argentina 38 x 27, a maior vantagem",
          ("Internacional", "x", "Boca"), ha="right")
    anota(fig, X(ivir + 0.5) - 16, Y(saldo[ivir]) - 74, "2024", VERDE_ESCURO, "oitavas: Brasil passa, 41 x 40",
          ("Atlético-MG", "x", "San Lorenzo"), ha="right")
    # painel direito
    br = sum(m[4] == "BR" for m in MM); ar = n - br
    xp = 1070
    caixa(fig, xp, 300, W - M, 860, cor="white", borda=LINHA, lw=2)
    texto(fig, (xp + W - M) / 2, 340, f"{n} mata-matas", 22, peso="bold", cor=TEXTO_2, ha="center")
    for k, (p, v) in enumerate((("BRA", br), ("ARG", ar))):
        yy = 392 + k * 136
        bandeira(fig, p, xp + 46, yy, h=26)
        texto(fig, xp + 78, yy, NOME[p], 20, peso="bold", va="center_baseline")
        texto(fig, xp + 24, yy + 58, str(v), 52, peso="bold", cor=COR[p], va="center_baseline")
    antes = [m for m in MM if m[0] < 2019 or (m[0] == 2019 and m[1] != "Final")]
    bb = sum(m[4] == "BR" for m in MM[len(antes):]); aa = n - len(antes) - bb
    linha(fig, [xp + 24, W - M - 24], [650, 650], cor=LINHA)
    texto(fig, xp + 24, 676, "Desde a final de 2019", 18, cor=TEXTO_2)
    texto(fig, xp + 24, 708, f"{bb} x {aa}", 44, peso="bold", cor=VERDE_ESCURO)
    texto(fig, xp + 24, 772, "Até a final de 2019", 18, cor=TEXTO_2)
    texto(fig, xp + 24, 800, f"{len(antes) - sum(m[4]=='AR' for m in antes)} x {sum(m[4]=='AR' for m in antes)}", 30, peso="bold", cor=AZUL_AR)
    return salvar(fig, "13_mata_matas_br_x_ar.png")


# ------------------------------------------------------------------ 14
FASE_CURTA = {"Oitavas": "Oitavas", "Quartas": "Quartas", "Semifinal": "Semi", "Final": "Final", "Preliminar": "Prelim."}


def a14():
    saldo = []; s = 0
    for m in MM:
        s += 1 if m[4] == "BR" else -1; saldo.append(s)
    ipico = saldo.index(min(saldo))
    lista = MM[ipico + 1:]
    br = sum(m[4] == "BR" for m in lista); ar = len(lista) - br
    fig = novo()
    moldura(fig, [("Depois da pior fase, ", TEXTO), (f"{br} x {ar}", ROXO), (" para o Brasil", TEXTO)],
            "Mata-matas Brasil x Argentina na Libertadores, das semifinais de 2020 à final de 2026",
            notas=["Até as oitavas de 2020, a Argentina vencia o histórico por 38 x 27, a maior vantagem de todas.",
                   "Em negrito, quem passou."],
            fonte=FONTE_MM)
    por_col = (len(lista) + 1) // 2
    step = 46
    for k, m in enumerate(lista):
        c, r = divmod(k, por_col)
        x0 = M + c * 636; y = 290 + r * step
        ano, fase, cb, ca, venc, _ = m
        caixa(fig, x0 - 10, y - 20, x0 + 612, y + 20, cor="#E8F8EC" if venc == "BR" else FUNDO_SUTIL, raio=8, z=0)
        texto(fig, x0, y, f"{ano}", 19, peso="bold", va="center_baseline", cor=VERDE_ESCURO if venc == "BR" else AZUL_AR)
        texto(fig, x0 + 56, y, FASE_CURTA.get(fase, fase), 16, cor=TEXTO_2, va="center_baseline")
        imagem(fig, cb, x0 + 152, y, 30, maxw=30)
        texto(fig, x0 + 174, y, cb, 18, peso="bold" if venc == "BR" else "normal",
              cor=TEXTO if venc == "BR" else TEXTO_2, va="center_baseline")
        texto(fig, x0 + 362, y, "x", 16, cor=TEXTO_2, ha="center", va="center_baseline")
        imagem(fig, ca, x0 + 392, y, 30, maxw=30)
        nome_ar = {"Independiente Rivadavia": "Ind. Rivadavia", "Defensa y Justicia": "Defensa y Just.",
                   "Argentinos Juniors": "Argentinos Jrs."}.get(ca, ca)
        texto(fig, x0 + 414, y, nome_ar, 18, peso="bold" if venc == "AR" else "normal",
              cor=AZUL_AR if venc == "AR" else TEXTO_2, va="center_baseline")
    return salvar(fig, "14_mata_matas_desde_2020.png")


# ------------------------------------------------------------------ 15
FINAIS_EST = [(2010, "Internacional", "Chivas", "MEX", "5 x 3 no agregado"),
              (2011, "Santos", "Peñarol", "URU", "2 x 1 no agregado"),
              (2012, "Corinthians", "Boca", "ARG", "3 x 1 no agregado"),
              (2013, "Atlético-MG", "Olimpia", "PAR", "2 x 2, 4 x 3 nos pênaltis"),
              (2017, "Grêmio", "Lanús", "ARG", "3 x 1 no agregado"),
              (2019, "Flamengo", "River", "ARG", "2 x 1, jogo único"),
              (2023, "Fluminense", "Boca", "ARG", "2 x 1, na prorrogação"),
              (2026, "Palmeiras", "Estudiantes", "ARG", "1 x 0, jogo único")]


def a15():
    fig = novo()
    moldura(fig, [("O Brasil não perde final para estrangeiro ", TEXTO), ("desde 2009", ROXO)],
            "Finais da Libertadores com brasileiros, de 2010 a 2026",
            notas=["O último estrangeiro a vencer um brasileiro numa final foi o Estudiantes, sobre o Cruzeiro, em 2009."],
            fonte="Fonte: Conmebol e RSSSF.")
    texto(fig, M, 262, "Contra estrangeiro: 8 finais, 8 títulos", 24, peso="bold", cor=VERDE_ESCURO, va="center_baseline")
    gap = 16; cw = (W - 2 * M - 3 * gap) / 4; ch = 214
    for k, (ano, br, est, pais, placar) in enumerate(FINAIS_EST):
        r, c = divmod(k, 4)
        x0 = M + c * (cw + gap); y0 = 288 + r * (ch + 14)
        caixa(fig, x0, y0, x0 + cw, y0 + ch, cor=FUNDO_SUTIL)
        texto(fig, x0 + 20, y0 + 16, str(ano), 26, peso="bold", cor=VERDE_ESCURO)
        bandeira(fig, pais, x0 + cw - 38, y0 + 32, h=20)
        xm = x0 + cw / 2
        imagem(fig, br, xm - 60, y0 + 104, 70, maxw=70)
        texto(fig, xm, y0 + 104, "x", 20, cor=TEXTO_2, ha="center", va="center_baseline")
        imagem(fig, est, xm + 60, y0 + 104, 70, maxw=70, alpha=0.55)
        texto(fig, x0 + 20, y0 + 166, placar, 16, cor=TEXTO_2, va="center_baseline")
        texto(fig, x0 + 20, y0 + 192, f"{br} x {est}", 15, peso="bold", va="center_baseline")
    y = 288 + 2 * (ch + 14) + 26
    texto(fig, M, y, "As finais que o Brasil perdeu: só para o próprio Brasil", 24, peso="bold", cor=TEXTO, va="center_baseline")
    finais_br = [(a, c, v) for a, pc, c, pv, v in FINAIS if a >= 2010 and pc == "BRA" and pv == "BRA"]
    bw = (W - 2 * M - 4 * 12) / 5
    for k, (a, c, v) in enumerate(finais_br):
        x0 = M + k * (bw + 12)
        caixa(fig, x0, y + 22, x0 + bw, y + 92, cor="white", borda=LINHA, lw=2, raio=10)
        texto(fig, x0 + 16, y + 57, str(a), 22, peso="bold", va="center_baseline")
        imagem(fig, c, x0 + 108, y + 57, 44, maxw=44)
        texto(fig, x0 + 146, y + 57, "x", 16, cor=TEXTO_2, ha="center", va="center_baseline")
        imagem(fig, v, x0 + 182, y + 57, 44, maxw=44, alpha=0.55)
    return salvar(fig, "15_finais_desde_2009.png")


# ------------------------------------------------------------------ 16
# Líder brasileiro em cada recorde: fim de 2017 x hoje (após a final de 28/11/2026).
# Fonte: oGol (todos os jogos de cada clube na Libertadores, somados até 2017 e até 28/11/2026; pontos com 2 por vitória até 1994);
# semifinais e finais pelas campanhas (Wikipedia ES "Clubes brasileños en torneos internacionales").
RECORDES = [
    ("Participações", (["São Paulo"], 18), (["Palmeiras"], 26)),
    ("Jogos", (["São Paulo"], 181), (["Palmeiras"], 268)),
    ("Pontos", (["São Paulo"], 312), (["Palmeiras"], 512)),
    ("Vitórias", (["São Paulo"], 90), (["Palmeiras"], 153)),
    ("Gols marcados", (["Palmeiras"], 287), (["Palmeiras"], 516)),
    ("Semifinais", (["São Paulo"], 10), (["Palmeiras"], 13)),
    ("Finais", (["São Paulo"], 6), (["Palmeiras"], 8)),
    ("Títulos", (["São Paulo", "Santos", "Grêmio"], 3), (["Flamengo", "Palmeiras"], 4)),
]


def a16():
    fig = novo()
    moldura(fig, [("Em 2017, era o São Paulo. ", TEXTO), ("Hoje, é o Palmeiras", ROXO)],
            "O clube brasileiro que lidera cada recorde da Libertadores",
            notas=["Pontos: vitória valendo 3 em todas as edições. Em gols, o Palmeiras já liderava em 2017 (287 x 279).",
                   "Semifinais incluem os grupos semifinais até 1987."],
            fonte="Fonte: oGol, jogo a jogo, até 28/11/2026; semifinais e finais: Conmebol.")
    xa, xh, y0, step = 780, 1170, 332, 72
    caixa(fig, xh - 170, y0 - 82, xh + 170, y0 + 7 * step + 34, cor="#F1EAF7", raio=14, z=0)
    texto(fig, xa, y0 - 50, "ATÉ 2017", 24, peso="bold", cor=TEXTO_2, ha="center", va="center_baseline")
    texto(fig, xh, y0 - 50, "HOJE", 24, peso="bold", cor=ROXO, ha="center", va="center_baseline")
    for k, (rot, (ca, va), (ch, vh)) in enumerate(RECORDES):
        y = y0 + k * step
        if k: linha(fig, [M, xh - 170], [y - step / 2, y - step / 2], cor=LINHA, lw=1.5, z=0.5)
        texto(fig, M, y, rot, 30, peso="bold", va="center_baseline")
        for xc, cl, v, cor in ((xa, ca, va, TEXTO), (xh, ch, vh, ROXO)):
            n = len(cl); e = 54 if n == 1 else 50; g = 4
            larg = n * e + (n - 1) * g
            x = xc - 48 - larg / 2          # escudos centrados num eixo fixo
            for c in cl:
                imagem(fig, c, x + e / 2, y, e, maxw=e); x += e + g
            texto(fig, xc + 40, y, str(v), 34, peso="bold", cor=cor, va="center_baseline")
    return salvar(fig, "16_lideres_2017_x_hoje.png")


# ------------------------------------------------------------------ 17 e 18: todos os jogos
import json as _json
JOGOS = _json.load(open(os.path.join(AQUI, "jogos_br_ar.json"), encoding="utf-8"))
for _j in JOGOS:
    _bh = _j["pb"] == "h"
    _j["br"] = _j["h"] if _bh else _j["v"]
    _j["w"] = "E" if _j["gh"] == _j["gv"] else ("BR" if (_j["gh"] > _j["gv"]) == _bh else "AR")
FONTE_JG = "Fonte: RSSSF, edição por edição (1960–2024), e Wikipedia (2025–2026)."


def placar_jg(L):
    b = sum(j["w"] == "BR" for j in L); a = sum(j["w"] == "AR" for j in L)
    return b, len(L) - a - b, a


def a17():
    fig = novo()
    b, e, a = placar_jg(JOGOS)
    moldura(fig, [("Jogo a jogo, a virada foi ", TEXTO), ("na final de 2017", ROXO)],
            f"Vitórias brasileiras menos argentinas, jogo a jogo, nos {len(JOGOS)} confrontos",
            notas=["Inclui fases preliminares e de grupos. Jogo decidido nos pênaltis conta como empate.",
                   "A Argentina ficou na frente de 1985 à final de 2017 e nunca mais liderou (em 2018, só empatou)."],
            fonte=FONTE_JG)
    bx = fig._base
    sal = []; s0 = 0
    for j in JOGOS:
        s0 += {"BR": 1, "AR": -1, "E": 0}[j["w"]]; sal.append(s0)
    n = len(sal)
    x0, x1, y0, y1 = 150, 1000, 300, 860
    vmin, vmax = -16, 30
    X = lambda i: x0 + i * (x1 - x0) / n
    Y = lambda v: y0 + (vmax - v) * (y1 - y0) / (vmax - vmin)
    caixa(fig, x0, Y(vmax), x1, Y(0), cor="#E8F8EC", raio=0, z=0)
    caixa(fig, x0, Y(0), x1, Y(vmin), cor=FUNDO_SUTIL, raio=0, z=0)
    bandeira(fig, "BRA", x0 + 34, Y(vmax) + 26, h=24)
    bandeira(fig, "ARG", x0 + 34, Y(vmin) - 26, h=24)
    for v in range(-10, 31, 10):
        linha(fig, [x0, x1], [Y(v), Y(v)], cor=LINHA if v else CINZA, lw=1 if v else 2, z=0.5)
        texto(fig, x0 - 14, Y(v), f"{abs(v)}" if v else "0", 18, cor=TEXTO_2, ha="right", va="center_baseline")
    for alvo in (1960, 1985, 2000, 2010, 2017):
        i = next(k for k, j in enumerate(JOGOS) if j["a"] >= alvo)
        texto(fig, X(i), y1 + 14, str(JOGOS[i]["a"]), 18, cor=TEXTO_2, ha="center")
        linha(fig, [X(i), X(i)], [y1, y1 + 8], cor=CINZA, lw=1.5)
    prev = 0
    for i, v in enumerate(sal):
        cor = VERDE_ESCURO if v > 0 else (AZUL_AR if v < 0 else "#8A8A8A")
        bx.plot([X(i), X(i)], [Y(prev), Y(v)], color=cor, lw=3, zorder=4, solid_capstyle="butt")
        bx.plot([X(i), X(i + 1)], [Y(v), Y(v)], color=cor, lw=3, zorder=4, solid_capstyle="butt")
        prev = v
    def marca(i, txt, dx, dy, ha, cor=TEXTO):
        bx.add_patch(Circle((X(i + 0.5), Y(sal[i])), 8, fc="white", ec=cor, lw=3, zorder=7))
        t = texto(fig, X(i + 0.5) + dx, Y(sal[i]) + dy, txt, 19, peso="bold", cor=cor, ha=ha, va="center_baseline", linespacing=1.2)
        t.set_bbox(dict(fc="white", ec="none", pad=2)); t.set_zorder(9)
    imin = sal.index(min(sal))
    ult_neg = max(k for k, v in enumerate(sal) if v < 0)
    i17 = next(k for k in range(ult_neg, n) if sal[k] > 0)   # o Brasil passa; a Argentina nunca mais fica na frente
    for i, c in ((imin, AZUL_AR), (i17, VERDE_ESCURO), (n - 1, VERDE_ESCURO)):
        bx.add_patch(Circle((X(i + 0.5), Y(sal[i])), 8, fc="white", ec=c, lw=3, zorder=7))
    jm, jv = JOGOS[imin], JOGOS[i17]
    anota(fig, X(imin + 0.5) + 16, Y(sal[imin]) + 22, str(jm["a"]), AZUL_AR, f"Argentina {-sal[imin]} vitórias à frente",
          (jm["h"], f'{jm["gh"]} x {jm["gv"]}', jm["v"]))
    anota(fig, X(i17 + 0.5) - 16, Y(sal[i17]) - 78, "nov/2017", VERDE_ESCURO, "final: o Brasil passa de vez",
          (jv["h"], f'{jv["gh"]} x {jv["gv"]}', jv["v"]), ha="right")
    anota(fig, X(n - 1 + 0.5) - 16, Y(sal[-1]) + 30, "2026", VERDE_ESCURO, f"+{sal[-1]}", ha="right")
    # painel
    xp = 1050
    caixa(fig, xp, 300, W - M, 860, cor="white", borda=LINHA, lw=2)
    texto(fig, (xp + W - M) / 2, 330, f"{len(JOGOS)} jogos", 22, peso="bold", cor=TEXTO_2, ha="center")
    for k, (rot, v, cor) in enumerate((("Brasil", b, VERDE_ESCURO), ("empates", e, "#8A8A8A"), ("Argentina", a, AZUL_AR))):
        yy = 392 + k * 70
        if rot in ("Brasil", "Argentina"):
            bandeira(fig, "BRA" if rot == "Brasil" else "ARG", xp + 40, yy, h=22)
        texto(fig, xp + 66 if rot != "empates" else xp + 24, yy, rot, 19, peso="bold", va="center_baseline")
        texto(fig, W - M - 22, yy, str(v), 40, peso="bold", cor=cor, ha="right", va="center_baseline")
    linha(fig, [xp + 22, W - M - 22], [610, 610], cor=LINHA)
    for k, (rot, L) in enumerate((("Até 2016", [j for j in JOGOS if j["a"] <= 2016]),
                                  ("De 2017 a 2026", [j for j in JOGOS if j["a"] >= 2017]))):
        bb, ee, aa = placar_jg(L)
        yy = 640 + k * 104
        texto(fig, xp + 24, yy, rot, 18, cor=TEXTO_2)
        texto(fig, xp + 24, yy + 30, f"{bb} x {aa}", 36, peso="bold", cor=VERDE_ESCURO if bb > aa else AZUL_AR)
        texto(fig, W - M - 22, yy + 44, f"{ee} emp.", 17, cor=TEXTO_2, ha="right")
    return salvar(fig, "17_todos_os_jogos.png")


def a18():
    fig = novo()
    FP = {"Flamengo", "Palmeiras"}
    rec = [j for j in JOGOS if j["a"] >= 2019]
    fp = [j for j in rec if j["br"] in FP]; ou = [j for j in rec if j["br"] not in FP]
    moldura(fig, [("Contra argentinos, ", TEXTO), ("a dupla quase não perde", ROXO)],
            "Jogos e mata-matas de brasileiros contra argentinos na Libertadores, 2019 a 2026",
            notas=["Inclui fases preliminares e de grupos. Jogo decidido nos pênaltis conta como empate.",
                   "Mata-matas: classificações x eliminações, com a final de 2019."],
            fonte=FONTE_JG)
    gap = 32; cw = (W - 2 * M - gap) / 2
    for k, (L, rot, escs) in enumerate(((fp, "Flamengo e Palmeiras", ["Flamengo", "Palmeiras"]),
                                        (ou, "Outros brasileiros", []))):
        x0 = M + k * (cw + gap); x1 = x0 + cw
        caixa(fig, x0, 262, x1, 880, cor="#E8F8EC" if k == 0 else FUNDO_SUTIL)
        if escs:
            for i, c in enumerate(escs):
                imagem(fig, c, x0 + 60 + i * 72, 320, 60, maxw=60)
            texto(fig, x0 + 32 + 2 * 72 + 8, 320, rot, 28, peso="bold", va="center_baseline")
        else:
            texto(fig, x0 + 32, 320, rot, 28, peso="bold", va="center_baseline")
        b, e, a = placar_jg(L)
        texto(fig, x0 + 32, 372, f"{len(L)} jogos", 22, cor=TEXTO_2, va="center_baseline")
        for i, (r, v, cor) in enumerate((("vitórias", b, VERDE_ESCURO), ("empates", e, "#8A8A8A"), ("derrotas", a, TEXTO))):
            yy = 440 + i * 78
            texto(fig, x0 + 32, yy, str(v), 54, peso="bold", cor=cor, va="center_baseline")
            texto(fig, x0 + 140, yy - 4, r, 22, va="center_baseline")
            texto(fig, x0 + 140, yy + 22, f"{round(100 * v / len(L))}% dos jogos", 16, cor=TEXTO_2, va="center_baseline")
        apr = round(100 * (3 * b + e) / (3 * len(L)))
        texto(fig, x0 + 32, 672, "Aproveitamento", 22, cor=TEXTO_2, va="center_baseline")
        texto(fig, x1 - 32, 672, f"{apr}%", 44, peso="bold", cor=VERDE_ESCURO if k == 0 else TEXTO, ha="right", va="center_baseline")
        linha(fig, [x0 + 32, x1 - 32], [712, 712], cor=CINZA, lw=1.5)
        mm = [m for m in MM if m[0] >= 2019 and ((m[2] in FP) == (k == 0))]
        dec = [m for m in mm if m[1] in ("Semifinal", "Final")]
        pv = lambda A: (sum(m[4] == "BR" for m in A), sum(m[4] == "AR" for m in A))
        (pa, ca), (pd, cd) = pv(mm), pv(dec)
        texto(fig, x0 + 32, 748, "Mata-matas", 22, peso="bold", va="center_baseline")
        texto(fig, x0 + 32, 808, f"{pa} x {ca}", 50, peso="bold", cor=VERDE_ESCURO if k == 0 else TEXTO, va="center_baseline")
        texto(fig, x0 + 32, 852, f"passou {pa}, caiu {ca} · {round(100 * pa / (pa + ca))}%", 17, cor=TEXTO_2, va="center_baseline")
        texto(fig, x1 - 32, 788, "semi e final", 17, cor=TEXTO_2, ha="right", va="center_baseline")
        texto(fig, x1 - 32, 832, f"{pd} x {cd}", 38, peso="bold", cor=VERDE_ESCURO if k == 0 else TEXTO, ha="right", va="center_baseline")
    return salvar(fig, "18_dupla_contra_argentinos.png")


# ------------------------------------------------------------------ 19: vagas x títulos (funil)
# Fonte: es.wikipedia "Anexo:Clubes brasileños/argentinos en torneos internacionales" (campanhas por edição, 29/11/2026)
# e en.wikipedia "YYYY Copa Libertadores" (número de participantes). Corrigidos 2 erros da lista argentina (Santos 1984, Grêmio 1998).
FUNIL = {  # (numerador, denominador) 1988–2016 e 2017–2026
    "BRA": [((117, 874), (81, 470)), ((62, 232), (38, 80)), ((33, 116), (23, 40)), ((21, 58), (14, 20)), ((12, 29), (9, 10))],
    "ARG": [((113, 874), (65, 470)), ((50, 232), (26, 80)), ((27, 116), (14, 40)), ((13, 58), (6, 20)), ((9, 29), (1, 10))],
}
ETAPAS = ["Vagas", "Quartas", "Semifinais", "Finais", "Títulos"]


def a19():
    fig = novo()
    moldura(fig, [("As vagas subiram 4 pontos. ", TEXTO), ("Os títulos, 49", ROXO)],
            "Fatia de Brasil e Argentina em cada etapa da Libertadores, de 1988 a 2016 e de 2017 a 2026",
            notas=["2017: 47 times, ano todo, mexicanos fora. Vagas fixas: Brasil de 5 para 7, Argentina de 5 para 6.",
                   "Vagas: clubes do país sobre o total de participantes. Quartas: 8 por edição; semis: 4; finais: 2."],
            fonte="Fonte: Wikipedia (campanhas por edição e número de participantes), 29/11/2026.")
    gap = 40; cw = (W - 2 * M - gap) / 2
    for k, p in enumerate(("BRA", "ARG")):
        x0 = M + k * (cw + gap); x1 = x0 + cw
        bandeira(fig, p, x0 + 22, 300, h=26)
        texto(fig, x0 + 52, 300, NOME[p], 30, peso="bold", va="center_baseline")
        xa, xb = x0 + 170, x1 - 30
        X = lambda v: xa + (xb - xa) * v / 100
        for v in (0, 50, 100):
            linha(fig, [X(v), X(v)], [330, 860], cor=LINHA, lw=1, z=0.5)
            texto(fig, X(v), 870, f"{v}%", 16, cor=TEXTO_2, ha="center")
        cor = COR[p] if p == "BRA" else "#2F80C9"
        for i, (et, (a, b)) in enumerate(zip(ETAPAS, FUNIL[p])):
            y = 385 + i * 105
            texto(fig, x0, y if "\n" not in et else y - 12, et, 24 if "\n" not in et else 19, peso="bold", va="center_baseline", linespacing=1.1)
            va_, vb_ = 100 * a[0] / a[1], 100 * b[0] / b[1]
            linha(fig, [X(va_), X(vb_)], [y - 8, y - 8], cor=CINZA, lw=6, z=2)
            fig._base.add_patch(Circle((X(va_), y - 8), 11, fc="white", ec="#8A8A8A", lw=3, zorder=6))
            fig._base.add_patch(Circle((X(vb_), y - 8), 13, fc=cor, ec="white", lw=2, zorder=7))
            sobe = vb_ >= va_
            texto(fig, X(va_) + (-16 if sobe else 16), y - 8, f"{int(va_ + 0.5)}%", 17, cor=TEXTO_2, ha="right" if sobe else "left", va="center_baseline")
            texto(fig, X(vb_) + (18 if sobe else -18), y - 8, f"{int(vb_ + 0.5)}%", 22, peso="bold", cor=cor, ha="left" if sobe else "right", va="center_baseline")
            texto(fig, x0, y + (24 if "\n" not in et else 36), f"{a[0]}/{a[1]}  ·  {b[0]}/{b[1]}", 14, cor=TEXTO_2, va="center_baseline")
    # legenda
    lx, ly = M + 10, 248
    fig._base.add_patch(Circle((lx, ly - 4), 9, fc="white", ec="#8A8A8A", lw=3, zorder=6))
    texto(fig, lx + 16, ly, "até 2016 (desde 1988)", 17, cor=TEXTO_2, va="center_baseline")
    fig._base.add_patch(Circle((lx + 250, ly - 4), 10, fc=TEXTO, ec="white", lw=2, zorder=6))
    texto(fig, lx + 266, ly, "a partir de 2017", 17, peso="bold", va="center_baseline")
    return salvar(fig, "19_vagas_x_titulos.png")


# ------------------------------------------------------------------ 20, 21, 22: o Brasil sempre tem mais um
CAMINHOS = [  # finalistas argentinos desde 2017: brasileiros eliminados, adversário da final, resultado
    (2017, "Lanús", [], "Grêmio", "vice"),
    (2018, "Boca", ["Cruzeiro", "Palmeiras"], "River", "vice"),
    (2018, "River", ["Grêmio"], "Boca", "campeão"),
    (2019, "River", ["Cruzeiro"], "Flamengo", "vice"),
    (2023, "Boca", ["Palmeiras"], "Fluminense", "vice"),
    (2026, "Estudiantes", ["Corinthians", "Flamengo"], "Palmeiras", "vice"),
]


ELIM_DEPOIS = [  # argentino, brasileiros eliminados (fase), quem o eliminou depois (fase)
    (2019, "River", [("Cruzeiro", "oitavas")], ("Flamengo", "final")),
    (2020, "Boca", [("Internacional", "oitavas")], ("Santos", "semi")),
    (2020, "River", [("Athletico", "oitavas")], ("Palmeiras", "semi")),
    (2022, "Estudiantes", [("Fortaleza", "oitavas")], ("Athletico", "quartas")),
    (2023, "Boca", [("Palmeiras", "semi")], ("Fluminense", "final")),
    (2026, "Estudiantes", [("Corinthians", "quartas"), ("Flamengo", "semi")], ("Palmeiras", "final")),
]


def a20():
    fig = novo()
    moldura(fig, [("O argentino elimina um brasileiro. ", TEXTO), ("Aí aparece outro", ROXO)],
            "Argentinos que eliminaram brasileiros desde 2019 e caíram para outro brasileiro",
            notas=["Desde 2019, 10 argentinos eliminaram brasileiros: 6 caíram depois para outro brasileiro.",
                   "Nenhum deles foi campeão. O último argentino campeão, o River de 2018, eliminou o Grêmio."],
            fonte="Fonte: Conmebol; Wikipedia e RSSSF, edição por edição.")
    texto(fig, M + 330, 262, "eliminou", 17, peso="bold", cor=TEXTO_2)
    texto(fig, M + 820, 262, "caiu para", 17, peso="bold", cor=TEXTO_2)
    for i, (a, arg, elim, (alg, fase)) in enumerate(ELIM_DEPOIS):
        y = 326 + i * 92
        caixa(fig, M - 10, y - 40, W - M + 10, y + 40, cor="#F1EAF7" if a == 2026 else FUNDO_SUTIL, raio=10, z=0)
        texto(fig, M + 10, y, str(a), 26, peso="bold", va="center_baseline", cor=AZUL_AR)
        imagem(fig, arg, M + 120, y, 52, maxw=52)
        texto(fig, M + 156, y, arg, 21, peso="bold", va="center_baseline")
        x = M + 350
        for c, f in elim:
            imagem(fig, c, x, y - 6, 46, maxw=46, alpha=0.45)
            linha(fig, [x - 22, x + 22], [y + 16, y - 28], cor=AZUL_AR, lw=4, z=8)
            texto(fig, x, y + 32, f, 13, cor=TEXTO_2, ha="center", va="center_baseline")
            x += 80
        fig._base.annotate("", xy=(M + 790, y - 6), xytext=(M + 690, y - 6),
                           arrowprops=dict(arrowstyle="-|>,head_width=0.5,head_length=0.8", color=VERDE_ESCURO, lw=3), zorder=6)
        imagem(fig, alg, M + 840, y, 56, maxw=56)
        texto(fig, M + 880, y, alg, 22, peso="bold", va="center_baseline")
        pill(fig, W - M - 80, y, fase, VERDE_ESCURO, px=17, w=130)
    return salvar(fig, "20_argentino_elimina_um_aparece_outro.png")


def a21():
    fig = novo()
    moldura(fig, [("Na semi, a Argentina compete. ", TEXTO), ("Na final, 4 x 0", ROXO)],
            "Mata-matas entre clubes do Brasil e da Argentina nas semifinais e finais da Libertadores",
            notas=["Antes de 2017, o argentino perdia a semifinal para o brasileiro (1 x 5) e ganhava a final (5 x 2). Inverteu."],
            fonte="Fonte: Wikipedia e RSSSF, edição por edição.")
    dados = [("Semifinais", (5, 1), (5, 4)), ("Finais", (2, 5), (4, 0))]
    gap = 40; cw = (W - 2 * M - gap) / 2
    for k, (fase, antes, depois) in enumerate(dados):
        x0 = M + k * (cw + gap); x1 = x0 + cw
        caixa(fig, x0, 262, x1, 880, cor=FUNDO_SUTIL)
        texto(fig, x0 + 32, 300, fase, 36, peso="bold")
        for j, (per, (b, a)) in enumerate((("1988 a 2016", antes), ("2017 a 2026", depois))):
            y = 470 + j * 220
            texto(fig, x0 + 32, y - 70, per, 22, peso="bold", cor=TEXTO_2)
            bandeira(fig, "BRA", x0 + 58, y, h=34)
            texto(fig, x0 + 100, y, str(b), 84, peso="bold", va="center_baseline", cor=VERDE_ESCURO if b > a else TEXTO)
            texto(fig, x0 + cw / 2, y, "x", 34, cor=TEXTO_2, ha="center", va="center_baseline")
            texto(fig, x1 - 100, y, str(a), 84, peso="bold", ha="right", va="center_baseline", cor="#2F80C9" if a > b else TEXTO)
            bandeira(fig, "ARG", x1 - 58, y, h=34)
            if j == 0:
                linha(fig, [x0 + 32, x1 - 32], [y + 75, y + 75], cor=LINHA, lw=2)
    return salvar(fig, "21_semi_e_final.png")


def a22():
    fig = novo()
    moldura_sem_logo(fig, [("Passou por dois brasileiros. ", TEXTO), ("O terceiro era o Palmeiras", ROXO)],
            "O caminho do Estudiantes na Libertadores 2026, contra clubes brasileiros",
            fonte="Fonte: Conmebol.", limite=W - 2 * M - 120)
    etapas = [("Quartas", "Corinthians", "eliminou", "1 x 1 em casa e 1 x 0 fora"), ("Semifinal", "Flamengo", "eliminou", "0 x 0, 0 x 0 e 3 x 2 nos pênaltis"),
              ("Final", "Palmeiras", "perdeu", "1 x 0 para o Palmeiras, no Centenário")]
    cw = (W - 2 * M - 2 * 30) / 3
    imagem(fig, "Estudiantes", W - M - 50, M + 50, 90, maxw=90)
    for k, (fase, c, res, det) in enumerate(etapas):
        x0 = M + k * (cw + 30); xm = x0 + cw / 2
        fim = res == "perdeu"
        caixa(fig, x0, 280, x0 + cw, 860, cor="#E8F8EC" if fim else FUNDO_SUTIL)
        texto(fig, xm, 320, fase, 30, peso="bold", ha="center")
        imagem(fig, c, xm, 520, 200, maxw=200, alpha=1 if fim else 0.4)
        if not fim:
            linha(fig, [xm - 90, xm + 90], [610, 430], cor="#2F80C9", lw=10, z=8)
        texto(fig, xm, 680, c, 30, peso="bold", ha="center")
        pill(fig, xm, 750, "campeão" if fim else "eliminado", VERDE_ESCURO if fim else "#2F80C9", px=19, w=200)
        texto(fig, xm, 810, det, 17, cor=TEXTO_2, ha="center")
    return salvar(fig, "22_estudiantes_tres_brasileiros.png")


# ------------------------------------------------------------------ 23, 24, 25 (29/11)
JC = _json.load(open(os.path.join(AQUI, "jogos_campeao.json"), encoding="utf-8"))
COR_PAIS = lambda p: COR.get(p, "#A6A6A6")
BLOCOS = [(1960, 1961, "1960–61"), (1962, 1987, "1962–87"), (1988, 1999, "1988–99"), (2000, 2016, "2000–16"), (2017, 2026, "2017–26")]
CLUBE_DE = {a: c for a, p, c, *_ in FINAIS}


def defendia(a):
    return a >= 1962 and CLUBE_DE[a] == CLUBE_DE[a - 1]


def a23():
    fig = novo()
    moldura(fig, [("Defender o título já custou ", TEXTO), ("só 4 jogos", ROXO)],
            "Jogos do campeão em cada edição da Libertadores, 1960 a 2026",
            notas=["Até 1987, quem defendia a taça entrava direto na semifinal; até 1999, nas oitavas.",
                   "Linha tracejada: média do período. Inclui preliminares e desempates."],
            fonte="Fonte: oGol, jogos de cada campeão na edição do título; regulamentos: Conmebol.")
    b = fig._base
    x0, x1, yb, yt = M + 40, W - M, 800, 330
    n = 67; cw = (x1 - x0) / n
    X = lambda a: x0 + (a - 1960) * cw
    Y = lambda v: yb - v * (yb - yt) / 21
    for k, (a0, a1, rot) in enumerate(BLOCOS):
        L = [JC[str(a)][0] for a in range(a0, a1 + 1)]; med = sum(L) / len(L)
        if k % 2:
            caixa(fig, X(a0), yt - 56, X(a1 + 1), yb, cor=FUNDO_SUTIL, raio=0, z=0)
        b.plot([X(a0) + 2, X(a1 + 1) - 2], [Y(med), Y(med)], color=ROXO, lw=2.5, ls=(0, (5, 3)), zorder=6)
        if k:
            texto(fig, (X(a0) + X(a1 + 1)) / 2, yt - 40, rot, 18, peso="bold", cor=ROXO, ha="center")
            texto(fig, (X(a0) + X(a1 + 1)) / 2, yt - 16, f"média {med:.1f}".replace(".", ","), 17, cor=ROXO, ha="center")
    for v in (0, 5, 10, 15, 20):
        linha(fig, [x0, x1], [Y(v), Y(v)], cor=LINHA, lw=1, z=0.5)
        texto(fig, x0 - 12, Y(v), str(v), 17, cor=TEXTO_2, ha="right", va="center_baseline")
    for a in range(1960, 2027):
        v = JC[str(a)][0]; p = CAMPEAO[a]; c = COR_PAIS(p)
        if defendia(a):
            b.add_patch(Rectangle((X(a) + cw * .14, Y(v)), cw * .72, Y(0) - Y(v), fc="white", ec=c, lw=2.2, zorder=4))
        else:
            b.add_patch(Rectangle((X(a) + cw * .14, Y(v)), cw * .72, Y(0) - Y(v), fc=c, ec="none", zorder=4))
    for a in (1960, 1970, 1980, 1990, 2000, 2010, 2020):
        texto(fig, X(a) + cw / 2, yb + 14, str(a), 17, cor=TEXTO_2, ha="center")
    # destaques
    t = texto(fig, X(1967) + cw / 2, Y(20) - 8, "Racing 1967: 20", 17, peso="bold", ha="center", va="bottom"); t.set_zorder(9)
    b.plot([X(1970), X(1970)], [Y(15.2), Y(4) - 6], color=TEXTO, lw=1.5, zorder=8)
    t = texto(fig, X(1970) - 6, Y(15.4), "Estudiantes 1969 e 1970: 4", 16, peso="bold", ha="left", va="bottom")
    t.set_bbox(dict(fc="white", ec="none", pad=1)); t.set_zorder(9)
    # legenda
    lx = M + 10
    for k, p in enumerate(("BRA", "ARG", "URU", "OUT")):
        caixa(fig, lx + k * 150, 862, lx + k * 150 + 20, 882, cor=COR_PAIS(p), raio=3)
        texto(fig, lx + k * 150 + 28, 872, NOME.get(p, "outros"), 17, va="center_baseline")
    lx2 = lx + 4 * 150 + 10
    for k, p in enumerate(("BRA", "ARG")):
        b.add_patch(Rectangle((lx2 + k * 28, 862), 20, 20, fc="white", ec=COR[p], lw=2.2, zorder=4))
    texto(fig, lx2 + 64, 872, "defendia o título (contorno na cor do país)", 17, va="center_baseline")
    return salvar(fig, "23_jogos_do_campeao.png")


def a24():
    fig = novo()
    moldura(fig, [("Direto na semifinal, o campeão repetiu ", TEXTO), ("8 vezes em 26", ROXO)],
            "Títulos de quem defendia a taça, pela regra de entrada do campeão anterior",
            notas=["7 dos 8 do primeiro período foram argentinos: Independiente (4), Estudiantes (2) e Boca (1).",
                   "Antes de 1962, o campeão não tinha vaga garantida na edição seguinte."],
            fonte="Fonte: Conmebol; jogos: oGol; regra de entrada: Wikipedia (Copa Libertadores records and statistics).")
    cols = [((1962, 1987), "1962 a 1987", "campeão entra direto\nna semifinal"),
            ((1988, 1999), "1988 a 1999", "campeão entra\nnas oitavas"),
            ((2000, 2026), "2000 a 2026", "campeão joga desde\na fase de grupos")]
    gap = 24; cw = (W - 2 * M - 2 * gap) / 3
    for k, ((a0, a1), rot, desc) in enumerate(cols):
        x0 = M + k * (cw + gap); x1 = x0 + cw
        anos = list(range(a0, a1 + 1)); dd = [a for a in anos if defendia(a)]
        caixa(fig, x0, 262, x1, 880, cor="#F1EAF7" if k == 0 else FUNDO_SUTIL)
        texto(fig, x0 + 26, 288, rot, 28, peso="bold")
        texto(fig, x0 + 26, 330, desc, 20, cor=TEXTO_2, linespacing=1.25)
        texto(fig, x0 + 26, 400, f"{len(dd)}", 110, peso="bold", cor=ROXO if k == 0 else TEXTO)
        texto(fig, x0 + 26 + (80 if len(dd) < 10 else 140), 470, f"de {len(anos)}", 34, peso="bold", cor=TEXTO_2)
        pct = round(100 * len(dd) / len(anos))
        texto(fig, x0 + 26, 540, f"{pct}% das edições", 20, cor=TEXTO_2)
        for j, a in enumerate(dd):
            r, c = divmod(j, 2)
            xx = x0 + 26 + c * (cw - 52) / 2; yy = 600 + r * 62
            imagem(fig, CLUBE_DE[a], xx + 22, yy + 22, 44, maxw=44)
            texto(fig, xx + 54, yy + 8, str(a), 20, peso="bold")
            texto(fig, xx + 54, yy + 32, f"{JC[str(a)][0]} jogos", 16, cor=TEXTO_2)
    return salvar(fig, "24_campeao_defendendo.png")


def a25():
    fig = novo()
    moldura(fig, [("O maior carrasco é argentino: ", TEXTO), ("Boca, 18", ROXO)],
            "Quem mais eliminou o rival em mata-matas Brasil x Argentina, 1960 a 2026",
            notas=NOTA_MM, fonte=FONTE_MM)
    import collections
    ar = collections.Counter(m[3] for m in MM if m[4] == "AR").most_common(6)
    br = collections.Counter(m[2] for m in MM if m[4] == "BR").most_common(6)
    gap = 40; cw = (W - 2 * M - gap) / 2
    for k, (p, L, tit) in enumerate((("ARG", ar, "Argentinos que mais eliminaram brasileiros"), ("BRA", br, "Brasileiros que mais eliminaram argentinos"))):
        x0 = M + k * (cw + gap)
        bandeira(fig, p, x0 + 20, 300, h=24)
        texto(fig, x0 + 48, 300, tit, 21, peso="bold", va="center_baseline")
        for i, (cl, v) in enumerate(L):
            y = 370 + i * 80
            imagem(fig, cl, x0 + 24, y, 46, maxw=46)
            texto(fig, x0 + 58, y, cl, 21, peso="bold", va="center_baseline")
            xb = x0 + 250; larg = (cw - 330) * v / 18
            caixa(fig, xb, y - 18, xb + larg, y + 18, cor=COR[p] if i == 0 or v == L[0][1] else "#BDBDBD", raio=6, z=2)
            texto(fig, xb + larg + 12, y, str(v), 28, peso="bold", cor=COR[p], va="center_baseline")
    return salvar(fig, "25_carrascos.png")


# ------------------------------------------------------------------ 26 a 29: "não é o Brasil, é Flamengo e Palmeiras"
SEMIS = {  # campeão, vice, eliminado pelo campeão, eliminado pelo vice
    2019: ["Flamengo", "River", "Grêmio", "Boca"], 2020: ["Palmeiras", "Santos", "River", "Boca"],
    2021: ["Palmeiras", "Flamengo", "Atlético-MG", "Barcelona"], 2022: ["Flamengo", "Athletico", "Vélez", "Palmeiras"],
    2023: ["Fluminense", "Boca", "Internacional", "Palmeiras"], 2024: ["Botafogo", "Atlético-MG", "Peñarol", "River"],
    2025: ["Flamengo", "Palmeiras", "Racing", "LDU"], 2026: ["Palmeiras", "Estudiantes", "Fluminense", "Flamengo"]}
PAIS_CL = {"River": "ARG", "Boca": "ARG", "Vélez": "ARG", "Racing": "ARG", "Estudiantes": "ARG", "Barcelona": "ECU", "LDU": "ECU", "Peñarol": "URU"}
FPS = {"Flamengo", "Palmeiras"}
GRUPO_COR = {"FP": ("#EDE3F6", ROXO), "BR": ("#E3F5E9", VERDE_ESCURO), "ARG": ("#E3EEF9", AZUL_AR), "OUT": (FUNDO_SUTIL, "#8A8A8A")}


def grupo(c):
    return "FP" if c in FPS else PAIS_CL.get(c, "BRA") if PAIS_CL.get(c) == "ARG" else ("OUT" if c in PAIS_CL else "BR")


def a26():
    fig = novo()
    moldura(fig, [("Semifinais desde 2019: ", TEXTO), ("11 de Flamengo e Palmeiras", ROXO)],
            "As 32 vagas nas semifinais da Libertadores de 2019 a 2026",
            notas=["Em setembro de 2025, eram 17 brasileiros em 28 vagas, 9 deles Flamengo e Palmeiras.",
                   "Os outros 9 brasileiros são de 7 clubes; nenhum foi mais de duas vezes."],
            fonte="Fonte: Conmebol.")
    x0, y0, cw, ch, gx = M + 110, 300, 140, 132, 8
    xg = M + 150
    for k, rot in enumerate(("campeão", "vice", "caiu para\no campeão", "caiu para\no vice")):
        texto(fig, M, 300 + k * 128 + 58, rot, 17, peso="bold", cor=TEXTO_2, va="center_baseline", linespacing=1.1)
    for j, (a, L) in enumerate(SEMIS.items()):
        x = xg + j * ((W - M - xg) / 8)
        bw = (W - M - xg) / 8 - 8
        texto(fig, x + bw / 2, 270, str(a), 24, peso="bold", ha="center", va="center_baseline")
        camp = CLUBE_DE[a]
        for k, c in enumerate(L):
            y = 300 + k * 128
            fundo, cor = GRUPO_COR[grupo(c)]
            fp_ = c in FPS
            caixa(fig, x, y, x + bw, y + 116, cor="#DCC9EE" if fp_ else fundo, raio=10, z=1,
                  borda=ROXO if fp_ else None, lw=3 if fp_ else 0)
            imagem(fig, c, x + bw / 2, y + 50, 58, maxw=62)
            texto(fig, x + bw / 2, y + 98, c, 14, peso="bold", cor=cor, ha="center", va="center_baseline")
    tot = [("FP", "Flamengo e Palmeiras", 11), ("BR", "outros brasileiros", 9), ("ARG", "argentinos", 9), ("OUT", "outros", 3)]
    x = M
    for g, rot, n in tot:
        fundo, cor = GRUPO_COR[g]
        caixa(fig, x, 830, x + 26, 856, cor=cor, raio=5)
        t = texto(fig, x + 36, 843, f"{n} {rot}", 21, peso="bold", cor=cor, va="center_baseline")
        x += 36 + largura(fig, t) + 34
    return salvar(fig, "26_semifinais_desde_2019.png")


def a27():
    fig = novo()
    moldura(fig, [("Sem Flamengo e Palmeiras, ", TEXTO), ("Argentina 25 x 20", ROXO)],
            "Títulos acumulados, com e sem os de Flamengo e Palmeiras desde 2019",
            notas=["Brasil sem Fla e Pal: tira os 6 títulos da dupla desde 2019 (sobram Fluminense 2023 e Botafogo 2024).",
                   "Tirando todos os títulos da dupla (inclui Flamengo 1981 e Palmeiras 1999): 18 x 25."],
            fonte=FONTE)
    b = fig._base
    x0, x1, y0, y1 = 170, 1080, 300, 840
    X = lambda a: x0 + (a - 2000) * (x1 - x0) / 27
    Y = lambda n: y1 - (n - 10) * (y1 - y0) / 17
    for n in range(10, 28, 5):
        linha(fig, [x0, x1], [Y(n), Y(n)], cor=LINHA, lw=1, z=0.5)
        texto(fig, x0 - 14, Y(n), str(n), 19, cor=TEXTO_2, ha="right", va="center_baseline")
    for a in (2000, 2005, 2010, 2015, 2019, 2026):
        texto(fig, X(a + .5), y1 + 14, str(a), 19, cor=TEXTO_2, ha="center")
    caixa(fig, X(2019), y0 - 10, X(2027), y1, cor="#F1EAF7", raio=0, z=0)
    ac = dict(acumulado())
    def serie(f):
        xs, ys = [X(2000)], [Y(f(1999))]
        for a in range(2000, 2027):
            xs += [X(a), X(a)]; ys += [ys[-1], Y(f(a))]
        xs.append(X(2027)); ys.append(ys[-1]); return xs, ys
    sem = lambda a: ac[a]["BRA"] - sum(1 for y in range(2019, a + 1) if CLUBE_DE[y] in FPS)
    for f, cor, lw, ls, z in ((lambda a: ac[a]["ARG"], AZUL_AR, 5, "-", 4), (lambda a: ac[a]["BRA"], VERDE_ESCURO, 6, "-", 5),
                              (sem, VERDE_ESCURO, 4, (0, (2, 2)), 6)):
        xs, ys = serie(f)
        b.plot(xs, ys, color=cor, lw=lw, ls=ls, zorder=z, solid_joinstyle="miter")
    for rot, n, cor, dy in (("Brasil", 26, VERDE_ESCURO, -16), ("Argentina", 25, AZUL_AR, 18), ("Brasil sem\nFla e Pal", 20, VERDE_ESCURO, 0)):
        texto(fig, x1 + 22, Y(n) + dy, f"{n}", 34, peso="bold", cor=cor, va="center_baseline")
        texto(fig, x1 + 80, Y(n) + dy, rot, 19, peso="bold", cor=cor, va="center_baseline", linespacing=1.1)
    texto(fig, X(2019) + 10, y0 + 4, "desde 2019", 18, peso="bold", cor=ROXO)
    return salvar(fig, "27_sem_flamengo_e_palmeiras.png")


def a28():
    fig = novo()
    moldura(fig, [("Contra argentino, ", TEXTO), ("o resto do Brasil também passa", ROXO)],
            "Mata-matas contra argentinos desde 2019: classificações x eliminações",
            notas=["Outros em semi e final: Santos x Boca (2020), Fluminense x Boca (final de 2023) e Atlético-MG x River (2024).",
                   "As 8 eliminações dos outros foram em preliminar, oitavas e quartas. Inclui a final de 2019."],
            fonte=FONTE_MM)
    linhas = [("Todos os mata-matas", (9, 3), (15, 8)), ("Só semifinal e final", (5, 2), (3, 0))]
    gap = 40; cw = (W - 2 * M - gap) / 2
    for k, (rot, fp, ou) in enumerate(linhas):
        x0 = M + k * (cw + gap); x1 = x0 + cw
        caixa(fig, x0, 270, x1, 860, cor=FUNDO_SUTIL)
        texto(fig, x0 + 28, 296, rot, 28, peso="bold")
        for j, (nome, (v, d), cor, escs) in enumerate((("Flamengo e Palmeiras", fp, ROXO, ["Flamengo", "Palmeiras"]),
                                                       ("Outros brasileiros", ou, VERDE_ESCURO, []))):
            y = 400 + j * 230
            xx = x0 + 28
            for e in escs:
                imagem(fig, e, xx + 22, y + 6, 44, maxw=44); xx += 52
            texto(fig, xx + (6 if escs else 0), y + 6, nome, 22, peso="bold", cor=cor, va="center_baseline")
            texto(fig, x0 + 28, y + 50, f"{v} x {d}", 84, peso="bold", cor=cor)
            texto(fig, x0 + 28, y + 160, f"passou {v}, caiu {d} · {round(100 * v / (v + d))}%", 20, cor=TEXTO_2)
    return salvar(fig, "28_resto_do_brasil_tambem_passa.png")


def a29():
    fig = novo()
    moldura(fig, [("A Argentina também teve sua dupla: ", TEXTO), ("9 em 12", ROXO)],
            "Independiente e Estudiantes (1964–75) x Flamengo e Palmeiras (2019–26)",
            notas=["Direto na semi: defendia o título e entrou na semifinal (regra de 1962 a 1987).",
                   "Foram 6 dos 9 títulos da dupla argentina. A brasileira começou na fase de grupos em todas as edições."],
            fonte="Fonte: Conmebol; regra de entrada: Wikipedia (Copa Libertadores records and statistics).")
    def faixa2(y, anos, dupla, rot, n_txt, cor_dupla):
        texto(fig, M, y - 46, rot, 28, peso="bold", va="center_baseline")
        texto(fig, W - M, y - 46, n_txt, 36, peso="bold", cor=cor_dupla, ha="right", va="center_baseline")
        bw, gap = 92, 8
        for i, a in enumerate(anos):
            x = M + i * (bw + gap); c = CLUBE_DE[a]; ok = c in dupla
            caixa(fig, x, y, x + bw, y + 40, cor=cor_dupla if ok else FUNDO_SUTIL, raio=8, z=2)
            texto(fig, x + bw / 2, y + 21, str(a), 19, peso="bold", cor="white" if ok else TEXTO_2, ha="center", va="center_baseline")
            imagem(fig, c, x + bw / 2, y + 82, 54, maxw=56, alpha=1 if ok else .35)
            if defendia(a) and a <= 1987:
                texto(fig, x + bw / 2, y + 124, "direto\nna semi", 15, peso="bold", cor=AZUL_AR, ha="center", linespacing=1.05)
    faixa2(340, list(range(1964, 1976)), {"Independiente", "Estudiantes"}, "Independiente e Estudiantes, 1964–75", "9 de 12", AZUL_AR)
    faixa2(640, list(range(2019, 2027)), FPS, "Flamengo e Palmeiras, 2019–26", "6 de 8", ROXO)
    return salvar(fig, "29_a_dupla_argentina.png")


def a30():
    fig = novo()
    moldura(fig, [("O domínio não vem de 2010. ", TEXTO), ("Começou em 2019", ROXO)],
            "O Brasil inteiro antes e depois de 2019, e só Fla e Pal depois",
            notas=["Só Fla e Pal, de 2019 a 2026, superam o Brasil inteiro de 2010 a 2018 nos quatro números.",
                   "Mata-matas: classificações sobre o total de confrontos contra argentinos."],
            fonte="Fonte: Conmebol; Wikipedia e RSSSF, edição por edição.")
    linhas = [("Títulos", (5, 9), (8, 8), (6, 8)),
              ("Vagas em final", (5, 18), (13, 16), (8, 16)),
              ("Vagas em semifinal", (11, 36), (20, 32), (11, 32)),
              ("Mata-matas x argentinos", (11, 21), (24, 35), (9, 12))]
    cols = [(560, "Brasil 2010–18", TEXTO_2, None), (870, "Brasil 2019–26", VERDE_ESCURO, None), (1180, "Fla e Pal 2019–26", ROXO, True)]
    caixa(fig, 1180 - 150, 236, 1180 + 150, 880, cor="#F1EAF7", raio=14, z=0)
    for xc, rot, cor, fp in cols:
        if fp:
            imagem(fig, "Flamengo", xc - 110, 270, 34, maxw=34); imagem(fig, "Palmeiras", xc - 74, 270, 34, maxw=34)
            texto(fig, xc - 52, 270, "2019–26", 21, peso="bold", cor=cor, va="center_baseline")
        else:
            texto(fig, xc, 270, rot, 21, peso="bold", cor=cor, ha="center", va="center_baseline")
    for k, (rot, *vals) in enumerate(linhas):
        y = 380 + k * 140
        if k:
            linha(fig, [M, W - M], [y - 72, y - 72], cor=LINHA, lw=1.5, z=0.5)
        texto(fig, M, y - 4, rot, 25, peso="bold", va="center_baseline")
        for (xc, _, cor, _), (a, b) in zip(cols, vals):
            pct = a / b
            mm = rot.startswith("Mata")
            t = f"{a} x {b - a}" if mm else f"{a} de {b}"
            texto(fig, xc, y - 10, f"{round(100 * pct)}%", 44, peso="bold", cor=cor, ha="center", va="center_baseline")
            texto(fig, xc, y + 26, t, 17, cor=TEXTO_2, ha="center", va="center_baseline")
            caixa(fig, xc - 120, y + 42, xc + 120, y + 52, cor=LINHA, raio=5, z=1)
            caixa(fig, xc - 120, y + 42, xc - 120 + 240 * pct, y + 52, cor=cor, raio=5, z=2)
    return salvar(fig, "30_dominio_2010_x_2019.png")


def a31():
    fig = novo()
    moldura(fig, [("Argentino só tirou Fla e Pal ", TEXTO), ("nos pênaltis", ROXO)],
            "As 10 vezes em que Fla ou Pal ficaram sem a taça desde 2019",
            notas=["Inclui as finais perdidas (Flamengo 2021 e Palmeiras 2025, uma para a outra).",
                   "Racing 2020, Boca 2023 e Estudiantes 2026: empate na ida, empate na volta e pênaltis."],
            fonte="Fonte: Conmebol.")
    quedas = {"BRA": [], "ARG": [], "OUT": []}
    for cl, camp in CAMP_FP.items():
        for a, (fase, adv, det) in camp.items():
            if fase == "Campeão":
                continue
            g = "ARG" if PAIS_CL.get(adv) == "ARG" else ("OUT" if adv in ("Olimpia", "Peñarol") else "BRA")
            quedas[g].append((a, cl, adv, fase, det))
    cols = [("BRA", "Para brasileiros", VERDE_ESCURO), ("ARG", "Para argentinos", AZUL_AR), ("OUT", "Para outros", "#8A8A8A")]
    gap = 24; cw = (W - 2 * M - 2 * gap) / 3
    for k, (g, rot, cor) in enumerate(cols):
        x0 = M + k * (cw + gap); L = sorted(quedas[g])
        caixa(fig, x0, 262, x0 + cw, 880, cor="#E3EEF9" if g == "ARG" else FUNDO_SUTIL)
        texto(fig, x0 + 24, 300, str(len(L)), 64, peso="bold", cor=cor, va="center_baseline")
        texto(fig, x0 + 90, 296, rot, 22, peso="bold", va="center_baseline")
        for j, (a, cl, adv, fase, det) in enumerate(L):
            y = 390 + j * 96
            texto(fig, x0 + 24, y, str(a), 22, peso="bold", va="center_baseline")
            imagem(fig, cl, x0 + 112, y - 6, 40, maxw=40, alpha=.5)
            texto(fig, x0 + 146, y, "x", 16, cor=TEXTO_2, va="center_baseline")
            imagem(fig, adv, x0 + 186, y - 6, 48, maxw=50)
            texto(fig, x0 + 220, y - 6, fase.lower() if fase != "Vice" else "final", 16, cor=TEXTO_2, va="center_baseline")
            if det:
                pill(fig, x0 + 260, y + 26, det, AZUL_AR, px=14, w=100)
    return salvar(fig, "31_argentino_so_nos_penaltis.png")


if __name__ == "__main__":
    import sys
    fs = [globals()[f"a{n}"] for n in sys.argv[1:]] or [v for k, v in sorted(globals().items()) if k[:1] == "a" and k[1:].isdigit()]
    for f in fs:
        print(f())
    from estilo import FALTANDO
    if FALTANDO:
        print("ESCUDOS FALTANDO:", sorted(FALTANDO))
