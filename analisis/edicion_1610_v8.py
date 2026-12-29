"""Edición v8 de la cifra de 1610: tabla v7 con seis valores nuevos y la carta 2 leída sobre la copia de consenso (v4).
  python3 -I analisis/edicion_1610_v8.py .   -> resultados/tabla_1610_v8.tsv, resultados/edicion_v8_carta2.txt, resultados/edicion_v8_medidas.json
Es edición, no prueba: todo se decidió después de la medida sellada (resultados/medida_copias_carta2.json) y con la copia en claro delante.
MARCAS_QUE_NO_ANULAN: seis grupos que el lector de las marcas da con «rasgo encima» y cuyo valor pide la copia en claro. En yi (dos veces) y mil el
rasgo está donde va el punto de la i; en hol es un lazo pegado al palo de la l; en e, un gancho; en 35, una coma. Los que sí anulan (o no estorban) son
la tilde de 30, el rasgo en T de pan y 40 y los subrayados. La regla de Brice Dudout queda igual; lo que se precisa es qué cuenta como rasgo.
Se dan las medidas con la copia en claro v1 (la de la prueba) y con la v2 (corregida tras una segunda lectura de esa página)."""
import importlib.util, json, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.argv = [sys.argv[0], str(R)]
def carga(n, f):
    s = importlib.util.spec_from_file_location(n, R / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V7 = carga("v7", "analisis/edicion_1610_v7.py"); M = carga("m1", "analisis/medir_copias_carta1.py"); E, C = V7.E, V7.C
CAMBIOS = [("99", "assi", "clave publicada, grado C; carta 2 con su copia: «y assí le podrá». El «po» venía de un cotejo nuestro (v2)"),
           ("d", "mo", "Cyphersolver (roca1610); carta 2 con su copia, dos de dos: próximo, mostráis"),
           ("lt", "trate", "inferido: carta 2 con su copia, un solo sitio (24 lt = «trate»); no se explica el 24 (h) de delante"),
           ("ho", "ocasion", "inferido: carta 2 con su copia, un solo sitio: hasta otra ocasión"),
           ("po", "quando", "inferido: carta 2 con su copia, un solo sitio y pegado al pliegue: quando se[pa]"),
           ("fun", "merced", "inferido: carta 2 con su copia, un solo sitio: «será la merced que os mandaré hacer». La copia A leía hin, que en la clave publicada es «para que» y aquí no encaja")]
QUITA = {"136": "error de copia nuestro: en la foto pone 156, Francia"}
MARCAS_QUE_NO_ANULAN = {"yi~", "mil~", "hol~", "e~", "35~"}


def claro(f):
    p = R / "resultados/claro_mss775_f296.txt"
    if f == p.name: return E.claro_f296()
    viejo, E.R = E.R, None                                      # la misma limpieza de la v3, sobre otro archivo
    class D:
        def __truediv__(self, _): return R / "resultados" / f
    E.R = D()
    try: return E.claro_f296()
    finally: E.R = viejo


def main():
    k7, mk, org = V7.leer_tabla("resultados/tabla_1610_v7.tsv"); k = dict(k7)
    for g, v, o in CAMBIOS: org[g] = o + f" (v7: {k7.get(g, 'sin valor')})"; k[g] = v
    for g in QUITA: k.pop(g, None)
    with open(R / "resultados/tabla_1610_v8.tsv", "w", encoding="utf-8") as h:
        h.write("# Tabla v8 (edición) de la cifra de 1610: v7 con seis valores y sin el 136. Marcas: ~ o _ = nulo; : = signo doble; S: = qui. analisis/edicion_1610_v8.py.\ngrupo\tvalor\torigen\n")
        for g in sorted(k): h.write(f"{g}\t{k[g]}\t{org[g]}\n")
        for m, p in sorted(mk.items()): h.write(f"{m}\t{p}·\tmarco (v2)\n")
    lim = lambda g: g.replace("~", "") if g.replace("?", "") in MARCAS_QUE_NO_ANULAN else g
    cop = {n: C.leer("resultados/" + f) for n, f in (("v3", "transcripcion_v3_carta2.txt"), ("consenso v4", "transcripcion_v4_carta2.txt"))}
    pub = M.clave("datos/raw/cyphersolver_anover1610/key.tsv", 1); f7, f8 = V7.hacer(k7, mk), V7.hacer(k, mk); med = []
    for cl in ("claro_mss775_f296.txt", "claro_mss775_f296_v2.txt"):
        t0 = claro(cl)
        for n, d in cop.items():
            for nm, fm in (("todas las marcas", lambda g: g), ("sin las seis", lim)):
                if n == "v3" and nm == "sin las seis": continue
                p = lambda f: round(E.parecido("".join(E.norm((f(fm(g)) or "").replace("∅", "")) for gs in d.values() for g in gs if g != "¶"), t0), 4)
                med.append({"claro": cl, "copia": n, "marcas": nm, "publicada": p(lambda g: M.valor(g, pub, True)), "v7": p(f7), "v8": p(f8)}); print(med[-1])
    sal = [f"{kk}  " + " ".join((lambda v: v if v is not None else f"[{C.base(g)}]")(f8(lim(g))) for g in gs if g != "¶") for kk, gs in cop["consenso v4"].items()]
    (R / "resultados/edicion_v8_carta2.txt").write_text("# Carta 2, consenso v4, tabla v8. ∅ = signo anulado; [x] = sin valor. analisis/edicion_1610_v8.py\n" + "\n".join(sal) + "\n", encoding="utf-8")
    (R / "resultados/edicion_v8_medidas.json").write_text(json.dumps(med, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("\n".join(sal))


if __name__ == "__main__": main()
