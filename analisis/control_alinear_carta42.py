"""Control positivo de analisis/alinear_carta42_v3.py: cifra el mismo texto en claro con una tabla inventada del tipo
supuesto (palabras frecuentes → grupos de letras; sílabas → números de dos cifras con 1-2 homófonos; algunas palabras →
números de tres cifras; 3 % de nulos), con la misma longitud aproximada, y mide si el programa recupera la tabla.
Uso: python3 -I analisis/control_alinear_carta42.py .   (escribe resultados/control_alineacion_v3_carta42.txt)"""
import sys, re, random, importlib.util
from pathlib import Path
from collections import Counter, defaultdict
R = Path(sys.argv[1]).resolve()
SEED = 20290043
spec = importlib.util.spec_from_file_location("al", R / "analisis/alinear_carta42_v3.py")
src = (R / "analisis/alinear_carta42_v3.py").read_text(encoding="utf-8")
cabeza = src[:src.index("rng = random.Random(SEED); mejor = None")]   # definiciones, sin ejecutar la búsqueda
sys.argv = [sys.argv[0], str(R)]
g = {"__name__": "control"}; exec(compile(cabeza, "alinear_v3", "exec"), g)
rng = random.Random(SEED)
PAL = g["PAL"]
# tabla inventada
frec = Counter(w for t in PAL for w in PAL[t])
palabras = [w for w, c in frec.most_common(25)]
letras = ["fal", "fel", "fol", "mel", "mol", "cla", "cle", "clo", "xal", "Je", "Ja", "Ju", "bo", "ba", "be", "bu", "dar",
          "pla", "gla", "per", "hin", "pun", "pan", "glis", "fil"]
cod_pal = {w: letras[i] for i, w in enumerate(palabras)}
tres = {w: str(100 + i) for i, w in enumerate(w for w, c in frec.items() if len(w) >= 7 and c == 1 and rng.random() < 0.25)}
silab = defaultdict(list); libres = [str(n) for n in range(10, 100)]; rng.shuffle(libres)
FORMAS = g["FORMAS"]
def trocear(w):
    out, i = [], 0
    while i < len(w):
        for L in (3, 2, 1):
            s = w[i:i + L]
            if len(s) == L and any(r.fullmatch(s) for n, r, p in FORMAS if n in ("CV", "CCV", "V", "C", "CVV") or L == 1):
                if L == 3 and not re.fullmatch(g["CL"] + "[aeiou]", s): continue
                out.append(s); i += L; break
    return out
def num(s):
    if not silab[s] or (len(silab[s]) < 2 and rng.random() < 0.3 and libres):
        silab[s].append(libres.pop() if libres else str(rng.randint(10, 99)))
    return rng.choice(silab[s])
verdad = {}
tramos_sint = {}
for t, ws in PAL.items():
    cif = []
    for w in ws:
        if w in cod_pal: cif.append(cod_pal[w]); verdad[cod_pal[w]] = "#" + w
        elif w in tres: cif.append(tres[w]); verdad[tres[w]] = "#" + w
        else:
            for s in trocear(w):
                n = num(s); cif.append(n); verdad.setdefault(n, s)
        if rng.random() < 0.03: cif.append("x"); verdad["x"] = ""
    tramos_sint[t] = cif
g["tramos"].clear(); g["tramos"].update(tramos_sint)
g["COLA_LIBRE"].clear()
mejor = None
for arranque in range(2):
    cu = defaultdict(Counter)
    for it in range(25):
        ruido = 2.0 * max(0, 1 - it / 15) if arranque else 0.0
        total, asign = g["ronda"](g["coste_tabla"](cu), ruido, rng); cu = g["contar"](asign)
    total, asign = g["ronda"](g["coste_tabla"](cu), 0.0, rng)
    if mejor is None or total < mejor[0]: mejor = (total, asign, cu)
total, asign, cu = mejor
rep = {k: c for k, c in cu.items() if sum(c.values()) >= 2}
acuerdo = sum(c.most_common(1)[0][1] for c in rep.values()); aparic = sum(sum(c.values()) for c in rep.values())
bien = sum(1 for k, c in cu.items() if c.most_common(1)[0][0] == verdad.get(k));
lin = [f"control positivo, semilla {SEED}: {sum(len(v) for v in tramos_sint.values())} grupos sintéticos (la carta real tiene 373)",
       f"consistencia (como en la carta real): {acuerdo}/{aparic} = {acuerdo/aparic:.2f}",
       f"grupos cuyo valor recuperado es el verdadero: {bien}/{len(cu)} = {bien/len(cu):.2f}"]
print("\n".join(lin)); (R / "resultados/control_alineacion_v3_carta42.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
