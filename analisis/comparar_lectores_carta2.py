"""Compara grupo a grupo las copias A (v2) y B de la carta 2. Alineación y cuenta de analisis/comparar_lectores_carta1.py; aquí solo se casan los nombres
de los renglones (r07 de B = r06b de A; r08…r22 de B = r07…r21 de A) y se escribe cada fila con su puesto en el renglón.
  python3 -I analisis/comparar_lectores_carta2.py .   -> resultados/comparacion_lectores_AB_carta2.tsv
«fi» de A y «G» de B son el mismo signo con dos nombres (la A lo llamaba «fi»), y «cax» de A es «car» de B (la r pequeña cruzada): no son desacuerdos."""
import importlib.util, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.argv = [sys.argv[0], str(R)]
s = importlib.util.spec_from_file_location("cmp", R / "analisis/comparar_lectores_carta1.py"); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
IGUAL = {"fi": "G", "cax": "car"}
def nom(r): return "r06b" if r == "r07" else f"r{int(r[1:]) - 1:02d}" if r[0] == "r" and int(r[1:]) > 7 else r      # nombre de B -> nombre de A
def base(g): b = C.base(g); return IGUAL.get(b, b)


def parejas():
    A = C.leer("resultados/transcripcion_v2_carta2.txt"); B = {nom(k): v for k, v in C.leer("resultados/transcripcion_v1_carta2_lectorB.txt").items()}
    assert sorted(A) == sorted(B), (sorted(A), sorted(B))
    return {k: [(x, y) for x, y in C.alinear([IGUAL.get(C.base(g), g) if C.base(g) in IGUAL else g for g in A[k]], B[k]) if (x, y) != ("—", "¶")] for k in A}


def main():
    fil, ig, tot, mk = [], 0, 0, 0
    for k, par in parejas().items():
        for n, (x, y) in enumerate(par):
            tot += 1; e = base(x) == base(y); ig += e; me = C.marcas(x) == C.marcas(y); mk += e and not me
            if not e or not me: fil.append(f"{k}\t{n}\t{x}\t{y}\t{'marca' if e else 'grupo'}")
    cab = ["# Carta 2. A = resultados/transcripcion_v2_carta2.txt; B = resultados/transcripcion_v1_carta2_lectorB.txt. analisis/comparar_lectores_carta2.py",
           f"# grupos alineados: {tot}; iguales sin contar marcas: {ig} = {ig / tot:.3f}; distintos: {tot - ig}; iguales con distinta marca: {mk}", "renglon\tpuesto\tA\tB\ttipo"]
    (R / "resultados/comparacion_lectores_AB_carta2.tsv").write_text("\n".join(cab + fil) + "\n", encoding="utf-8"); print("\n".join(cab + fil))


if __name__ == "__main__": main()
