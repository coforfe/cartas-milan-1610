"""Segunda ronda para el tercer lector de la carta 1: solo las marcas (rasgo encima, dos puntos, punto, subrayado). Pregunta abierta: qué marca
lleva el grupo señalado, si lleva alguna. Entran todos los grupos en que A o B anotan marca y catorce en que ninguno la anota (controles).
  python3 -I analisis/juicio_marcas_carta1.py . SALIDA   -> SALIDA/marcas_NN.png; clave en resultados/juicio_marcas_carta1_clave.tsv"""
import importlib.util, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R, S = Path(sys.argv[1]).resolve(), Path(sys.argv[2]); S.mkdir(parents=True, exist_ok=True)
SEED = 20290064
# renglón, x0, x1, grupo, marca en A, marca en B («-» = ninguna)
P = [("r01", 20, 130, "30", "-", "~"), ("r01", 420, 550, "20", "-", "~"), ("r01", 1020, 1250, "230", "-", "-"), ("r01", 3483, 3573, "S", ":", ":"),
     ("r02", 236, 330, "35", "-", "."), ("r02", 570, 660, "57", "-", "-"), ("r02", 880, 990, "28", "-", ":"), ("r02", 2357, 2470, "33", "-", "."),
     ("r02", 2717, 2827, "47", "-", "-"), ("r02", 2877, 2987, "15", "-", "~"), ("r03", 30, 190, "30", "-", "~"), ("r03", 570, 690, "52", "-", "-"),
     ("r08", 1909, 2019, "76", "-", "-"), ("r08", 2239, 2349, "12", "-", ":"), ("r12", 60, 210, "68", ":", ":"), ("r12", 690, 810, "69", "-", "."),
     ("r13", 50, 160, "51", "-", "."), ("r13", 410, 530, "ba", "-", "-"), ("r13", 600, 730, "68", ":", ":"), ("r14", 40, 240, "20", "~", "~"),
     ("r14", 310, 420, "35", "-", "-"), ("r15", 270, 430, "26", "-", "-"), ("r15", 1513, 1593, "15", "-", "~"), ("r15", 1673, 1783, "35", "_", "_"),
     ("r15", 1803, 1923, "28", "-", "~"), ("r15", 1953, 2063, "30", "-", "~"), ("r15", 2103, 2213, "33", "_", "_"), ("r15", 2253, 2377, "clo", "-", "_"),
     ("r15", 2403, 2533, "G", "-", "~"), ("r15", 2583, 2773, "pan", "-", "~"), ("r15", 2843, 2973, "69", "-", "_"), ("r15", 2973, 3053, "G", "-", "_"),
     ("r16", 1969, 2119, "30", "-", "-"), ("r16", 2139, 2249, "28", "-", "-"), ("r16", 2299, 2419, "35", "_", "_"), ("r16", 2449, 2549, "33", "-", "_"),
     ("r16", 2549, 2639, "40", "-", "_"), ("r16", 2759, 2879, "G", "-", "-"), ("r17", 120, 210, "G", "-", "."), ("r17", 210, 410, "pan", "-", "-"),
     ("r17", 470, 600, "69", "-", "-"), ("r17", 630, 780, "G", ":", "."), ("v01", 2025, 2135, "30", "-", "~"), ("v01", 2365, 2465, "35", "-", "-"),
     ("v03", 40, 160, "S", ":", ":"), ("v03", 2031, 2111, "lo", "-", "-"), ("v03", 2201, 2291, "50", "~", "~")]
spec = importlib.util.spec_from_file_location("rec", R / "analisis/recortar_carta1_lectorB.py"); av = sys.argv; tmp = S / "_"
sys.argv = [av[0], str(R), str(tmp)]; rec = importlib.util.module_from_spec(spec); spec.loader.exec_module(rec)


def renglon(r):
    if (tmp / f"{r}.png").exists(): return Image.open(tmp / f"{r}.png")
    n, x0, _, x1, _ = rec.L[r]; w = round((x1 - x0) * 2311 / 1300 * 4); c = w // 2
    o = Image.new("RGB", (w, 232)); o.paste(Image.open(tmp / f"{r}_1.png"), (0, 0)); o.paste(Image.open(tmp / f"{r}_2.png"), (c - 160, 0)); return o


rng = random.Random(SEED); orden = list(range(len(P))); rng.shuffle(orden)
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34)
cla, filas = ["pregunta\trenglon\tx0\tx1\tgrupo\tA\tB"], []
for q, i in enumerate(orden, 1):
    r, x0, x1, gr, a, b = P[i]; im = renglon(r); z0, z1 = max(0, x0 - 150), min(im.width, x1 + 150)
    t = im.crop((z0, 0, z1, 232)).resize((round((z1 - z0) * 1.7), 394), Image.LANCZOS)
    f = Image.new("RGB", (1000, 460), "white"); f.paste(t, (110, 0)); g = ImageDraw.Draw(f); g.text((8, 160), f"m{q:02d}", font=F, fill="red")
    g.line([(110 + (x0 - z0) * 1.7, 425), (110 + (x1 - z0) * 1.7, 425)], fill="red", width=10); filas.append(f)
    cla.append(f"m{q:02d}\t{r}\t{x0}\t{x1}\t{gr}\t{a}\t{b}")
for k in range(0, len(filas), 4):
    h = Image.new("RGB", (1000, 460 * len(filas[k:k + 4])), "white")
    for j, f in enumerate(filas[k:k + 4]): h.paste(f, (0, 460 * j))
    h.save(S / f"marcas_{k // 4 + 1:02d}.png")
(R / "resultados/juicio_marcas_carta1_clave.tsv").write_text("\n".join(cla) + "\n", encoding="utf-8"); print(len(P), "preguntas")
