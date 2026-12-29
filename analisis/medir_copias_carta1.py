"""¿Da la copia de consenso (v3) de la carta 1 un texto más castellano que las anteriores, con la misma clave y sin cambiarla?
  python3 -I analisis/medir_copias_carta1.py .   -> resultados/medida_copias_carta1.json
Dos claves fijas, anteriores a la segunda lectura: la publicada (Garvía García, Bauchau, Dudout; Cyphersolver `anover1610`, copia local) y nuestra
tabla v6b. Medidas: cobertura y nota (log-probabilidad por letra con trigramas del Quijote; más cerca de cero, mejor), y la mejor de 200 claves
barajadas. Con y sin la regla de las marcas que publicó Brice Dudout el 23-XII-2026, sacada de otras cartas con copia en claro: rasgo encima
o subrayado = signo nulo; dos puntos = signo doble (en «S:», que = qui). La clave v6b se ajustó en parte con esta carta (copia A): si algo
favorece, es a la copia A. Es una medida, no una prueba sellada.
Segunda medida, añadida después de ver que la de trigramas no distingue «les» de «los»: nota por palabras = mejor partición del texto en palabras del
Quijote (log-probabilidad de cada palabra, por letra; una letra suelta sin palabra cuesta 12). Se dan las dos."""
import importlib.util, json, math, random, re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); SEED = 20290065
sys.argv = [sys.argv[0], str(R), "calibrar"]
def carga(n, f):
    s = importlib.util.spec_from_file_location(n, R / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P = carga("p1", "analisis/prueba_tabla1610_carta1.py"); C = carga("cmp", "analisis/comparar_lectores_carta1.py")


def clave(f, col):
    k = {}
    for l in (R / f).read_text(encoding="utf-8").splitlines():
        c = l.split("\t")
        if l.startswith("#") or len(c) < 2 or c[0] in ("grupo", "group") or "·" in c[0]: continue
        k.setdefault(c[0], "" if "nula" in c[1] else P.norm(c[1]))
    return k


def valor(g, k, reglas):
    b = C.base(g)
    if reglas:
        if "~" in g or "_" in g: return ""
        if g.startswith("S:"): return "qui"
    v = k.get(b, k.get(b[0].upper() + b[1:] if b[0] == "j" else b))
    if v is None: v = P.marco("J" + b[1:] if b[0] == "j" else b)
    if v and reglas and ":" in g: v = v[0] + v if len(v) > 1 and v[0] not in "aeiou" else v + v
    return v


def lexico(q0):
    from collections import Counter
    q0 = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8"); q0 = q0[q0.find("En un lugar de la Mancha"):]
    c = Counter(P.norm(w) for w in re.findall(r"[^\W\d_]+", q0)); c.pop("", None); n = sum(c.values())
    return {w: math.log(v / n) for w, v in c.items() if v >= 3 and (len(w) > 1 or w in "aeoui")}


def palabras(tok, k, f, lx):
    segs, s = [], ""
    for t in tok + [None]:
        v = f(t, k) if t is not None else None
        if v is None: segs.append(s); s = ""
        else: s += v
    tot = n = 0
    for s in segs:
        b = [0.0] + [-1e9] * len(s)
        for i in range(1, len(s) + 1):
            b[i] = max([b[i - 1] - 12] + [b[j] + lx[s[j:i]] for j in range(max(0, i - 16), i) if s[j:i] in lx])
        tot += b[-1]; n += len(s)
    return tot / n


def main():
    lp, q0 = P.modelo(); lx = lexico(q0); res = {"semilla": SEED, "medidas": []}
    for nk, fk in (("publicada (anover1610)", "datos/raw/cyphersolver_anover1610/key.tsv"), ("v6b", "resultados/tabla_1610_v6b.tsv")):
        k = clave(fk, 1)
        for nc, fc in (("A v1", "transcripcion_v1_carta1.txt"), ("A v2", "transcripcion_v2_carta1.txt"), ("B", "transcripcion_v1_carta1_lectorB.txt"), ("consenso v3", "transcripcion_v3_carta1.txt")):
            tok = [g for gs in C.leer("resultados/" + fc).values() for g in gs if g != "¶"]
            for reg in (False, True):
                f = lambda t, d: valor(t, d, reg)
                usados = sorted({C.base(t) for t in tok if C.base(t) in k}); rng = random.Random(SEED); b, bw = [], []
                for _ in range(200):
                    v = [k[u] for u in usados]; rng.shuffle(v); kk = {**k, **dict(zip(usados, v))}; b.append(P.nota(tok, kk, lp, f)); bw.append(palabras(tok, kk, f, lx))
                res["medidas"].append({"clave": nk, "copia": nc, "regla_marcas": reg, "grupos": len(tok),
                                       "cobertura": round(sum(f(t, k) is not None for t in tok) / len(tok), 3), "nota": round(P.nota(tok, k, lp, f), 3), "mejor_barajada": round(max(b), 3),
                                       "nota_palabras": round(palabras(tok, k, f, lx), 3), "mejor_barajada_palabras": round(max(bw), 3)})
                print(res["medidas"][-1])
    (R / "resultados/medida_copias_carta1.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__": main()
