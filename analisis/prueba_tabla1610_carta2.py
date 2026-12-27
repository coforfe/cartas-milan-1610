"""Prueba 2 (Milán): ¿lee la tabla v2 (tabla v1 del cotejo + lo sacado de la carta 1) la carta 2 del Mss/775 (f. 298r-v,
imágenes 301-302), la parte apartada, que no se ha usado para nada?
  python3 -I analisis/prueba_tabla1610_carta2.py . calibrar     -> controles; resultados/prueba2_calibracion.json
  python3 -I analisis/prueba_tabla1610_carta2.py . comprobar    -> carta 2;   resultados/prueba2_carta2.json
La fase «comprobar» lee resultados/transcripcion_v1_carta2.txt, que se hará DESPUÉS de sellar esta predicción, con las mismas
reglas de transcripción que la carta 1 y sin mirar la tabla mientras se copia.
  M1 cobertura = fracción de grupos de la carta 2 que tienen valor (tabla v2 o sus marcos);
  M2 nota      = log-probabilidad media por letra del texto que sale, con trigramas de letras del Quijote;
  barajadas    = 200 tablas con los mismos valores repartidos al azar entre los mismos grupos;
  M3 (secundaria, no decide) = M2 con la v2 menos M2 con la v1 más los marcos del cotejo (lo que se usó en la prueba 1):
                 ¿ayuda en texto nuevo lo que se sacó de la carta 1?
Marcas de la transcripción (? : ~ _) se quitan, como en la prueba 1."""
import json, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
SEED = 20290047
R = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]
VOC = "aeiou"


def norm(w):
    w = unicodedata.normalize("NFD", w.replace("ñ", "n~")); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("n~", "ñ").lower().replace("ç", "z").replace("v", "u").replace("j", "i").replace("y", "i").replace("ss", "s")
    return re.sub(r"[^a-zñ]", "", w)


def marco(g):
    if not re.fullmatch(r"[A-Za-z]+", g): return None
    v = [c for c in g if c in VOC]
    return (re.sub(r"[aeiou]", "·", g, count=1), v[0]) if len(v) == 1 else None


def tabla(nombre, solo_cotejo=False):
    k, mk = {}, {}
    for ln in (R / f"resultados/{nombre}").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        c = ln.split("\t"); g, v, org = c[0], c[1], c[2]
        if org.startswith("marco ("):
            if not solo_cotejo or org == "marco (cotejo)": mk[g] = norm(v.rstrip("·"))
        elif not solo_cotejo or org == "cotejo (v1)": k[g] = norm(v)
    return k, mk


def hacer_valor(k, mk):
    def valor(g):
        if g in k: return k[g]
        m = marco(g)
        return mk[m[0]] + m[1] if m and m[0] in mk else None
    return valor


def limpio(x): return re.sub(r"[?:~_]", "", x)


def leer():
    f = R / "resultados/transcripcion_v1_carta2.txt"
    return [limpio(x) for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#") for x in l.split()[1:]
            if limpio(x)]


def modelo():
    t = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    t = norm(t[t.find("En un lugar de la Mancha"):])
    tri, bi = Counter(t[i:i+3] for i in range(len(t)-2)), Counter(t[i:i+2] for i in range(len(t)-1))
    A = 28
    def lp(a, b, c): return math.log((tri[a+b+c] + 0.1) / (bi[a+b] + 0.1 * A))
    return lp, t


def nota(tokens, valor, lp):
    s = n = 0; seg = ""
    for t in tokens + [None]:
        v = valor(t) if t is not None else None
        if v is None:
            for i in range(2, len(seg)): s += lp(seg[i-2], seg[i-1], seg[i]); n += 1
            seg = ""
        else: seg += v
    return s / n if n else -99.0


def cobertura(tokens, valor): return sum(valor(t) is not None for t in tokens) / len(tokens)


def barajar(tokens, valor, lp, rng, veces=200):
    usados = sorted({t for t in tokens if valor(t) is not None}); vals = [valor(t) for t in usados]; out = []
    for _ in range(veces):
        v = vals[:]; rng.shuffle(v); kk = dict(zip(usados, v)); out.append(nota(tokens, kk.get, lp))
    return sorted(out)


def cifrar_control(grupos, valor, texto, rng, n):
    inv = {}
    for g in grupos:
        v = valor(g)
        if v: inv.setdefault(v, []).append(g)
    vals = sorted(inv, key=lambda v: (-len(v), v)); out, i = [], 0
    while len(out) < n and i < len(texto):
        for v in vals:
            if texto.startswith(v, i): out.append(rng.choice(inv[v])); i += len(v); break
        else: out.append("Ø"); i += 1
    return out


def main():
    rng = random.Random(SEED); k, mk = tabla("tabla_1610_v2.tsv"); valor = hacer_valor(k, mk)
    k1, mk1 = tabla("tabla_1610_v2.tsv", solo_cotejo=True); valor1 = hacer_valor(k1, mk1)
    lp, q = modelo()
    grupos = sorted(set(k) | {m.replace("·", v) for m in mk for v in VOC})
    if FASE == "calibrar":
        n = 324                      # largo de la carta 1; el de la carta 2 no se conoce aún
        res = {"semilla": SEED, "grupos_supuestos": n, "grupos_en_tabla": len(k), "marcos": len(mk), "positivo": [], "negativo": []}
        for j in range(5):
            ini = rng.randrange(100000, len(q) - 5000)
            pos = cifrar_control(grupos, valor, q[ini:], rng, n); b = barajar(pos, valor, lp, rng)
            res["positivo"].append({"cobertura": round(cobertura(pos, valor), 3), "nota": round(nota(pos, valor, lp), 3),
                                    "nota_v1_cotejo": round(nota(pos, valor1, lp), 3),
                                    "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3)})
            neg = [rng.choice(grupos) for _ in range(n)]; b = barajar(neg, valor, lp, rng)
            res["negativo"].append({"nota": round(nota(neg, valor, lp), 3), "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3)})
        (R / "resultados/prueba2_calibracion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        pred = json.loads((R / "resultados/prueba2_prediccion.json").read_text(encoding="utf-8"))
        tok = leer(); b = barajar(tok, valor, lp, rng); m1, m2 = cobertura(tok, valor), nota(tok, valor, lp)
        m2v1 = nota(tok, valor1, lp)
        res = {"grupos": len(tok), "M1_cobertura": round(m1, 3), "M2_nota": round(m2, 3),
               "barajadas_max": round(b[-1], 3), "barajadas_mediana": round(b[100], 3),
               "M2_v1_cotejo": round(m2v1, 3), "M3_mejora_v2": round(m2 - m2v1, 3),
               "sin_valor": sorted({t for t in tok if valor(t) is None}),
               "superada": m1 >= pred["M1_minimo"] and m2 > b[-1], "refutada": m1 < pred["M1_refuta"] or m2 <= b[100],
               "lectura": " ".join(valor(t) if valor(t) is not None else f"[{t}]" for t in tok)}
        (R / "resultados/prueba2_carta2.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps({x: y for x, y in res.items() if x != "lectura"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
