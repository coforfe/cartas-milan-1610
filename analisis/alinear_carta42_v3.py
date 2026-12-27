"""Casa grupo a grupo la cifra de la carta de las imágenes 42-43 (Mss/8695) con su texto en claro (imágenes 43-44).

Idea: cada grupo vale un trozo de texto (una sílaba, una letra, una palabra o nada). Se busca, para todo el texto a
la vez, la asignación en la que cada grupo vale casi siempre lo mismo (EM «duro»: alinear, contar, volver a alinear).
Se repite desde varios arranques al azar (semilla fija) y se queda el de mayor verosimilitud.
Solo lee transcripciones de 1610. No usa la carta 1 ni la carta 2 del Mss/775.
v3: los grupos de letras (fal, Je, dar…) y los números de tres cifras valen palabras enteras (1 a 3) o nada; los números de
una o dos cifras valen una letra o sílaba dentro de una palabra; los signos de una letra (R, S, V…) pueden valer lo uno o lo otro.
v3b: el nulo cuesta siempre 5,0 y no se cuenta; un grupo de letras vale como mucho dos palabras.
(Antes v2:) cada grupo vale una letra, una sílaba (CV, CCV, CVV, CVC, VC) o nada, sin cruzar de una palabra a otra;
los números de tres cifras pueden valer una a tres palabras enteras.
Uso: python3 -I analisis/alinear_carta42_v3.py . [con_marcas]
"""
import sys, re, math, random, json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20290042
R = Path(sys.argv[1]).resolve()
CON_MARCAS = len(sys.argv) > 2 and sys.argv[2] == "con_marcas"
OUT = R / "resultados" / ("alineacion_v3_carta42" + ("_marcas" if CON_MARCAS else ""))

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
    return re.sub(r"[^a-zñ ]", "", s).split()
PAL = {k: norm(v) for k, v in CLARO.items()}
P = {k: "".join(w) for k, w in PAL.items()}
LIM = {}
for k, w in PAL.items():
    b, pos = set([0]), 0
    for x in w: pos += len(x); b.add(pos)
    LIM[k] = b
COLA_LIBRE = {"d"}
CONS = r"(?:qu|ch|ll|rr|[bcdfghklmnñpqrstxz])"
CL = r"(?:[bcfgp][lr]|[dt]r)"
FORMAS = [("V", rf"[aeiou]", .14), ("C", rf"{CONS}", .14), ("CV", rf"{CONS}[aeiou]", .40), ("CCV", rf"{CL}[aeiou]", .07),
          ("CVV", rf"{CONS}[aeiou][aeiou]", .05), ("CVC", rf"{CONS}[aeiou]{CONS}", .10), ("VC", rf"[aeiou]{CONS}", .06)]
FORMAS = [(n, re.compile(r), p) for n, r, p in FORMAS]
NULO = 0.03
def es_palabra(g): return re.fullmatch(r"\d{3}", g) is not None or re.fullmatch(r"[A-Za-z~']{2,}", g) is not None
def es_signo(g): return re.fullmatch(r"[A-Za-z]", g) is not None
def prior_s(g, s):
    if s == "": return NULO
    if es_palabra(g): return 0.5 / 3 if s.startswith("#") else 0.0
    if es_signo(g) and s.startswith("#"): return 0.3 / 3
    if s.startswith("#"): return 0.0
    for n, r, p in FORMAS:
        if r.fullmatch(s): return p
    return 0.0
def coste_tabla(cuentas):
    tot = {g: sum(c.values()) for g, c in cuentas.items()}
    def coste(g, s):
        p0 = prior_s(g, s)
        if p0 == 0: return None
        if s == "": return COSTE_NULO          # un nulo cuesta siempre lo mismo: no se aprende
        c = cuentas.get(g, {}); n = tot.get(g, 0)
        return -math.log((c.get(s, 0) + ALFA * p0 / (1 if s == "" else 20)) / (n + ALFA))
    return coste
ALFA, COLA = 0.5, 6.0
COSTE_NULO = 5.0
def alinear(cifra, t, coste, libre, ruido, rng):
    plano, lim = P[t], LIM[t]
    n, m = len(cifra), len(plano); INF = float("inf")
    D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0.0
    starts = sorted(lim)
    for i in range(n):
        g = cifra[i]; pal = es_palabra(g)
        for j in range(m + 1):
            if D[i][j] == INF: continue
            if libre and j == m:
                c = D[i][j] + COLA
                if c < D[i + 1][m]: D[i + 1][m], B[i + 1][m] = c, (j, True, None)
                continue
            fins = [(j, "")]
            if (pal or es_signo(g)) and j in lim:
                fins += [(b, "#" + plano[j:b]) for b in [b for b in starts if j < b <= m][:2]]
            if not pal:
                for k in range(j + 1, min(m, j + 3) + 1):
                    if any(j < b < k for b in lim): break
                    fins.append((k, plano[j:k]))
            for k, s in fins:
                cc = coste(g, s)
                if cc is None: continue
                c = D[i][j] + cc + (rng.random() * ruido if ruido else 0)
                if c < D[i + 1][k]: D[i + 1][k], B[i + 1][k] = c, (j, False, s)
    if D[n][m] == INF: raise SystemExit(f"tramo {t}: sin alineación posible")
    j, out = m, []
    for i in range(n, 0, -1):
        pj, cola, s = B[i][j]; out.append(s); j = pj
    return D[n][m], out[::-1]

def ronda(coste, ruido, rng):
    total, asign = 0.0, {}
    for t in sorted(tramos):
        c, a = alinear(tramos[t], t, coste, t in COLA_LIBRE, ruido, rng); total += c; asign[t] = a
    return total, asign

def contar(asign):
    cu = defaultdict(Counter)
    for t, a in asign.items():
        for g, s in zip(tramos[t], a):
            if s and "?" not in g: cu[g][s] += 1
    return cu

rng = random.Random(SEED); mejor = None
for arranque in range(8):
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
nulos = sum(1 for a in asign.values() for x in a if x == ""); print("nulos:", nulos)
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
