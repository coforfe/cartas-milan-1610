"""Hojas para el tercer lector de la carta 1 (reglas: analisis/protocolo_segunda_lectura_carta1.md): cada desacuerdo entre las copias A y B,
más doce controles en los que A y B coinciden y la otra opción es falsa. Orden de las preguntas y de las opciones, sorteado.
  python3 -I analisis/juicio_ciego_carta1.py . SALIDA     -> SALIDA/hoja_NN.png, SALIDA/preguntas.txt; clave en resultados/juicio_ciego_carta1_clave.tsv
Las posiciones (píxeles del renglón ampliado 4 veces) están puestas a ojo sobre los recortes."""
import importlib.util, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R, S = Path(sys.argv[1]).resolve(), Path(sys.argv[2]); S.mkdir(parents=True, exist_ok=True)
SEED = 20290063
RAS, UNO = "un rasgo de adorno o de cierre, no un signo", "l (trazo vertical suelto)"
G = "G (signo bajo con lazo y cola, parecido a «fi»)"
# renglón, x0, x1, lectura A, lectura B (en los controles, la coincidente y la falsa), clase
P = [("r01", 1340, 1560, "gelt", "gel y detrás otra cosa (raya, tachadura o signo)", "d"), ("r01", 1890, 2020, "60", "bo", "d"),
     ("r02", 2131, 2337, "fel", "fol", "d"), ("r02", 2997, 3507, "un rasgo largo y al final G: con dos puntos", "un rasgo largo y al final S: con dos puntos", "d"),
     ("r03", 2159, 2259, "mi", "ni", "d"), ("r04", 280, 410, UNO, "e con un rasgo largo encima", "d"), ("r04", 1779, 1965, "fel", "fol", "d"),
     ("r05", 490, 670, "fel", "fol", "d"), ("r05", 1582, 1692, "mi", "ni", "d"), ("r06", 1110, 1340, "hil", "hil y pegado otro signo como una p", "d"),
     ("r07", 2633, 2733, UNO, RAS, "d"), ("r08", 20, 120, UNO, "1 (número)", "d"), ("r08", 770, 1000, "xal", "xul", "d"),
     ("r08", 2359, 2479, "mi", "ni", "d"), ("r08", 2909, 3259, G, "ju (la misma j de «je»)", "d"), ("r10", 50, 180, "60", "bo", "d"),
     ("r10", 2766, 2916, "60", "bo", "d"), ("r11", 40, 300, "fel", "fol", "d"), ("r12", 1020, 1200, "fel", "fol", "d"),
     ("r13", 940, 1210, G, RAS, "d"), ("r14", 840, 900, "i", UNO, "d"), ("r14", 1320, 1540, "fel", "fol", "d"), ("r14", 2214, 2424, "fel", "fol", "d"),
     ("r15", 2403, 2533, "T", G + ", con un rasgo encima", "d"), ("r16", 2619, 2759, "fel", "fol", "d"), ("r17", 50, 140, "i", UNO, "d"),
     ("r17", 840, 980, "60", "bo", "d"), ("r17", 2281, 2531, "xal", "xul", "d"), ("r18", 220, 410, "fel", "fol", "d"),
     ("v01", 1785, 1955, G, "q con lazo grande y un punto: la abreviatura de «que»", "d"),
     ("r03", 1529, 1749, "fel", "fol", "c"), ("r04", 1345, 1505, "clo", "cle", "c"), ("r06", 480, 710, "fel", "fol", "c"), ("r06", 2048, 2218, "xal", "xul", "c"),
     ("r07", 930, 1120, "fal", "fel", "c"), ("r08", 1499, 1739, "fal", "fol", "c"), ("r10", 2086, 2266, "xal", "xul", "c"), ("r11", 2229, 2449, "xal", "xul", "c"),
     ("r12", 410, 630, "xul", "xal", "c"), ("v01", 2205, 2335, "bu", "bo", "c"), ("r07", 2313, 2423, "bi", "6i", "c"), ("r09", 1820, 1960, "ni", "mi", "c")]
spec = importlib.util.spec_from_file_location("rec", R / "analisis/recortar_carta1_lectorB.py"); av = sys.argv; tmp = S / "_"
sys.argv = [av[0], str(R), str(tmp)]; rec = importlib.util.module_from_spec(spec); spec.loader.exec_module(rec)


def renglon(r):
    if (tmp / f"{r}.png").exists(): return Image.open(tmp / f"{r}.png")
    n, x0, _, x1, _ = rec.L[r]; w = round((x1 - x0) * 2311 / 1300 * 4); c = w // 2
    o = Image.new("RGB", (w, 232)); o.paste(Image.open(tmp / f"{r}_1.png"), (0, 0)); o.paste(Image.open(tmp / f"{r}_2.png"), (c - 160, 0)); return o


rng = random.Random(SEED); orden = list(range(len(P))); rng.shuffle(orden)
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34)
txt, cla, filas = [], ["pregunta\trenglon\tx0\tx1\tclase\topcion_a\topcion_b\ta_es"], []
for q, i in enumerate(orden, 1):
    r, x0, x1, a, b, c = P[i]; giro = rng.random() < .5; oa, ob = (b, a) if giro else (a, b)
    im = renglon(r); z0, z1 = max(0, x0 - 230), min(im.width, x1 + 230)
    t = im.crop((z0, 0, z1, 232)).resize((round((z1 - z0) * 1.4), 325), Image.LANCZOS)
    f = Image.new("RGB", (1250, 385), "white"); f.paste(t, (110, 0)); g = ImageDraw.Draw(f); g.text((8, 130), f"q{q:02d}", font=F, fill="red")
    g.line([(110 + (x0 - z0) * 1.4, 345), (110 + (x1 - z0) * 1.4, 345)], fill="red", width=10); filas.append(f)
    txt.append(f"q{q:02d}: a) {oa}   b) {ob}"); cla.append(f"q{q:02d}\t{r}\t{x0}\t{x1}\t{c}\t{oa}\t{ob}\t{'B' if giro else 'A'}")
for k in range(0, len(filas), 4):
    h = Image.new("RGB", (1250, 385 * len(filas[k:k + 4])), "white")
    for j, f in enumerate(filas[k:k + 4]): h.paste(f, (0, 385 * j))
    h.save(S / f"hoja_{k // 4 + 1:02d}.png")
(S / "preguntas.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
(R / "resultados/juicio_ciego_carta1_clave.tsv").write_text("\n".join(cla) + "\n", encoding="utf-8"); print(len(P), "preguntas")
