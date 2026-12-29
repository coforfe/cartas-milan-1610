"""Edición v7 de la cifra de 1610: tabla v6b con once valores y la regla de las marcas, sobre las copias nuevas (carta 1, consenso v3; carta 2, v3).
  python3 -I analisis/edicion_1610_v7.py .   -> resultados/tabla_1610_v7.tsv, resultados/edicion_v7_cartas.txt, resultados/edicion_v7_medidas.json
Regla de las marcas (Brice Dudout, 23-XII-2026, en Cyphersolver `anover1610/contributor_dudout_bne8695`, de cartas del rey con copia en claro):
  rasgo encima (~) o subrayado (_) = signo nulo, sale ∅; dos puntos (:) = signo doble (nn, cc, aa…; en «68:» de compañía, nn = ñ); «S:» = qui.
  Aquí se comprueba en la carta 2 con su copia del f. 296, que no se usó para sacarla.
Es edición, no prueba. No se cambia ninguna tabla anterior."""
import difflib, importlib.util, json, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.argv = [sys.argv[0], str(R)]
def carga(n, f):
    s = importlib.util.spec_from_file_location(n, R / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V6 = carga("v6", "analisis/edicion_1610_v6.py"); E = V6.E; C = carga("cmp", "analisis/comparar_lectores_carta1.py")
CAMBIOS = [("11", "b", "clave publicada, grado C («poblasen» en f. 40); carta 1: en nombre"),
           ("12", "c", "clave publicada, grado M; carta 1: protección. El «12» de nuestra copia de f. 40 que daba b es un 11 en la de Dudout"),
           ("3", "s", "Cyphersolver, carta 2 con su copia en claro: Carlos; carta 1: todos los avisos"),
           ("bu", "pu", "clave publicada, grado C («apurándolo», «pues» en f. 40)"),
           ("bru", "como", "clave publicada, grado M; carta 2 con su copia: «como lo merece», «como más»"),
           ("gel#", "manda", "clave publicada, gel = manda, grado M; no se sabe qué añaden los dos trazos cruzados (inferido)"),
           ("hilp", "ordena", "inferido: hil = orden (grado C) y el signo pegado añade a, como gli/glip = ningún/ninguna"),
           ("gli", "ningun", "inferido: glip = ninguna en la clave publicada (grado C); carta 1: por ningún caso"),
           ("pun", "Rey de Francia", "clave publicada, grado C; «defrancia» era un resto del cotejo automático"),
           ("60", "o", "clave publicada, grado C. El «po» de nuestra tabla v4 era un error de copia: en las fotos pone bo en los doce sitios mirados (cartas 1, 2, 42 y 16)"),
           ("lo", "prevencion", "clave publicada, grado C («las [lo]es que» en f. 40); en la carta 1 no encaja y no se lee")]


def leer_tabla(f):
    k, mk, org = {}, {}, {}
    for ln in (R / f).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, o = ln.split("\t")[:3]
        if o.startswith("marco"): mk[g] = E.norm(v.rstrip("·"))
        else: k[g], org[g] = v, o
    return k, mk, org


def hacer(k, mk, marcas=True):
    f0 = E.hacer(k, mk)
    ant = [""]
    def f(g):
        v, ant[0] = f1(g, ant[0]), C.base(g); return v
    def f1(g, a):
        b = C.base(g); b = b[0].upper() + b[1:] if len(b) == 2 and b[0] == "j" else b
        if marcas and ("~" in g or "_" in g): return "∅"
        if g.startswith("S:"): return "qui"
        v = k[b] if b in k else f0(b)
        if v and marcas and ":" in g: v = ("ñi" if a == "ba" else "ni ni") if (b, v) == ("68", "ni") else v[0] + v if len(v) > 1 and v[0] not in "aeiou" else v + v
        return v
    return f


def main():
    k6, mk, org = leer_tabla("resultados/tabla_1610_v6b.tsv"); k = dict(k6)
    for g, v, o in CAMBIOS: org[g] = o + f" (v6b: {k6.get(g, 'sin valor')})"; k[g] = v
    with open(R / "resultados/tabla_1610_v7.tsv", "w", encoding="utf-8") as h:
        h.write("# Tabla v7 (edición) de la cifra de 1610: v6b con once valores. Marcas: ~ o _ = nulo; : = signo doble; S: = qui. analisis/edicion_1610_v7.py.\ngrupo\tvalor\torigen\n")
        for g in sorted(k): h.write(f"{g}\t{k[g]}\t{org[g]}\n")
        for m, p in sorted(mk.items()): h.write(f"{m}\t{p}·\tmarco (v2)\n")
    f296 = E.claro_f296(); txt = lambda fn, f: "".join(E.norm((f(g) or "").replace("∅", "")) for gs in C.leer(fn).values() for g in gs if g != "¶")
    T2, T3 = "resultados/transcripcion_v2_carta2.txt", "resultados/transcripcion_v3_carta2.txt"
    med = {"carta 2 frente a f. 296 (parecido)": {n: round(E.parecido(txt(fn, f), f296), 4) for n, fn, f in (
        ("copia v2, tabla v6b", T2, hacer(k6, mk, False)), ("copia v3, tabla v6b", T3, hacer(k6, mk, False)), ("copia v3, tabla v7 sin marcas", T3, hacer(k, mk, False)),
        ("copia v3, tabla v7 con marcas", T3, hacer(k, mk)))}}
    f = hacer(k, mk); sal = []
    for tit, fn in (("Carta 1, Mss/775 f. 294r-v (consenso v3)", "resultados/transcripcion_v3_carta1.txt"), ("Carta 2, Mss/775 f. 298r-v (transcripción v3)", T3)):
        sal.append(f"## {tit}")
        for kk, gs in C.leer(fn).items(): sal.append(f"{kk}  " + " ".join(f(g) if f(g) is not None else f"[{C.base(g)}]" for g in gs if g != "¶"))
        sal.append("")
    (R / "resultados/edicion_v7_cartas.txt").write_text("# ∅ = signo anulado por el secretario (rasgo encima o subrayado); [x] = sin valor. analisis/edicion_1610_v7.py\n" + "\n".join(sal), encoding="utf-8")
    (R / "resultados/edicion_v7_medidas.json").write_text(json.dumps(med, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(med, ensure_ascii=False, indent=1)); print("\n".join(sal))


if __name__ == "__main__": main()
