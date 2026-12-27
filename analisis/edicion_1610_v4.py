"""Edición: tabla v4 de la cifra de 1610 = tabla v3 + dos correcciones con apoyo en los textos en claro.
  python3 -I analisis/edicion_1610_v4.py .
- 60 = po (la v2 decía n). Apoyo: carta del Mss/8695 a04 «obliga a poner» (xal 15 60 67 32 = ga a po ne r) y carta 2 v04,
  copia del f. 296 «le podrá» (fel 60 17 72 = le po d ra).
- yi = persona (la v2 decía si, por el marco y· = s·). Apoyo: carta 2 r14 «vuestra persona» (255 yi), copia del f. 296.
No es una prueba: es edición, sin texto apartado. La medida con la copia del f. 296 se repite solo para ver que no empeora.
Salidas: resultados/tabla_1610_v4.tsv, resultados/edicion_v4_cartas.txt, resultados/edicion_v4_medidas.json."""
import importlib.util, json, random, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("v3", R / "analisis/edicion_1610_v3.py"); E = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(R)]; spec.loader.exec_module(E)
SEED = 20290050
CAMBIOS = {"60": ("po", "carta Mss/8695 a04 «poner»; carta 2 v04 «podrá»"), "yi": ("persona", "carta 2 r14 «vuestra persona»")}


def main():
    k, mk, origen = {}, {}, {}
    for ln in (R / "resultados/tabla_1610_v3.tsv").read_text(encoding="utf-8").splitlines():
        if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
        g, v, org = ln.split("\t")[:3]
        if org.startswith("marco"): mk[g] = E.norm(v.rstrip("·"))
        else: k[g], origen[g] = v, org
    k2v, mk2 = E.tabla_v2(); v2 = E.hacer(k2v, mk2); v3 = E.hacer(dict(k), mk)
    for g, (v, por) in CAMBIOS.items(): k[g], origen[g] = v, f"v4: {por}"
    v4 = E.hacer(k, mk)
    with open(R / "resultados/tabla_1610_v4.tsv", "w", encoding="utf-8") as f:
        f.write("# Tabla v4 (edición) de la cifra de 1610: tabla v3 + 60 = po y yi = persona. analisis/edicion_1610_v4.py.\n")
        f.write("grupo\tvalor\torigen\n")
        for g in sorted(k): f.write(f"{g}\t{k[g]}\t{origen[g]}\n")
        for m, p in sorted(mk.items()): f.write(f"{m}\t{p}·\tmarco (v2)\n")
    cartas = [("Carta 1, Mss/775 f. 294r-v", "resultados/transcripcion_v1_carta1.txt"),
              ("Carta 2, Mss/775 f. 298r-v", "resultados/transcripcion_v1_carta2.txt"),
              ("Carta de las imágenes 42-43, Mss/8695", "resultados/transcripcion_v1_mss8695_carta42.txt")]
    sal = []
    for tit, f in cartas:
        sal.append(f"## {tit}")
        for kk, gs in E.lineas(f):
            sal.append(f"{kk}  " + " ".join(v4(g) if v4(g) is not None else f"[{E.limpio(g)}]" for g in gs))
        sal.append("")
    (R / "resultados/edicion_v4_cartas.txt").write_text("\n".join(sal), encoding="utf-8")
    c2 = [g for _, gs in E.lineas("resultados/transcripcion_v1_carta2.txt") for g in gs]
    claro = E.claro_f296()
    def texto(f): return "".join(f(g) or "" for g in c2)
    res = {"semilla": SEED, "letras_copia": len(claro), "parecido_v2_sellada": round(E.parecido(texto(v2), claro), 3),
           "parecido_v3": round(E.parecido(texto(v3), claro), 3), "parecido_v4": round(E.parecido(texto(v4), claro), 3),
           "cambios": {g: v for g, (v, _) in CAMBIOS.items()}}
    (R / "resultados/edicion_v4_medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    random.seed(SEED); main()
