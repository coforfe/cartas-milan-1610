"""Tabla v2 de la cifra de 1610 (edición): la tabla v1 sellada, sin tocar, más lo que se puede sacar de la carta 1 del Mss/775.
  python3 -I analisis/tabla_1610_v2.py .
Usa la carta de las imágenes 42-43 del Mss/8695 (ya casada con su texto en claro en la v1) y la carta 1 del Mss/775.
NO usa la carta 2 (reserva), que no está transcrita.

Reglas, decididas antes de ejecutarlo (segundo intento: el primero, con todos los valores libres y palabras como candidatas,
llenaba los huecos de «que», «como», «cho»; se descartó sin usarlo):
  1. Todos los valores de la v1 (cotejo con el texto en claro) se conservan tal cual.
  2. Marcos del cotejo: un grupo de letras con una sola vocal vale «consonante del marco + su vocal», con los marcos que el cotejo
     da al menos dos veces (J·=s, b·=p, cl·=t, f·l=l, m·l=vocal sola).
  3. Ajuste: los grupos sin valor que salen 2 o más veces en las dos cartas (y los marcos nuevos con 2 o más apariciones) toman la
     letra o sílaba (consonante + vocal) que más acerca el texto al castellano: log-probabilidad de trigramas del Quijote más
     una constante H por letra (la entropía media del modelo), para no premiar valores largos ni cortos. Sin palabras.
     Los que salen una sola vez se quedan sin valor.
  4. Control positivo, antes de mirar el resultado real: castellano del Quijote cifrado con la misma tabla, en el que los grupos
     ajustables reciben valores verdaderos al azar; se borran y se recuperan con el mismo método (10 repeticiones).
     Se informa la fracción de apariciones recuperadas. Si baja de 0,5, la v2 se queda en reglas 1 y 2 (sin ajuste).
Salidas: resultados/tabla_1610_v2.tsv, resultados/tabla_1610_v2_informe.txt."""
import math, random, re, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
SEED = 20290046
ARRANQUES, REPES, MINIMO = 4, 10, 0.5
R = Path(sys.argv[1]).resolve()
VOC = "aeiou"
CONS = ["b", "c", "d", "f", "g", "h", "l", "m", "n", "p", "r", "s", "t", "x", "z", "ñ", "qu", "ll", "ch"]
LETRAS = list("abcdefghilmnopqrstuxzñ")
CAND_G = LETRAS + [c + v for c in CONS for v in VOC]
CAND_M = [""] + CONS


def norm(w):
    w = unicodedata.normalize("NFD", w.replace("ñ", "n~")); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("n~", "ñ").lower().replace("ç", "z").replace("v", "u").replace("j", "i").replace("y", "i").replace("ss", "s")
    return re.sub(r"[^a-zñ]", "", w)


def modelo():
    t = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    t = norm(t[t.find("En un lugar de la Mancha"):])
    tri, bi = Counter(t[i:i+3] for i in range(len(t)-2)), Counter(t[i:i+2] for i in range(len(t)-1))
    A = 28; cache = {}
    def lp(a, b, c):
        k = a + b + c
        if k not in cache: cache[k] = math.log((tri[k] + 0.1) / (bi[a+b] + 0.1 * A))
        return cache[k]
    muestra = t[200000:300000]
    H = -sum(lp(muestra[i-2], muestra[i-1], muestra[i]) for i in range(2, len(muestra))) / (len(muestra) - 2)
    return lp, H, t


def limpio(x): return re.sub(r"[?:~_]", "", x)
def tok42(x): return re.sub(r"\^.*|_$|=$", "", x)


def cartas():
    c1 = [limpio(x) for l in (R / "resultados/transcripcion_v1_carta1.txt").read_text(encoding="utf-8").splitlines()
          if l.strip() and not l.startswith("#") for x in l.split()[1:] if limpio(x)]
    c42 = [tok42(x) for l in (R / "resultados/transcripcion_v1_mss8695_carta42.txt").read_text(encoding="utf-8").splitlines()
           if l.strip() and not l.startswith("#") for x in l.split()[1:] if x != ";"]
    return c1, c42


def tabla_v1():
    k = {}
    for ln in (R / "resultados/tabla_1610_v1.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, n, tot, tipo = ln.split("\t"); k[g] = (norm(v), int(n), tipo)
    return k


def marco(g):
    if not re.fullmatch(r"[A-Za-z]+", g): return None
    v = [c for c in g if c in VOC]
    return (re.sub(r"[aeiou]", "·", g, count=1), v[0]) if len(v) == 1 else None


def marcos_cotejo(v1):
    votos = defaultdict(Counter)
    for g, (v, n, tipo) in v1.items():
        m = marco(g)
        if m and tipo != "palabra" and v.endswith(m[1]): votos[m[0]][v[:-1]] += n
    return {mk: c.most_common(1)[0][0] for mk, c in votos.items() if c.most_common(1)[0][1] >= 2}


class Problema:
    """Fijos (grupo -> valor), unidades libres ('g', grupo) o ('m', marco), y textos (listas de grupos)."""
    def __init__(self, textos, fijos, marcos_fijos, unidades, lp, H):
        self.fijos, self.mf, self.us, self.lp, self.H = fijos, marcos_fijos, unidades, lp, H
        self.segs, cur = [], []
        for t in textos:
            for g in t + [None]:
                if g is None or not self.tiene(g):
                    if cur: self.segs.append(cur)
                    cur = []
                else: cur.append(g)
        self.afecta = defaultdict(set)
        for i, s in enumerate(self.segs):
            for g in s:
                u = self.unidad(g)
                if u: self.afecta[u].add(i)

    def unidad(self, g):
        if g in self.fijos: return None
        if ("g", g) in self.us: return ("g", g)
        m = marco(g)
        if m and m[0] not in self.mf and ("m", m[0]) in self.us: return ("m", m[0])
        return None

    def tiene(self, g):
        return g in self.fijos or self.unidad(g) is not None or (marco(g) is not None and marco(g)[0] in self.mf)

    def valor(self, g, a):
        if g in self.fijos: return self.fijos[g]
        m = marco(g)
        if m and m[0] in self.mf: return self.mf[m[0]] + m[1]
        u = self.unidad(g)
        if u is None: return None
        return a[u] if u[0] == "g" else a[u] + m[1]

    def nota_seg(self, s, a):
        t = "".join(self.valor(g, a) for g in s)
        return sum(self.lp(t[i-2], t[i-1], t[i]) + self.H for i in range(2, len(t)))

    def ajustar(self, rng):
        us = sorted(self.us); mejor, mn = None, -1e18
        for _ in range(ARRANQUES):
            a = {u: rng.choice(self.us[u]) for u in us}
            for vuelta in range(30):
                cambios = 0; orden = us[:]; rng.shuffle(orden)
                for u in orden:
                    ss = [self.segs[i] for i in sorted(self.afecta[u])]; base = a[u]; bv, bs = base, None
                    for v in self.us[u]:
                        a[u] = v; sc = sum(self.nota_seg(s, a) for s in ss)
                        if bs is None or sc > bs + 1e-9: bv, bs = v, sc
                    a[u] = bv; cambios += bv != base
                if not cambios: break
            n = sum(self.nota_seg(s, a) for s in self.segs)
            if n > mn: mejor, mn = dict(a), n
        return mejor


def preparar(c1, c42, v1, mf):
    fijos = {g: v for g, (v, n, t) in v1.items()}
    cuenta = Counter(c1 + c42); us = {}
    for g in sorted(cuenta):
        if g in fijos or re.fullmatch(r"\d{3}", g) or not re.fullmatch(r"[A-Za-z0-9ñ]+", g): continue
        m = marco(g)
        if m and m[0] in mf: continue
        if m:
            n = sum(c for h, c in cuenta.items() if h not in fijos and marco(h) and marco(h)[0] == m[0])
            if n >= 2: us[("m", m[0])] = CAND_M
        elif cuenta[g] >= 2: us[("g", g)] = CAND_G
    return fijos, us


def cifrar(texto, inv, rng, n):
    vals = sorted(inv, key=lambda v: (-len(v), v)); out, i = [], 0
    while len(out) < n and i < len(texto):
        for v in vals:
            if texto.startswith(v, i): out.append(rng.choice(inv[v])); i += len(v); break
        else: out.append("Ø"); i += 1
    return out


def main():
    lp, H, q = modelo(); c1, c42 = cartas(); v1 = tabla_v1(); mf = marcos_cotejo(v1); rng = random.Random(SEED)
    fijos, us = preparar(c1, c42, v1, mf)
    inf = [f"semilla {SEED}; H = {H:.3f}; marcos del cotejo: " + ", ".join(f"{k}={v}·" for k, v in sorted(mf.items())),
           f"unidades a ajustar ({len(us)}): " + ", ".join(u[1] for u in sorted(us)), "", "## control positivo"]
    # control: los grupos de las unidades reciben valores verdaderos al azar; castellano cifrado con fijos + marcos + esos
    recs = []
    for r in range(REPES):
        verdad = {u: rng.choice(us[u]) for u in sorted(us)}
        tmp = Problema([], fijos, mf, us, lp, H)
        grupos = sorted(set(fijos) | {g for g in set(c1 + c42) if tmp.tiene(g)} | {u[1].replace("·", v) for u in us if u[0] == "m" for v in VOC})
        inv = defaultdict(list)
        for g in grupos:
            p2 = Problema([], fijos, mf, us, lp, H); val = p2.valor(g, verdad) if p2.tiene(g) else None
            if val: inv[val].append(g)
        ini = rng.randrange(100000, len(q) - 20000)
        t1 = cifrar(q[ini:], inv, rng, len(c1)); t2 = cifrar(q[ini + 5000:], inv, rng, len(c42))
        p = Problema([t1, t2], fijos, mf, us, lp, H); a = p.ajustar(rng)
        ok = tot = 0
        for t in (t1, t2):
            for g in t:
                u = p.unidad(g)
                if u: tot += 1; ok += a[u] == verdad[u]
        recs.append(ok / tot if tot else 0); inf.append(f"repetición {r}: apariciones recuperadas {ok}/{tot} = {recs[-1]:.2f}")
        print(inf[-1], flush=True)
    med = sorted(recs)[len(recs) // 2]
    inf.append(f"mediana {med:.2f} (mínimo exigido {MINIMO})")
    usar = med >= MINIMO
    inf.append("se usa el ajuste" if usar else "NO se usa el ajuste: la v2 queda en la v1 más los marcos del cotejo")
    p = Problema([c1, c42], fijos, mf, us if usar else {}, lp, H); a = p.ajustar(rng) if usar else {}
    filas = []
    for g in sorted(set(c1 + c42)):
        v = p.valor(g, a) if p.tiene(g) else None
        if v is None: continue
        org = "cotejo (v1)" if g in fijos else ("marco del cotejo" if marco(g) and marco(g)[0] in mf else "ajustado con las dos cartas")
        filas.append((g, v, org, c1.count(g), c42.count(g)))
    with open(R / "resultados/tabla_1610_v2.tsv", "w", encoding="utf-8") as f:
        f.write(f"# Tabla v2 (edición) de la cifra de Felipe III a Fuentes, 1610. analisis/tabla_1610_v2.py, semilla {SEED}. No usa la carta 2 (reserva).\n")
        f.write("# Las filas de tipo «marco» valen para cualquier grupo de letras con ese marco (· = la vocal del grupo, que se conserva).\n")
        f.write("grupo\tvalor\torigen\tveces_carta1\tveces_carta42\n")
        for r_ in filas: f.write("\t".join(map(str, r_)) + "\n")
        for mk, pr in sorted(mf.items()): f.write(f"{mk}\t{pr}·\tmarco (cotejo)\t\t\n")
        for u in sorted(us):
            if usar and u[0] == "m": f.write(f"{u[1]}\t{a[u]}·\tmarco (ajustado)\t\t\n")
    def media(t, f):
        s = n = 0; seg = ""
        for g in t + [None]:
            v = f(g) if g is not None else None
            if v is None:
                s += sum(lp(seg[i-2], seg[i-1], seg[i]) for i in range(2, len(seg))); n += max(len(seg) - 2, 0); seg = ""
            else: seg += v
        return s / n if n else 0
    pv1 = Problema([c1], fijos, mf, {}, lp, H)
    inf += ["", "## resultado", f"cobertura carta 1: v1+marcos {sum(pv1.tiene(g) for g in c1)/len(c1):.3f}  v2 {sum(p.tiene(g) for g in c1)/len(c1):.3f}",
            f"nota media carta 1: v1+marcos {media(c1, lambda g: pv1.valor(g, {}) if pv1.tiene(g) else None):.3f}  "
            f"v2 {media(c1, lambda g: p.valor(g, a) if p.tiene(g) else None):.3f}",
            "valores ajustados: " + ", ".join(f"{u[1]}={a[u]}{'·' if u[0] == 'm' else ''}" for u in sorted(a)), "", "## carta 1 con la v2"]
    for l in (R / "resultados/transcripcion_v1_carta1.txt").read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#"):
            k, *gs = l.split()
            inf.append(k + "  " + " ".join((p.valor(limpio(x), a) if p.tiene(limpio(x)) else f"[{limpio(x)}]") for x in gs if limpio(x)))
    (R / "resultados/tabla_1610_v2_informe.txt").write_text("\n".join(inf) + "\n", encoding="utf-8")
    print("\n".join(inf[:2] + inf[-28:-20]))


if __name__ == "__main__":
    main()
