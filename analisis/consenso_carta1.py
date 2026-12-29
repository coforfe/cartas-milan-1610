"""Copia de consenso (v3) de la carta 1, hecha por regla (analisis/protocolo_segunda_lectura_carta1.md) y no por el sentido:
  - donde A y B coinciden, eso; donde no, lo que diga el tercer lector (resultados/juicio_ciego_carta1_respuestas.tsv);
  - las marcas, según el lector de las marcas (resultados/juicio_marcas_carta1_respuestas.tsv); los grupos que no se le preguntaron no llevan;
  - el final medio tapado de r12, según la copia a ciegas del tercer lector, con «?».
  - una excepción: el «35» subrayado de r16. A y B lo ven subrayado y en el recorte del lector de marcas la raya quedaba fuera (comprobado en la foto).
  python3 -I analisis/consenso_carta1.py .   -> resultados/transcripcion_v3_carta1.txt
Convenciones nuevas: gel# = gel con dos trazos cruzados detrás; hilp = hil con otro signo como una p pegado; j = la J de las copias anteriores;
{1} = cifra al margen, fuera del texto. Los rasgos de adorno no se copian."""
import csv, importlib.util, re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("cmp", R / "analisis/comparar_lectores_carta1.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
A, B = C.leer("resultados/transcripcion_v2_carta1.txt"), C.leer("resultados/transcripcion_v1_carta1_lectorB.txt")


def tsv(f): return list(csv.DictReader(open(R / f, encoding="utf-8"), delimiter="\t"))


cla = {r["pregunta"]: r for r in tsv("resultados/juicio_ciego_carta1_clave.tsv")}
gana = {}
for r in tsv("resultados/juicio_ciego_carta1_respuestas.tsv"):
    k = cla.get(r["pregunta"])
    if k and k["clase"] == "d": gana.setdefault(k["renglon"], []).append((int(k["x0"]), "A" if r["respuesta"].strip() == ("a" if k["a_es"] == "A" else "b") else "B", r["seguridad"]))
# desacuerdos por renglón, en orden de aparición, con lo que se escribe si gana A o B
TEXTO = {("r01", 0): ("gelt", "gel#"), ("r02", 1): ("G:", None), ("r04", 0): ("l", "e"), ("r06", 0): ("hil", "hilp"), ("r07", 0): ("l", None),
         ("r08", 0): ("{1}", "{1}"), ("r08", 3): ("G", "ju"), ("r13", 0): ("G", None), ("r14", 0): ("i", "l"), ("r15", 0): ("T", "G"), ("r17", 0): ("i", "l"),
         ("v01", 0): ("G", None)}
R12 = "43 68 35? 73 28? 32? 28? ju?".split()
marca = {}
mk = {r["pregunta"]: r for r in tsv("resultados/juicio_marcas_carta1_clave.tsv")}
for r in tsv("resultados/juicio_marcas_carta1_respuestas.tsv"):
    k = mk[r["pregunta"]]; m = r["marca"].lower()
    if (k["renglon"], k["x0"]) == ("r16", "2299"): m = "subrayado"   # raya fuera del recorte; A y B coinciden
    s = ("~" if "rasgo encima" in m else "") + (":" if "dos puntos" in m else "") + ("." if "punto suelto" in m else "") + ("_" if "subrayado" in m else "")
    marca.setdefault((k["renglon"], k["grupo"]), []).append((int(k["x0"]), s, r["seguridad"]))
sal, notas = [], []
for k in A:
    par = [(x, y) for x, y in C.alinear(A[k], B[k]) if (x, y) != ("—", "¶")]; g, n = [], 0; dec = sorted(gana.get(k, []))
    if k == "r12":                      # hasta la R grande, por regla; el final, del tercer lector
        i = max(j for j, (x, y) in enumerate(par) if x == "R"); par = par[:i + 1]
    for x, y in par:
        if y.startswith("?["): continue                       # va con el signo anterior (gel#, hilp)
        if C.base(x) == C.base(y) and (k, C.base(x)) not in (("r06", "hil"),) or (x, y) == ("—", "—"):
            t = C.base(y); g.append(t); continue
        d = dec[n]; pal = TEXTO.get((k, n)); q = d[1]; t = pal[q == "B"] if pal else C.base(x if q == "A" else y); n += 1
        notas.append(f"# {k}: A {x} / B {y} -> {t} ({q}, {d[2]})")
        if t: g.append(t)
    if n != len(dec): notas.append(f"# {k}: ¡quedan {len(dec) - n} decisiones sin usar!")
    if k == "r12": g += [t.rstrip("?") + "?" * ("?" in t) for t in R12]
    vis = {}
    for i, t in enumerate(g):                                 # marcas, por orden de aparición del grupo entre los preguntados
        b = C.base(t); L = sorted(marca.get((k, b), []))
        if L:
            # posición relativa del grupo en el renglón frente a la x de cada pregunta: se casa la más cercana no usada
            g[i] = (t, b)
    sal.append((k, g))
POS = {("r01", "S"): 1, ("r15", "35"): 2, ("r15", "28"): 1, ("r15", "G"): 0, ("r16", "35"): 3, ("r16", "28"): 1, ("r16", "30"): 0, ("r16", "33"): 1, ("r16", "G"): 0,
       ("r08", "76"): 0, ("r02", "33"): 0, ("r17", "35"): 0, ("r01", "20"): 0, ("r03", "52"): 0, ("r14", "35"): 0, ("r15", "26"): 0, ("v01", "35"): 0}
out = []
for k, g in sal:
    cu, li = {}, []
    for t in g:
        if isinstance(t, tuple):
            t, b = t; j = cu.get(b, 0); cu[b] = j + 1; L = sorted(marca[(k, b)]); p = j - POS.get((k, b), 0)
            if 0 <= p < len(L): t = t.replace("?", "") + L[p][1] + ("?" if "?" in t else "")
        li.append(t)
    if k == "v01": li[-1] += "?"                                # dos palos junto al pliegue
    out.append(f"{k} " + " ".join(li))
cab = ["# Carta 1, BNE Mss/775, f. 294r-v (imágenes 297-298). Transcripción v3, de consenso (2026-12-29). Hecha con analisis/consenso_carta1.py; no se corrige a mano.",
       "# Copia A (v2), copia B (independiente) y dos lectores a ciegas para los desacuerdos y las marcas. Reglas: analisis/protocolo_segunda_lectura_carta1.md.",
       "# ~ rasgo encima; : dos puntos; . punto suelto; _ subrayado; ? dudoso; gel# = gel y dos trazos cruzados; hilp = hil y un signo como p; {1} = cifra al margen.",
       "# r12: desde «35?», medio tapado por un doblez del papel. v01: al final hay dos palos junto al pliegue y puede faltar algo (borde).",
       "# Decisiones (A / B -> consenso; a quién da la razón el tercer lector y con qué seguridad):"] + notas
(R / "resultados/transcripcion_v3_carta1.txt").write_text("\n".join(cab + out) + "\n", encoding="utf-8"); print("\n".join(notas + out))
