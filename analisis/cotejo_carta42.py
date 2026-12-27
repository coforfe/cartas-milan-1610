"""Cuenta los grupos de la carta de las imágenes 42-43 del Mss/8695 por tramos, busca secuencias repetidas
dentro de ella y las compara con la carta 1 del Mss/775. Solo lee transcripciones; no usa la carta 2 (reserva).
Uso: python3 -I analisis/cotejo_carta42.py ."""
import sys, re
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve()
def leer(p):
    L = {}
    for ln in (R / p).read_text(encoding="utf-8").splitlines():
        if ln and not ln.startswith("#"):
            k, *g = ln.split()
            L[k] = [re.sub(r"\^.*|_$|=$|;", "", x) for x in g if x not in (";",)]
    return L
c42 = leer("resultados/transcripcion_v1_mss8695_carta42.txt")
c1 = leer("resultados/transcripcion_v1_carta1.txt")
tramos = {}
for k, g in c42.items(): tramos.setdefault(k[0], []).extend(g)
nombres = {"a": "S1 «de las prevenciones … en el remedio»", "b": "S2 «de Francia»", "c": "S3 «al secretario … allí»", "d": "S4 «Y juntamente … dissimulación»"}
for t, g in tramos.items(): print(f"{nombres[t]}: {len(g)} grupos")
todo42 = [x for t in sorted(tramos) for x in tramos[t]]
todo1 = [x for k in c1 for x in c1[k]]
print("total carta 42:", len(todo42), "| distintos:", len(set(todo42)), "| carta 1:", len(todo1), "distintos:", len(set(todo1)))
def ngr(s, n): return Counter(tuple(s[i:i+n]) for i in range(len(s)-n+1))
for n in (4, 3):
    rep = sorted(((v, k) for k, v in ngr(todo42, n).items() if v > 1 and not any("?" in x for x in k)), reverse=True)
    print(f"secuencias de {n} repetidas en la carta 42:", [(" ".join(k), v) for v, k in rep])
comun = set(todo42) & set(todo1)
print("grupos comunes con la carta 1:", len(comun), "de", len(set(todo1)))
solo1 = sorted(set(todo1) - set(todo42)); print("de la carta 1 que no salen en la 42:", " ".join(solo1))
for n in (3, 2):
    a, b = ngr(todo42, n), ngr(todo1, n)
    print(f"secuencias de {n} presentes en las dos:", sorted(((" ".join(k), a[k], b[k]) for k in set(a) & set(b) if a[k] + b[k] >= 4), key=lambda x: -x[1]-x[2])[:25])
