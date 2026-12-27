"""v5: casa grupo a grupo, con el mismo método que la v4 (modelo E), las DOS cartas cuyo texto en claro se conoce:
la de las imágenes 42-43 del Mss/8695 (claro en 43-44) y la carta 2 del Mss/775 (claro: la copia del f. 296r-v).
Es edición, no prueba: la carta 2 ya se usó en la prueba 2 (superada) y la reserva está gastada.
Además mide, con la tabla v2 sellada y sin tocar, cuántas letras de la copia del f. 296 reproduce la carta 2 (frente a 200 tablas barajadas).
Uso: python3 -I analisis/alinear_carta2_v5.py .
"""
import sys, re, math, random, json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

R = Path(sys.argv[1]).resolve(); MODO = "real"
MODELO = "E"   # A: letras=palabras; B: todo sílabas (3 cifras=palabras); D: letras=sílaba o palabra; E: como D, pero la sílaba lleva la vocal del grupo
SEED = 20290048
rng = random.Random(SEED)

def tok(x): return re.sub(r"\^.*|_$|=$|[:~_]", "", x)
tramos = defaultdict(list)
for ln in (R / "resultados/transcripcion_v1_mss8695_carta42.txt").read_text(encoding="utf-8").splitlines():
    if ln and not ln.startswith("#"):
        k, *g = ln.split(); tramos[k[0]] += [tok(x) for x in g if x != ";"]

for ln in (R / "resultados/transcripcion_v1_carta2.txt").read_text(encoding="utf-8").splitlines():
    if ln and not ln.startswith("#"):
        k, *g = ln.split(); t = {"e": "H", "r": "K", "p": "N", "v": "N"}[k[0]]; tramos[t] += [tok(x) for x in g]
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
 "H": "la copia de la carta de su magestad para carlos roca",
 "K": "carlos roca he recivido vuestra carta de los treinta de enero proximo passado en vuestra creencia me ha referido la "
      "persona que aqui embiastes todo lo que traia a cargo y agradezcoos mucho el zelo que mostrais a mi servicio "
      "correspondiendo en esto al que de si que vuestros predecessores hizieron al emperador mi señor que aya gloria y he "
      "sido servido que acudais al conde de fuentes y le aviseis y comuniqueis con el todo lo que aqui se me ha representado "
      "de vuestra parte y lo demas que tuvieredes por dezir que yo le he ordenado que os oya muy gratamente y os honrre como "
      "lo merece vuestra persona y trate y asiente con vos todo lo que se huviere de hazer y lo que toca a la recompensa como "
      "mas particularmente lo entendereis del y podeis estar muy cierto de que terne con vos la quenta que es razon y "
      "conforme el servicio que me hizieredes sera la merced que os mandare hazer",
 "N": "el original desta carta firmada de su magestad queda aca y no se le embio agora por el riesgo de que la cogan y el "
      "que se diesse con ella carlos roca alla agora en italia y assi le podra vuestra señoria asegurar que esta es la causa "
      "de no embiarla agora asta otra ocassion que sepa que ha llegado ay",
}
def norm(s):
    s = unicodedata.normalize("NFD", s.replace("ñ", "n~")); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("n~", "ñ").lower().replace("v", "u").replace("y", "i").replace("j", "i").replace("ss", "s")
    return re.sub(r"[^a-zñ ]", "", s).split()
PAL = {k: norm(v) for k, v in CLARO.items()}
CONS = r"(?:qu|ch|ll|rr|[bcdfghklmnñpqrstxz])"; CL = r"(?:[bcfgp][lr]|[dt]r)"
FORMAS = [(re.compile(r), p) for r, p in [(r"[aeiou]", .14), (CONS, .14), (CONS + r"[aeiou]", .40), (CL + r"[aeiou]", .07),
          (CONS + r"[aeiou][aeiou]", .05), (CONS + r"[aeiou]" + CONS, .10), (r"[aeiou]" + CONS, .06)]]
def clase(g):
    if re.fullmatch(r"\d{3}", g): return "P"
    if MODELO == "B": return "S"
    if MODELO in "DE" and re.fullmatch(r"[A-Za-z~']+", g): return "A"
    if re.fullmatch(r"[A-Za-z~']{2,}", g): return "P"     # palabra
    if re.fullmatch(r"[A-Za-z]", g): return "A"                                         # ambos
    return "S"                                                                          # sílaba
def forma(s): return next((p for r, p in FORMAS if r.fullmatch(s)), 0.0)
def vocal(g):
    v = re.findall(r"[aeiou]", g.lower()); return v[0] if len(v) == 1 and re.fullmatch(r"[A-Za-z~']{2,}", g) else None
def encaja(g, s):   # modelo E: la sílaba de un grupo de letras termina en la vocal del grupo (CV, CCV o V)
    v = vocal(g)
    if MODELO != "E" or v is None or s.startswith("#") or s == "": return True
    return re.fullmatch(rf"(?:{CONS}|{CL})?{v}", s) is not None

# --- control positivo: cifrar el mismo claro con una tabla inventada ----------------------
verdad = {}
if MODO == "control":
    frec = Counter(w for t in PAL for w in PAL[t]); comunes = [w for w, c in frec.most_common(25)]
    letras = ["fal", "fel", "fol", "mel", "mol", "cla", "cle", "clo", "xal", "Je", "Ja", "Ju", "bo", "ba", "be", "bu", "dar",
              "pla", "gla", "per", "hin", "pun", "pan", "glis", "fil"]
    cod = {w: letras[i] for i, w in enumerate(comunes)}
    tres = {w: str(100 + i) for i, w in enumerate(sorted(w for w, c in frec.items() if len(w) >= 7 and c == 1)) if rng.random() < .25}
    libres = [str(n) for n in range(1, 100)]; rng.shuffle(libres); silab = defaultdict(list)
    def trocear(w):
        out, i = [], 0
        while i < len(w):
            for L in (3, 2, 1):
                s = w[i:i + L]
                if len(s) == L and (L == 1 or (L == 2 and re.fullmatch(CONS + "[aeiou]", s)) or (L == 3 and re.fullmatch(CL + "[aeiou]", s))):
                    out.append(s); i += L; break
        return out
    def num(s):
        if (not silab[s] or (len(silab[s]) < 2 and rng.random() < .3)) and libres: silab[s].append(libres.pop())
        if not silab[s]: silab[s].append(str(rng.randint(1, 99)))
        return rng.choice(silab[s])
    for t, ws in PAL.items():
        cif = []
        for w in ws:
            if w in cod: cif.append(cod[w]); verdad[cod[w]] = "#" + w
            elif w in tres: cif.append(tres[w]); verdad[tres[w]] = "#" + w
            else:
                for s in trocear(w):
                    partes = [s] if (silab[s] or libres or len(s) == 1) else list(s)   # tabla llena: por letras
                    for q in partes: n = num(q); cif.append(n); verdad.setdefault(n, q)
            if rng.random() < .03: cif.append("x"); verdad["x"] = ""
        tramos[t] = cif

# --- retículo de alineaciones --------------------------------------------------------------
P_NULO, MAXPAL = 0.002, 2
def aristas(t):
    """Para cada tramo: lista por grupo i de aristas (j, k, valor). Las posiciones son letras del claro sin espacios."""
    ws = PAL[t]; plano = "".join(ws); lim = [0]
    for w in ws: lim.append(lim[-1] + len(w))
    slim = set(lim); m = len(plano); out = []
    for g in tramos[t]:
        c, E = clase(g), []
        for j in range(m + 1):
            E.append((j, j, ""))
            if c in "PA" and j in slim:
                i0 = lim.index(j)
                for n in range(1, MAXPAL + 1):
                    if i0 + n < len(lim): E.append((j, lim[i0 + n], "#" + plano[j:lim[i0 + n]]))
            if c in "SA":
                for k in range(j + 1, min(m, j + 3) + 1):
                    if any(j < b < k for b in slim): break
                    if forma(plano[j:k]): E.append((j, k, plano[j:k]))
        out.append(E)
    return out, m
RET = {t: aristas(t) for t in sorted(tramos)}
LIBRE = {"d", "H", "K", "N"}
P_COLA = 1e-3

def prob_tabla(cuentas):
    tot = {g: sum(c.values()) for g, c in cuentas.items()}
    def p(g, s):
        if s == "": return P_NULO
        cl = clase(g)
        if s.startswith("#"): base = (0.5 if cl == "P" else 0.3 if cl == "A" else 0) / 40
        else: base = (forma(s) if cl in "SA" and encaja(g, s) else 0) / 40
        if base == 0: return 0.0
        n = tot.get(g, 0); return (1 - P_NULO) * (cuentas.get(g, {}).get(s, 0) + 0.3 * base * 40 / 40) / (n + 0.3) if n else (1 - P_NULO) * base
    return p

def lse(a, b):
    if a == -math.inf: return b
    if b == -math.inf: return a
    return max(a, b) + math.log1p(math.exp(-abs(a - b)))

def em_paso(p):
    cuentas = defaultdict(Counter); total = 0.0
    for t, (E, m) in RET.items():
        n = len(E); libre = t in LIBRE
        F = [defaultdict(lambda: -math.inf) for _ in range(n + 1)]; F[0][0] = 0.0
        W = []
        for i in range(n):
            g = tramos[t][i]; wi = []
            for (j, k, s) in E[i]:
                if j not in F[i]: continue
                pr = p(g, s)
                if pr <= 0: continue
                lw = math.log(pr); wi.append((j, k, s, lw)); F[i + 1][k] = lse(F[i + 1][k], F[i][j] + lw)
            if libre and m in F[i]:
                lw = math.log(P_COLA); wi.append((m, m, None, lw)); F[i + 1][m] = lse(F[i + 1][m], F[i][m] + lw)
            W.append(wi)
        Z = F[n][m]; total += Z
        Bk = [defaultdict(lambda: -math.inf) for _ in range(n + 1)]; Bk[n][m] = 0.0
        for i in range(n - 1, -1, -1):
            for (j, k, s, lw) in W[i]:
                if k in Bk[i + 1]: Bk[i][j] = lse(Bk[i][j], lw + Bk[i + 1][k])
        for i in range(n):
            g = tramos[t][i]
            for (j, k, s, lw) in W[i]:
                if s and j in F[i] and k in Bk[i + 1]:
                    post = math.exp(F[i][j] + lw + Bk[i + 1][k] - Z)
                    if post > 1e-4: cuentas[g][s] += post
    return cuentas, total

def viterbi(p):
    res = {}
    for t, (E, m) in RET.items():
        n = len(E); libre = t in LIBRE
        V = [dict() for _ in range(n + 1)]; V[0][0] = (0.0, None)
        for i in range(n):
            g = tramos[t][i]
            for (j, k, s) in E[i] + ([(m, m, None)] if libre else []):
                if j not in V[i]: continue
                pr = P_COLA if s is None else p(g, s)
                if pr <= 0: continue
                v = V[i][j][0] + math.log(pr)
                if k not in V[i + 1] or v > V[i + 1][k][0]: V[i + 1][k] = (v, (j, s))
        j, out = m, []
        for i in range(n, 0, -1):
            v, (pj, s) = V[i][j]; out.append(s); j = pj
        res[t] = out[::-1]
    return res

cu = defaultdict(Counter)
p = prob_tabla(cu); prev = None
for it in range(40):
    cu, ll = em_paso(p); p = prob_tabla(cu)
    if it % 5 == 0 or it == 39: print(f"vuelta {it:2d}: log-verosimilitud {ll:9.2f}", flush=True)
    if prev is not None and abs(ll - prev) < 0.01: print(f"vuelta {it:2d}: converge ({ll:.2f})"); break
    prev = ll
al = viterbi(p)
val = defaultdict(Counter)
for t, a in al.items():
    for g, s in zip(tramos[t], a):
        if s is not None and "?" not in g: val[g][s] += 1
rep = {g: c for g, c in val.items() if sum(c.values()) >= 2}
acu = sum(c.most_common(1)[0][1] for c in rep.values()); apa = sum(sum(c.values()) for c in rep.values())
nul = sum(1 for a in al.values() for s in a if s == "")
lin = [f"modelo {MODELO}, modo {MODO}, semilla {SEED}; grupos {sum(len(v) for v in tramos.values())}; nulos {nul}",
       f"consistencia: {acu}/{apa} = {acu/apa:.2f} (grupos con 2+ apariciones: {len(rep)})"]
if MODO == "control":
    bien = sum(1 for g, c in val.items() if c.most_common(1)[0][0] == verdad.get(g))
    lin.append(f"valor recuperado = verdadero: {bien}/{len(val)} = {bien/len(val):.2f}")
print("\n".join(lin))
OUT = R / "resultados" / "alineacion_v5_dos_cartas"
with open(OUT.with_suffix(".txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lin) + "\n\n")
    for t in sorted(al):
        f.write(f"## tramo {t}\n" + "  ".join(f"{g}={'·' if s is None else (s or '∅')}" for g, s in zip(tramos[t], al[t])) + "\n\n")
    f.write("## tabla (valor: veces)\n")
    for g in sorted(val, key=lambda g: (clase(g), int(g) if g.isdigit() else 0, g)):
        f.write(f"{g}\t" + ", ".join(f"{s or '∅'}:{v}" for s, v in val[g].most_common()) + (f"\t[verdad: {verdad.get(g)}]" if verdad else "") + "\n")
