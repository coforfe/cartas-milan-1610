"""Edición: tabla v6 de la cifra de 1610 = tabla v5 + los valores que propone Cyphersolver (issue 4479, respuesta de dbourdeau del
2026-12-27) que pasen la misma regla que la v5. También mide la v5 con la transcripción v2 de la carta 2 (con el renglón r06b); la salida de la carta 1 usa su transcripción v2.
  python3 -I analisis/edicion_1610_v6.py .
Regla (escrita antes de medir, la misma que la v5):
  1. Cada propuesta se prueba de una en una, en el orden de la lista de Cyphersolver, una sola pasada.
  2. Se queda si la suma del parecido con las dos copias en claro de la época (carta 2 frente al f. 296; carta 42-43 frente a las
     imágenes 43-44) sube y ninguna de las dos baja más de 0,002.
  3. Si el grupo no sale en ninguna de las dos cartas con copia en claro, la medida no cambia y la propuesta no entra en la tabla por
     esta vía; se anota «no medible» y se juzga aparte, en la carta 1, como inferencia.
  4. Aparte, sin cambiar la tabla: cuánto cambia el parecido de la carta 2 si los signos subrayados (C_, 220_) se leen como anulados.
No es una prueba: las dos copias en claro ya se usaron para hacer las tablas. Sirve para editar.
Salidas: resultados/tabla_1610_v6.tsv, resultados/edicion_v6_cartas.txt, resultados/edicion_v6_medidas.json."""
import importlib.util, json, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("v5", R / "analisis/edicion_1610_v5.py"); V5 = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(R)]; spec.loader.exec_module(V5)
E = V5.E
SEED = 20290062
PROPUESTAS = [("G", "s"), ("17", "d"), ("85", "agora"), ("gol", "ministro"), ("xul", "gu"), ("i", "cho")]
CARTAS = [("Carta 1, Mss/775 f. 294r-v (transcripción v2)", "resultados/transcripcion_v2_carta1.txt"),
          ("Carta 2, Mss/775 f. 298r-v (transcripción v2)", "resultados/transcripcion_v2_carta2.txt"),
          ("Carta de las imágenes 42-43, Mss/8695", "resultados/transcripcion_v1_mss8695_carta42.txt"),
          ("Carta de la imagen 16, Mss/8695", "resultados/transcripcion_v1_mss8695_carta16.txt")]


def tabla_v5():
    k, mk, origen = {}, {}, {}
    for ln in (R / "resultados/tabla_1610_v5.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, org = ln.split("\t")[:3]
        if org.startswith("marco"): mk[g] = E.norm(v.rstrip("·"))
        else: k[g], origen[g] = v, org
    return k, mk, origen


def main():
    k, mk, origen = tabla_v5()
    C42, T42 = V5.claro42(), V5.tramos42(); f296 = E.claro_f296()
    def grupos(fn, anular=False):
        return [g for _, gs in E.lineas(fn) for g in gs if not (anular and g.endswith("_"))]
    c2v1, c2v2 = grupos("resultados/transcripcion_v1_carta2.txt"), grupos("resultados/transcripcion_v2_carta2.txt")
    def medir(kk, c2):
        f = E.hacer(kk, mk)
        p296 = E.parecido("".join(E.norm(f(g) or "") for g in c2), f296)
        a = "".join("".join(E.norm(f(g) or "") for g in T42[t]) for t in sorted(C42) if t in T42)
        b = "".join(E.norm(C42[t]) for t in sorted(C42) if t in T42)
        return round(p296, 4), round(E.parecido(a, b), 4)
    usos = {t: Counter(E.limpio(g) for g in grupos(fn)) for t, fn in CARTAS}
    res = {"semilla": SEED, "v5_transcripcion_v1": medir(k, c2v1), "v5_transcripcion_v2": medir(k, c2v2),
           "subrayados_anulados_v5": medir(k, grupos("resultados/transcripcion_v2_carta2.txt", anular=True)),
           "usos": {g: {t: usos[t][g] for t in usos} for g, _ in PROPUESTAS}, "por_separado": [], "aceptados": [],
           "rechazados": [], "no_medibles": []}
    base = res["v5_transcripcion_v2"]
    for g, v in PROPUESTAS:
        p = dict(k); p[g] = v; res["por_separado"].append([g, k.get(g), v, medir(p, c2v2)])
    actual = base
    for g, v in PROPUESTAS:
        p = dict(k); p[g] = v; m = medir(p, c2v2); fila = [g, k.get(g), v, m]
        if m == actual: res["no_medibles"].append(fila)
        elif sum(m) > sum(actual) and all(m[i] >= actual[i] - 0.002 for i in range(2)):
            origen[g] = f"Cyphersolver 4479, mejora el parecido (v5: {k.get(g)})"; k[g] = v; actual = m; res["aceptados"].append(fila)
        else: res["rechazados"].append(fila)
    res["v6"] = actual
    with open(R / "resultados/tabla_1610_v6.tsv", "w", encoding="utf-8") as f:
        f.write("# Tabla v6 (edición) de la cifra de 1610: v5 + propuestas de Cyphersolver (issue 4479) que pasan la regla. analisis/edicion_1610_v6.py.\n")
        f.write("grupo\tvalor\torigen\n")
        for g in sorted(k): f.write(f"{g}\t{k[g]}\t{origen[g]}\n")
        for m_, p in sorted(mk.items()): f.write(f"{m_}\t{p}·\tmarco (v2)\n")
    v6 = E.hacer(k, mk); sal = []
    for tit, fn in CARTAS:
        sal.append(f"## {tit}")
        for kk, gs in E.lineas(fn):
            sal.append(f"{kk}  " + " ".join(v6(g) if v6(g) is not None else f"[{E.limpio(g)}]" for g in gs))
        sal.append("")
    (R / "resultados/edicion_v6_cartas.txt").write_text("\n".join(sal), encoding="utf-8")
    (R / "resultados/edicion_v6_medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
