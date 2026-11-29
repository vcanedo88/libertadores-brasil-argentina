"""Gera a página interativa Brasil x Argentina na Libertadores (arquivo único, escudos embutidos)."""
import base64, io, json, os
from PIL import Image
from dados import FINAIS
from matamatas import MM

AQUI = os.path.dirname(os.path.abspath(__file__))


def b64png(path, h=64):
    im = Image.open(path).convert("RGBA")
    bb = im.getbbox()
    if bb: im = im.crop(bb)
    w = max(1, round(im.width * h / im.height))
    im = im.resize((w, h), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


esc = {}
for f in sorted(os.listdir(os.path.join(AQUI, "esc"))):
    if f.endswith(".png") and f not in ("Abel.png", "Libertadores.png"):
        esc[f[:-4]] = b64png(os.path.join(AQUI, "esc", f))
marca = b64png(os.path.join(AQUI, "site", "c.png"), 80)
lib_p = os.path.join(AQUI, "site", "libertadores.png")
liberta = b64png(lib_p, 120) if os.path.exists(lib_p) else ""

D = {
    "finais": [list(x) for x in FINAIS],
    "mm": [list(x) for x in MM],
    "esc": esc,
    "marca": marca,
    "liberta": liberta,
    "vagas": json.load(open(os.path.join(AQUI, "vagas.json"), encoding="utf-8")),
    "jogos": json.load(open(os.path.join(AQUI, "jogos_br_ar.json"), encoding="utf-8")),
    "jc": json.load(open(os.path.join(AQUI, "jogos_campeao.json"), encoding="utf-8")),
    "tecnicos": [["Carlos Bianchi", "ARG", [[1994, "Vélez"], [2000, "Boca"], [2001, "Boca"], [2003, "Boca"]]],
                 ["Osvaldo Zubeldía", "ARG", [[1968, "Estudiantes"], [1969, "Estudiantes"], [1970, "Estudiantes"]]],
                 ["Abel Ferreira", "POR", [[2020, "Palmeiras"], [2021, "Palmeiras"], [2026, "Palmeiras"]]]],
    "abel": [[2020, "Campeão", "Santos", "final no Maracanã"], [2021, "Campeão", "Flamengo", "final em Montevidéu"],
             [2022, "Semifinal", "Athletico", "eliminado"], [2023, "Semifinal", "Boca", "eliminado nos pênaltis"],
             [2024, "Oitavas", "Botafogo", "eliminado"], [2025, "Vice", "Flamengo", "final em Lima"],
             [2026, "Campeão", "Estudiantes", "final em Montevidéu"]],
}

html = open(os.path.join(AQUI, "template_dyn.html"), encoding="utf-8").read()
html = html.replace("__DATA__", json.dumps(D, ensure_ascii=False).replace("</", "<\\/"))
os.makedirs(os.path.join(AQUI, "site_dyn"), exist_ok=True)
open(os.path.join(AQUI, "site_dyn", "index.html"), "w", encoding="utf-8").write(html)
print(len(html) // 1024, "KB;", len(esc), "escudos")
