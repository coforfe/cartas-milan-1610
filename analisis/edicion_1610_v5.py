"""Edición: tabla v5 de la cifra de 1610 = tabla v4 + la clave publicada de la misma cifra.
  python3 -I analisis/edicion_1610_v5.py .
La cifra de las cartas de Milán es la de Felipe III de 1610 que reconstruyó Alberto Garvía García (Zenodo, 10.5281/zenodo.24174363,
CC BY 4.0) y que Cyphersolver recoge en targets/anover1610/key.tsv con añadidos de Damien Bauchau y Brice Dudout
(datos/raw/cyphersolver_anover1610/key.tsv, commit c7cf1dd). Nuestra tabla se reconstruyó aparte, sin conocerla.
Regla (escrita antes de medir):
  1. Los grupos de la clave publicada que la v4 no tiene se añaden.
  2. Donde las dos dan valor distinto, se prueba el valor publicado de uno en uno (orden alfabético, una pasada) y se queda si la
     suma del parecido con las dos copias en claro de la época (carta 2 frente al f. 296; carta 42-43 frente a las imágenes 43-44)
     sube y ninguna de las dos baja más de 0,002.
  3. No se toman las filas que Dudout señala como dudosas en la clave publicada (16, 17, 36, 42, 77, 230, g, xe).
No es una prueba: las dos copias en claro ya se usaron para hacer la v4. Sirve para editar.
Salidas: resultados/tabla_1610_v5.tsv, resultados/edicion_v5_cartas.txt, resultados/edicion_v5_medidas.json."""
import ast, importlib.util, json, re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("v3", R / "analisis/edicion_1610_v3.py"); E = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(R)]; spec.loader.exec_module(E)
SEED = 20290052
DUDOSAS = {"16", "17", "36", "42", "77", "230", "g", "xe"}


def publicada():
    A = {}
    for ln in (R / "datos/raw/cyphersolver_anover1610/key.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("group\t") or not ln.strip(): continue
        c = ln.split("\t"); g, v = c[0], c[1]
        if g in A or g in DUDOSAS or v.strip().lower() in ("nula", "null", ""): continue
        A[g] = v.strip()
    return A


def claro42():
    src = (R / "analisis/alinear_carta42_v4.py").read_text(encoding="utf-8")
    nodo = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CLARO")
    return ast.literal_eval(nodo.value)


def tramos42():
    t = {}
    for ln in (R / "resultados/transcripcion_v1_mss8695_carta42.txt").read_text(encoding="utf-8").splitlines():
        if ln and not ln.startswith("#"):
            k, *g = ln.split(); t.setdefault(k[0], []).extend(E.limpio(x) for x in g if x != ";" and E.limpio(x))
    return t


def main():
    k, mk, origen = {}, {}, {}
    for ln in (R / "resultados/tabla_1610_v4.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, org = ln.split("\t")[:3]
        if org.startswith("marco"): mk[g] = E.norm(v.rstrip("·"))
        else: k[g], origen[g] = v, org
    A = publicada(); C42, T42 = claro42(), tramos42()
    c2 = [g for _, gs in E.lineas("resultados/transcripcion_v1_carta2.txt") for g in gs]; f296 = E.claro_f296()
    def medir(kk):
        f = E.hacer(kk, mk)
        p296 = E.parecido("".join(f(g) or "" for g in c2), f296)
        a = "".join("".join(f(g) or "" for g in T42[t]) for t in sorted(C42) if t in T42)
        b = "".join(E.norm(C42[t]) for t in sorted(C42) if t in T42)
        return round(p296, 4), round(E.parecido(a, b), 4)
    base = medir(k); res = {"semilla": SEED, "v4": base, "anadidos": [], "aceptados": [], "rechazados": []}
    for g in sorted(A):
        if g not in k: k[g], origen[g] = A[g], "anover1610 (Garvía García / Cyphersolver)"; res["anadidos"].append(g)
    tras_anadir = medir(k); res["v4_mas_anadidos"] = tras_anadir; actual = tras_anadir
    for g in sorted(A):
        if g in res["anadidos"] or E.norm(A[g]) == E.norm(k[g]): continue
        prueba = dict(k); prueba[g] = A[g]; m = medir(prueba)
        fila = [g, k[g], A[g], m]
        if sum(m) > sum(actual) and all(m[i] >= actual[i] - 0.002 for i in range(2)):
            origen[g] = f"anover1610, mejora el parecido (v4: {k[g]})"; k[g] = A[g]; actual = m; res["aceptados"].append(fila)
        else: res["rechazados"].append(fila)
    res["v5"] = actual
    with open(R / "resultados/tabla_1610_v5.tsv", "w", encoding="utf-8") as f:
        f.write("# Tabla v5 (edición) de la cifra de 1610: v4 + clave publicada (Garvía García 2026; Cyphersolver anover1610). analisis/edicion_1610_v5.py.\n")
        f.write("grupo\tvalor\torigen\n")
        for g in sorted(k): f.write(f"{g}\t{k[g]}\t{origen[g]}\n")
        for m_, p in sorted(mk.items()): f.write(f"{m_}\t{p}·\tmarco (v2)\n")
    v5 = E.hacer(k, mk); sal = []
    for tit, fn in [("Carta 1, Mss/775 f. 294r-v", "resultados/transcripcion_v1_carta1.txt"),
                    ("Carta 2, Mss/775 f. 298r-v", "resultados/transcripcion_v1_carta2.txt"),
                    ("Carta de las imágenes 42-43, Mss/8695", "resultados/transcripcion_v1_mss8695_carta42.txt"),
                    ("Carta de la imagen 16, Mss/8695", "resultados/transcripcion_v1_mss8695_carta16.txt")]:
        sal.append(f"## {tit}"); n = con = 0
        for kk, gs in E.lineas(fn):
            sal.append(f"{kk}  " + " ".join(v5(g) if v5(g) is not None else f"[{E.limpio(g)}]" for g in gs))
            n += len(gs); con += sum(v5(g) is not None for g in gs)
        res.setdefault("cobertura_v5", {})[tit] = round(con / n, 3); sal.append("")
    (R / "resultados/edicion_v5_cartas.txt").write_text("\n".join(sal), encoding="utf-8")
    (R / "resultados/edicion_v5_medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({x: res[x] for x in ("v4", "v4_mas_anadidos", "v5", "cobertura_v5")}, ensure_ascii=False, indent=1))
    print("añadidos", len(res["anadidos"]), "aceptados", res["aceptados"]); print("rechazados", [r[:3] for r in res["rechazados"]])


if __name__ == "__main__":
    main()
