"""Casa grupo a grupo la cifra de la carta de las imágenes 42-43 (Mss/8695) con su texto en claro (imágenes 43-44).

Idea: cada grupo vale un trozo de texto (una sílaba, una letra, una palabra o nada). Se busca, para todo el texto a
la vez, la asignación en la que cada grupo vale casi siempre lo mismo (EM «duro»: alinear, contar, volver a alinear).
Se repite desde varios arranques al azar (semilla fija) y se queda el de mayor verosimilitud.
Solo lee transcripciones de 1610. No usa la carta 1 ni la carta 2 del Mss/775.
Uso: python3 -I analisis/alinear_carta42.py . [con_marcas]
"""
import sys, re, math, random, json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20290042
R = Path(sys.argv[1]).resolve()
CON_MARCAS = len(sys.argv) > 2 and sys.argv[2] == "con_marcas"
OUT = R / "resultados" / ("alineacion_v1_carta42" + ("_marcas" if CON_MARCAS else ""))

# --- cifra, por tramos -------------------------------------------------------------------
def tok(x):
    x = re.sub(r"_$|=$", "", x)
    if not CON_MARCAS: x = re.sub(r"\^.*", "", x)
    return x
tramos = defaultdict(list)
for ln in (R / "resultados/transcripcion_v1_mss8695_carta42.txt").read_text(encoding="utf-8").splitlines():
    if ln and not ln.startswith("#"):
        k, *g = ln.split()
        tramos[k[0]] += [tok(x) for x in g if x != ";"]

# --- texto en claro, normalizado ----------------------------------------------------------
CLARO = {
 "a": "de las prevenciones que el rey de francia hazia para que los rebeldes poblasen y fortificassen a isladeras "
      "y los ynconvinientes que dello podrian resultar que es cossa que obliga a poner la cuydado en el remedio",
 "b": "de francia",
 "c": "al secretario de mi embaxada residente alli",
 "d": "y juntamente he escrito a flandes que teniendo efecto la paz con los de las islas se procure capitular debaxo de "
      "clausula que no poblaran ni fortificaran en ninguna parte de que a mi ni a mis hermanos pueda venir perjuizio y "
      "daño con que se podria con justo titulo impedir qualquiera cossa desta calidad que despues quissiesen intentar "
      "entretanto yreis procurando saber lo que se fuere haziendo y por parte del dicho rey como de los rebeldes "
      "aguardandolo con particular cuydado y me lo avisareis que conforme a lo que de todas partes se entendiere se "
      "prevenga el remedio necessario pues no es cossa que",
}
def norm(s):
    s = unicodedata.normalize("NFD", s.replace("ñ", "n~")); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("n~", "ñ").lower().replace("v", "u").replace("y", "i").replace("j", "i").replace("ss", "s")
    return re.sub(r"[^a-zñ]", "", s)
P = {k: norm(v) for k, v in CLARO.items()}
COLA_LIBRE = {"d"}   # el claro de S4 termina con una frase dudosa: los últimos grupos pueden quedar sin casar

MAXL = 6       # letras que puede valer un grupo corriente
MAXW = 14      # letras que puede valer un número de tres cifras (palabra)
def maxlen(g): return MAXW if re.fullmatch(r"\d{3}", g) else MAXL
def prior(g, n):          # verosimilitud previa de que un grupo valga n letras
    if re.fullmatch(r"\d{3}", g): return 0.02 if n == 0 else 1.0 / MAXW
    return {0: 0.04, 1: 0.18, 2: 0.36, 3: 0.24, 4: 0.12, 5: 0.04, 6: 0.02}[n]
ALFA, COLA = 0.5, 6.0

def coste_tabla(cuentas):
    tot = {g: sum(c.values()) for g, c in cuentas.items()}
    def coste(g, s):
        c = cuentas.get(g, {}); n = tot.get(g, 0)
        return -math.log((c.get(s, 0) + ALFA * prior(g, len(s)) / max(1, 27 ** min(len(s), 1))) / (n + ALFA))
    return coste

def alinear(cifra, plano, coste, libre, ruido, rng):
    n, m = len(cifra), len(plano); INF = float("inf")
    D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    for i in range(n):
        g = cifra[i]; L = maxlen(g)
        for j in range(m + 1):
            if D[i][j] == INF: continue
            if libre and j == m:   # cola sin casar
                c = D[i][j] + COLA
                if c < D[i + 1][m]: D[i + 1][m], B[i + 1][m] = c, (j, True)
                continue
            for k in range(j, min(m, j + L) + 1):
                c = D[i][j] + coste(g, plano[j:k]) + (rng.random() * ruido if ruido else 0)
                if c < D[i + 1][k]: D[i + 1][k], B[i + 1][k] = c, (j, False)
    j, out = m, []
    for i in range(n, 0, -1):
        pj, cola = B[i][j]; out.append(None if cola else plano[pj:j]); j = pj
    return D[n][m], out[::-1]

def ronda(coste, ruido, rng):
    total, asign = 0.0, {}
    for t in sorted(tramos):
        c, a = alinear(tramos[t], P[t], coste, t in COLA_LIBRE, ruido, rng); total += c; asign[t] = a
    return total, asign

def contar(asign):
    cu = defaultdict(Counter)
    for t, a in asign.items():
        for g, s in zip(tramos[t], a):
            if s is not None and "?" not in g: cu[g][s] += 1
    return cu

rng = random.Random(SEED); mejor = None
for arranque in range(6):
    cu = defaultdict(Counter)
    for it in range(25):
        ruido = 2.0 * max(0, 1 - it / 15) if arranque else 0.0
        total, asign = ronda(coste_tabla(cu), ruido, rng)
        cu = contar(asign)
    total, asign = ronda(coste_tabla(cu), 0.0, rng)
    print(f"arranque {arranque:2d}: coste {total:8.2f}")
    if mejor is None or total < mejor[0]: mejor = (total, asign, cu)

total, asign, cu = mejor
print("mejor coste:", round(total, 2))
# consistencia: grupos con 2+ apariciones
rep = {g: c for g, c in cu.items() if sum(c.values()) >= 2}
acuerdo = sum(c.most_common(1)[0][1] for c in rep.values()); aparic = sum(sum(c.values()) for c in rep.values())
print(f"grupos repetidos: {len(rep)}; apariciones que coinciden con su valor mayoritario: {acuerdo}/{aparic} = {acuerdo/aparic:.2f}")
OUT.with_suffix(".json").write_text(json.dumps({"seed": SEED, "con_marcas": CON_MARCAS, "coste": total,
    "tabla": {g: dict(c.most_common()) for g, c in sorted(cu.items())},
    "alineacion": {t: list(zip(tramos[t], a)) for t, a in asign.items()}}, ensure_ascii=False, indent=1), encoding="utf-8")
with open(OUT.with_suffix(".txt"), "w", encoding="utf-8") as f:
    for t in sorted(asign):
        f.write(f"## tramo {t}\n")
        f.write("  ".join(f"{g}={s if s is not None else '·'}" for g, s in zip(tramos[t], asign[t])) + "\n\n")
    f.write("## tabla (valor: veces)\n")
    for g in sorted(cu, key=lambda g: (not re.fullmatch(r"\d+", g), int(g) if g.isdigit() else 0, g)):
        f.write(f"{g}\t" + ", ".join(f"{s or '∅'}:{v}" for s, v in cu[g].most_common()) + "\n")
print("escrito", OUT.name + ".txt/.json")
