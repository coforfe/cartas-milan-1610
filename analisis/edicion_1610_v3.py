"""Edición: tabla v3 de la cifra de 1610 y salida línea a línea de las tres cartas.
  python3 -I analisis/edicion_1610_v3.py .
- Tabla v3 = valores del cotejo de las dos cartas con texto en claro (resultados/alineacion_v5_dos_cartas.txt): para cada grupo,
  el valor más frecuente sin contar nulos, si sale 2 o más veces o si el grupo solo aparece una vez; si no, el de la v2.
  Los grupos que el cotejo no ve conservan el valor de la v2 (o su marco).
- Medida (comprobado, no ciega para la v3): parecido letra a letra entre la carta 2 descifrada y la copia en claro del f. 296
  (difflib, cociente de letras que casan), con la tabla v2 sellada, con la v3 y con 200 tablas v2 barajadas.
Salidas: resultados/tabla_1610_v3.tsv, resultados/edicion_v3_cartas.txt, resultados/edicion_v3_medidas.json."""
import difflib, json, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
SEED = 20290049
R = Path(sys.argv[1]).resolve()
VOC = "aeiou"


def norm(w):
    w = unicodedata.normalize("NFD", w.replace("ñ", "n~")); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("n~", "ñ").lower().replace("ç", "z").replace("v", "u").replace("j", "i").replace("y", "i").replace("ss", "s")
    return re.sub(r"[^a-zñ]", "", w)


def limpio(x): return re.sub(r"\^.*|[?:~_]", "", x)


def marco(g):
    if not re.fullmatch(r"[A-Za-z]+", g): return None
    v = [c for c in g if c in VOC]
    return (re.sub(r"[aeiou]", "·", g, count=1), v[0]) if len(v) == 1 else None


def tabla_v2():
    k, mk = {}, {}
    for ln in (R / "resultados/tabla_1610_v2.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, org = ln.split("\t")[:3]
        if org.startswith("marco ("): mk[g] = norm(v.rstrip("·"))
        else: k[g] = norm(v)
    return k, mk


def cotejo_v5():
    t = (R / "resultados/alineacion_v5_dos_cartas.txt").read_text(encoding="utf-8").split("## tabla (valor: veces)\n")[1]
    out = {}
    for ln in t.strip().splitlines():
        g, vals = ln.split("\t")[:2]
        out[g] = Counter({v.rsplit(":", 1)[0]: int(v.rsplit(":", 1)[1]) for v in vals.split(", ")})
    return out


def hacer(k, mk):
    def valor(g):
        g = limpio(g)
        if g in k: return k[g]
        m = marco(g)
        return mk[m[0]] + m[1] if m and m[0] in mk else None
    return valor


def lineas(f):
    out = []
    for l in (R / f).read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#"):
            k, *gs = l.split(); out.append((k, [g for g in gs if g != ";" and limpio(g)]))
    return out


def claro_f296():
    txt = [l for l in (R / "resultados/claro_mss775_f296.txt").read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
    t = " ".join(txt)
    t = re.sub(r"<([^>]*)>", r"\1", t); t = re.sub(r"\[[^\]]*\]", "", t).replace("?", "").replace("Andres de Prada", "")
    t = t.replace("30", "treinta").replace("S. M", "su magestad").replace("V. S", "uuestra señoria")
    return norm(t)


def parecido(a, b): return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def main():
    rng = random.Random(SEED); k2, mk2 = tabla_v2(); v2 = hacer(k2, mk2); cot = cotejo_v5()
    k3, origen = dict(k2), {g: "v2" for g in k2}
    for g, c in sorted(cot.items()):
        if "?" in g: continue
        nn = [(v, n) for v, n in c.most_common() if v != "∅"]
        if not nn: continue
        v, n = nn[0]; tot = sum(x for _, x in nn)
        if n >= 2 or tot == 1 or g not in k2:
            k3[g] = norm(v.lstrip("#")); origen[g] = f"cotejo ({n} de {tot})" + (" palabra" if v.startswith("#") else "")
    v3 = hacer(k3, mk2)
    with open(R / "resultados/tabla_1610_v3.tsv", "w", encoding="utf-8") as f:
        f.write("# Tabla v3 (edición) de la cifra de 1610: cotejo de las dos cartas con texto en claro (alineación v5) + v2. analisis/edicion_1610_v3.py.\n")
        f.write("grupo\tvalor\torigen\n")
        for g in sorted(k3): f.write(f"{g}\t{k3[g]}\t{origen[g]}\n")
        for m, p in sorted(mk2.items()): f.write(f"{m}\t{p}·\tmarco (v2)\n")
    cartas = [("Carta 1, Mss/775 f. 294r-v", "resultados/transcripcion_v1_carta1.txt"),
              ("Carta 2, Mss/775 f. 298r-v", "resultados/transcripcion_v1_carta2.txt"),
              ("Carta de las imágenes 42-43, Mss/8695", "resultados/transcripcion_v1_mss8695_carta42.txt")]
    sal = []
    for tit, f in cartas:
        sal.append(f"## {tit}")
        for k, gs in lineas(f):
            sal.append(f"{k}  " + " ".join(v3(g) if v3(g) is not None else f"[{limpio(g)}]" for g in gs))
        sal.append("")
    (R / "resultados/edicion_v3_cartas.txt").write_text("\n".join(sal), encoding="utf-8")
    # medida con la copia del f. 296
    c2 = [g for k, gs in lineas("resultados/transcripcion_v1_carta2.txt") for g in gs]
    claro = claro_f296()
    def texto(f): return "".join(f(g) or "" for g in c2)
    m2, m3 = parecido(texto(v2), claro), parecido(texto(v3), claro)
    usados = sorted({limpio(g) for g in c2 if v2(g) is not None}); vals = [v2(g) for g in usados]; bar = []
    for _ in range(200):
        v = vals[:]; rng.shuffle(v); d = dict(zip(usados, v)); bar.append(parecido("".join(d.get(limpio(g), "") for g in c2), claro))
    bar.sort()
    res = {"semilla": SEED, "letras_copia": len(claro), "parecido_v2_sellada": round(m2, 3), "parecido_v3": round(m3, 3),
           "barajadas_max": round(bar[-1], 3), "barajadas_mediana": round(bar[100], 3), "grupos_v3": len(k3)}
    (R / "resultados/edicion_v3_medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
