"""Prueba 1 (Milán): ¿lee la tabla v1, sacada solo de la carta de las imágenes 42-43 del Mss/8695 y su texto en claro,
la carta 1 del Mss/775 (f. 294r-v), que no se usó para sacarla?
  python3 -I analisis/prueba_tabla1610_carta1.py . calibrar     -> controles; resultados/prueba1_calibracion.json
  python3 -I analisis/prueba_tabla1610_carta1.py . comprobar    -> carta 1;   resultados/prueba1_carta1.json
  M1 cobertura = fracción de grupos de la carta 1 que tienen valor (tabla v1 o regla de marcos);
  M2 nota      = log-probabilidad media por letra del texto que sale, con trigramas de letras del Quijote
                 (lo que no tiene valor corta el texto);
  barajadas    = 200 tablas con los mismos valores repartidos al azar entre los mismos grupos.
La carta 2 (reserva) no se toca. Marcas de la transcripción (? : ~ _) se quitan, decidido antes de mirar.
Predicción sellada en resultados/prueba1_prediccion.json antes de la fase «comprobar»."""
import json, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
SEED = 20290045
R = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]


def norm(w):
    w = unicodedata.normalize("NFD", w.replace("ñ", "n~")); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("n~", "ñ").lower().replace("ç", "z").replace("v", "u").replace("j", "i").replace("y", "i").replace("ss", "s")
    return re.sub(r"[^a-zñ]", "", w)


def tabla():
    k = {}
    for ln in (R / "resultados/tabla_1610_v1.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v = ln.split("\t")[:2]; k[g] = norm(v)
    return k


def marco(g):
    m = re.fullmatch(r"J([aeiou])", g) or re.fullmatch(r"b([aeiou])", g)
    if m: return ("s" if g[0] == "J" else "p") + m.group(1)
    m = re.fullmatch(r"f([aeiou])l", g)
    if m: return "l" + m.group(1)
    m = re.fullmatch(r"cl([aeiou])", g)
    if m: return "t" + m.group(1)
    return None


def valor(g, k):
    return k[g] if g in k else marco(g)


def limpio(x): return re.sub(r"[?:~_]", "", x)


def leer():
    f = R / "resultados/transcripcion_v1_carta1.txt"
    return [limpio(x) for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#") for x in l.split()[1:]
            if limpio(x)]


def modelo():
    t = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    t = norm(t[t.find("En un lugar de la Mancha"):])
    tri, bi = Counter(t[i:i+3] for i in range(len(t)-2)), Counter(t[i:i+2] for i in range(len(t)-1))
    A = 28
    def lp(a, b, c): return math.log((tri[a+b+c] + 0.1) / (bi[a+b] + 0.1 * A))
    return lp, t


def nota(tokens, k, lp, f=valor):
    s = n = 0; seg = ""
    for t in tokens + [None]:
        v = f(t, k) if t is not None else None
        if v is None:
            for i in range(2, len(seg)): s += lp(seg[i-2], seg[i-1], seg[i]); n += 1
            seg = ""
        else: seg += v
    return s / n if n else -99.0


def cobertura(tokens, k): return sum(valor(t, k) is not None for t in tokens) / len(tokens)


def barajar(tokens, k, lp, rng, veces=200):
    usados = sorted({t for t in tokens if valor(t, k) is not None}); vals = [valor(t, k) for t in usados]; out = []
    for _ in range(veces):
        v = vals[:]; rng.shuffle(v); kk = dict(zip(usados, v))
        out.append(nota(tokens, kk, lp, f=lambda t, d: d.get(t)))
    return sorted(out)


def cifrar_control(k, texto, rng, n):
    inv = {}
    for t, v in sorted(k.items()):
        if v: inv.setdefault(v, []).append(t)
    vals = sorted(inv, key=len, reverse=True); out, i = [], 0
    while len(out) < n and i < len(texto):
        for v in vals:
            if texto.startswith(v, i): out.append(rng.choice(inv[v])); i += len(v); break
        else: out.append("Ø"); i += 1      # letra sin grupo: signo sin valor
    return out


def main():
    rng = random.Random(SEED); k = tabla(); lp, q = modelo()
    if FASE == "calibrar":
        n = len(leer()); res = {"semilla": SEED, "grupos_carta1": n, "grupos_en_tabla": len(k), "positivo": [], "negativo": []}
        for j in range(5):
            ini = rng.randrange(100000, len(q) - 5000)
            pos = cifrar_control(k, q[ini:], rng, n); b = barajar(pos, k, lp, rng)
            res["positivo"].append({"cobertura": round(cobertura(pos, k), 3), "nota": round(nota(pos, k, lp), 3),
                                    "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3)})
            neg = [rng.choice(sorted(k)) for _ in range(n)]; b = barajar(neg, k, lp, rng)
            res["negativo"].append({"nota": round(nota(neg, k, lp), 3), "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3)})
        (R / "resultados/prueba1_calibracion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        pred = json.loads((R / "resultados/prueba1_prediccion.json").read_text(encoding="utf-8"))
        tok = leer(); b = barajar(tok, k, lp, rng); m1, m2 = cobertura(tok, k), nota(tok, k, lp)
        res = {"grupos": len(tok), "M1_cobertura": round(m1, 3), "M2_nota": round(m2, 3),
               "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3),
               "sin_valor": sorted({t for t in tok if valor(t, k) is None}),
               "superada": m1 >= pred["M1_minimo"] and m2 > b[-1], "refutada": m1 < pred["M1_refuta"] or m2 <= b[100],
               "lectura": " ".join(valor(t, k) if valor(t, k) is not None else f"[{t}]" for t in tok)}
        (R / "resultados/prueba1_carta1.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps({x: y for x, y in res.items() if x != "lectura"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
