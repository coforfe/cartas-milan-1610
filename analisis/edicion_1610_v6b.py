"""Edición: tabla v6b de la cifra de 1610 = tabla v6 + cuatro valores que propone Cyphersolver (issue 4479) y que no pasan por la
medida con las copias en claro, pero encajan en la carta 1 (inferido):
  G = s     (avisos, demás, tres cosas, reinos; solo sale en la carta 1)
  gol = ministro  («al conde que es ministro tan principal»; solo en la carta 1)
  i = cho   («el dicho Carles Roca», «dichos reinos»; solo en la carta 1)
  xul = gu  («ninguno» en la carta 1; en la carta 2 baja el parecido con el f. 296 de 0,867 a 0,864, porque al final de v04 parece
            faltar «ase-» en el borde, NO VERIFICADO; el valor anterior, «señoria asegurar», era un resto del cotejo automático)
No entra 11 = b: daría «en nombre» en la carta 1 (r02) si el grupo anterior es 55 y no 51, pero baja el parecido con el claro de la
carta de las imágenes 42-43.
  python3 -I analisis/edicion_1610_v6b.py .   -> resultados/tabla_1610_v6b.tsv, resultados/edicion_v6b_cartas.txt
No es una prueba: es la tabla que usa la lectura comentada v4."""
import importlib.util, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("v6", R / "analisis/edicion_1610_v6.py"); V6 = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(R)]; spec.loader.exec_module(V6)
E = V6.E
ANADIDOS = [("G", "s"), ("gol", "ministro"), ("i", "cho"), ("xul", "gu")]


def main():
    k, mk, origen = {}, {}, {}
    for ln in (R / "resultados/tabla_1610_v6.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, org = ln.split("\t")[:3]
        if org.startswith("marco"): mk[g] = E.norm(v.rstrip("·"))
        else: k[g], origen[g] = v, org
    for g, v in ANADIDOS:
        origen[g] = f"Cyphersolver 4479, encaja en la carta 1, sin medida (inferido; v6: {k.get(g)})"; k[g] = v
    with open(R / "resultados/tabla_1610_v6b.tsv", "w", encoding="utf-8") as f:
        f.write("# Tabla v6b (edición) de la cifra de 1610: v6 + G = s, gol = ministro, i = cho, xul = gu (Cyphersolver 4479; inferido). analisis/edicion_1610_v6b.py.\n")
        f.write("grupo\tvalor\torigen\n")
        for g in sorted(k): f.write(f"{g}\t{k[g]}\t{origen[g]}\n")
        for m_, p in sorted(mk.items()): f.write(f"{m_}\t{p}·\tmarco (v2)\n")
    v = E.hacer(k, mk); sal = []
    for tit, fn in V6.CARTAS:
        sal.append(f"## {tit}")
        for kk, gs in E.lineas(fn):
            sal.append(f"{kk}  " + " ".join(v(g) if v(g) is not None else f"[{E.limpio(g)}]" for g in gs))
        sal.append("")
    (R / "resultados/edicion_v6b_cartas.txt").write_text("\n".join(sal), encoding="utf-8")
    print("\n".join(sal[:25]))


if __name__ == "__main__":
    main()
