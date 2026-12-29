"""Hojas para los lectores tercero (signos) y cuarto (marcas) de la carta 2. Reglas: analisis/protocolo_segunda_lectura_carta2.md.
  python3 -I analisis/juicios_carta2.py . SALIDA
Signos: cada desacuerdo entre A (v2) y B, y doce controles en que coinciden y la otra opción es falsa. Marcas: todos los grupos en que A o B anotan
una marca, y catorce en que ninguna la anota. Orden de preguntas y opciones, sorteado. Claves en resultados/juicio_{ciego,marcas}_carta2_clave.tsv.
Los renglones van con el nombre de la copia B; «sitio» es el puesto en la alineación de analisis/comparar_lectores_carta2.py (renglón de A, puesto).
Las posiciones (píxeles del renglón ampliado 4 veces) están puestas a ojo sobre los recortes."""
import importlib.util, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R, S = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
sys.argv = [sys.argv[0], str(R), str(S / "_")]
s = importlib.util.spec_from_file_location("rec", R / "analisis/recortar_carta2_lectorB.py"); rec = importlib.util.module_from_spec(s); s.loader.exec_module(rec)
G = "G (signo bajo con lazo y cola, parecido a «fi»)"
# renglón (B), sitio (A), x0, x1, lectura A, lectura B (en los controles, la coincidente y la falsa), clase
SIG = [("r01", "r01:11", 1955, 2055, "mi", "ni", "d"), ("r03", "r03:6", 885, 1040, "27", "21", "d"), ("r03", "r03:9", 1335, 1400, "17", "15", "d"),
       ("r08", "r07:5", 895, 990, "mi", "ni", "d"), ("r08", "r07:15", 2885, 3065, "C y detrás 22, cortado por el borde", "C y detrás 220, cortado por el borde", "d"),
       ("r09", "r08:5", 795, 980, "fel", "fol", "d"), ("r09", "r08:14", 2270, 2375, "mi", "ni", "d"), ("r10", "r09:10", 1680, 1790, "mi", "ni", "d"),
       ("r15", "r14:1", 250, 385, "54", "59", "d"), ("r15", "r14:4", 768, 928, "bu", "bru (la r, pequeña y cruzada)", "d"),
       ("r15", "r14:13", 2455, 2600, "lt (letras)", "14 (cifras)", "d"), ("r16", "r15:6", 1050, 1140, "71", "75", "d"), ("r16", "r15:15", 2668, 2770, "mi", "ni", "d"),
       ("r18", "r17:3", 635, 800, "bu", "bru (la r, pequeña y cruzada)", "d"), ("r19", "r18:15", 2975, 3070, "un 1", "el principio de un 5 cortado por el borde", "d"),
       ("r21", "r20:6", 1145, 1375, "mel", "mol", "d"), ("r22", "r21:7", 1465, 1705, "hin", "fun", "d"), ("p01", "p01:12", 2455, 2555, "mi", "ni", "d"),
       ("v01", "v01:8", 1520, 1640, "28", "27", "d"), ("v01", "v01:15", 2710, 2755, "nada: una mancha o el pliegue", "el principio de otro grupo cortado, quizá un 3", "d"),
       ("v02", "v02:15", 2680, 2725, "nada: una mancha o el pliegue", "el principio de otro grupo cortado, quizá un 2", "d"), ("v03", "v03:0", 170, 345, G, "ji (la misma j de «je»)", "d"),
       ("v04", "v04:6", 1135, 1310, "136", "156", "d"), ("v04", "v04:10", 2008, 2140, "60", "bo", "d"),
       ("v06", "v06:11", 2005, 2310, "holt (cuatro letras)", "hol, con un rasgo en forma de T con lazo encima o detrás", "d"), ("v06", "v06:12", 2390, 2555, "bo", "ho", "d"),
       ("v06", "v06:13", 2610, 2690, "p", "po", "d"),
       ("r02", "-", 1865, 1985, "ba", "bo", "c"), ("r04", "-", 1535, 1675, "clo", "cle", "c"), ("r07", "-", 2740, 2845, "jo", "ja", "c"), ("r10", "-", 1035, 1240, "fel", "fol", "c"),
       ("r12", "-", 2800, 2975, "clu", "cla", "c"), ("r13", "-", 965, 1080, "bo", "60", "c"), ("r14", "-", 2445, 2645, "fle", "fla", "c"), ("r16", "-", 500, 640, "cle", "clo", "c"),
       ("r18", "-", 1665, 1835, "fol", "fel", "c"), ("r21", "-", 2645, 2740, "ni", "mi", "c"), ("v02", "-", 915, 1110, "xol", "xal", "c"), ("r19", "-", 2110, 2320, "mel", "mol", "c")]
# renglón (B), x0, x1, grupo, número de orden del grupo en el renglón, marca en A, marca en B
MAR = [("e02", 435, 640, "pan", 0, "-", "."), ("r02", 223, 330, "30", 0, "~", "~"), ("r02", 2505, 2620, "28", 0, "-", "."), ("r03", 2615, 2725, "yi", 0, "-", "~"),
       ("r04", 275, 352, "S", 0, ":", ":"), ("r04", 2722, 2815, "15", 1, ":", ":"), ("r06", 1527, 1660, "32", 0, ":", ":"), ("r06", 2787, 2877, "35", 2, "-", "~"),
       ("r08", 45, 165, "G", 0, "-", ":"), ("r08", 447, 558, "30", 0, "~", "~"), ("r08", 1957, 2155, "pan", 0, "-", "~"), ("r08", 2217, 2277, "C", 0, "_", "_"),
       ("r08", 2357, 2560, "220", 0, "_", "_."), ("r10", 2590, 2690, "e", 0, "-", "~"), ("r11", 1710, 1797, "S", 0, ":", ":"), ("r13", 1540, 1715, "mil", 0, "-", "~"),
       ("r15", 1988, 2110, "yi", 0, "-", "~"), ("r16", 2542, 2635, "75", 1, "-", ":"), ("r20", 75, 235, "cle", 0, "-", "."), ("r20", 1706, 1826, "40", 0, "-", "~"),
       ("p01", 3180, 3380, "230", 0, "-", "."), ("v03", 1362, 1480, "73", 0, "-", ":"), ("v06", 2005, 2310, "hol", 0, "-", "~"),
       ("r01", 1680, 1805, "48", 0, "-", "-"), ("r01", 2255, 2430, "255", 0, "-", "-"), ("r02", 877, 990, "76", 0, "-", "-"), ("r03", 1638, 1745, "18", 0, "-", "-"),
       ("r06", 825, 953, "20", 0, "-", "-"), ("r07", 1691, 1893, "254", 0, "-", "-"), ("r09", 1362, 1480, "37", 1, "-", "-"), ("r12", 947, 1110, "255", 0, "-", "-"),
       ("r14", 1713, 1893, "gul", 0, "-", "-"), ("r16", 851, 968, "28", 1, "-", "-"), ("r19", 1953, 2064, "49", 0, "-", "-"), ("r21", 1728, 1830, "26", 0, "-", "-"),
       ("v01", 1983, 2102, "85", 0, "-", "-"), ("v04", 968, 1080, "28", 1, "-", "-")]
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34)


def ficha(r, x0, x1, q, mar, e, ancho):
    im = rec.franja(*rec.L[r], h=84, sube=54); z0, z1 = max(0, x0 - mar), min(im.width, x1 + mar); h = round(im.height * e)
    t = im.crop((z0, 0, z1, im.height)).resize((round((z1 - z0) * e), h), Image.LANCZOS)
    f = Image.new("RGB", (ancho, h + 60), "white"); f.paste(t, (110, 0)); g = ImageDraw.Draw(f); g.text((8, h // 2 - 20), q, font=F, fill="red")
    g.line([(110 + (x0 - z0) * e, h + 20), (110 + (x1 - z0) * e, h + 20)], fill="red", width=10); return f


def hojas(filas, d, pre):
    d.mkdir(parents=True, exist_ok=True)
    for k in range(0, len(filas), 4):
        g = filas[k:k + 4]; h = Image.new("RGB", (g[0].width, sum(f.height for f in g)), "white"); y = 0
        for f in g: h.paste(f, (0, y)); y += f.height
        h.save(d / f"{pre}_{k // 4 + 1:02d}.png")


rng = random.Random(20290066); o = list(range(len(SIG))); rng.shuffle(o); txt, cla, fil = [], ["pregunta\trenglon\tsitio\tx0\tx1\tclase\topcion_a\topcion_b\ta_es"], []
for n, i in enumerate(o, 1):
    r, si, x0, x1, a, b, c = SIG[i]; giro = rng.random() < .5; oa, ob = (b, a) if giro else (a, b); fil.append(ficha(r, x0, x1, f"q{n:02d}", 230, 1.3, 1250))
    txt.append(f"q{n:02d}: a) {oa}   b) {ob}"); cla.append(f"q{n:02d}\t{r}\t{si}\t{x0}\t{x1}\t{c}\t{oa}\t{ob}\t{'B' if giro else 'A'}")
hojas(fil, S / "signos", "hoja"); (S / "signos/preguntas.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
(R / "resultados/juicio_ciego_carta2_clave.tsv").write_text("\n".join(cla) + "\n", encoding="utf-8")
rng = random.Random(20290067); o = list(range(len(MAR))); rng.shuffle(o); cla, fil = ["pregunta\trenglon\tx0\tx1\tgrupo\torden\tA\tB"], []
for n, i in enumerate(o, 1):
    r, x0, x1, gr, k, a, b = MAR[i]; fil.append(ficha(r, x0, x1, f"m{n:02d}", 150, 1.5, 1100)); cla.append(f"m{n:02d}\t{r}\t{x0}\t{x1}\t{gr}\t{k}\t{a}\t{b}")
hojas(fil, S / "marcas", "marcas"); (R / "resultados/juicio_marcas_carta2_clave.tsv").write_text("\n".join(cla) + "\n", encoding="utf-8")
print(len(SIG), "signos;", len(MAR), "marcas")
