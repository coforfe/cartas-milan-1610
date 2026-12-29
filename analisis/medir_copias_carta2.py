"""¿Se parece más a la copia en claro de la época (f. 296) el texto que da la copia nueva de la carta 2, con la misma clave y sin cambiarla?
  python3 -I analisis/medir_copias_carta2.py . antes     -> resultados/medida_copias_carta2_antes.json   (solo las copias del primer lector)
  python3 -I analisis/medir_copias_carta2.py . despues   -> resultados/medida_copias_carta2.json          (con la copia B y la de consenso)
Clave que decide: la publicada (`anover1610`, copia local del 27-XII-2026), que no usó esta carta para nada. La v6b y la v7 se dan aparte, porque se
ajustaron con ella. Medida: parecido letra a letra con el f. 296 (difflib, como en las ediciones anteriores), con la regla de las marcas de Brice Dudout."""
import importlib.util, json, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); fase = sys.argv[2]; sys.argv = [sys.argv[0], str(R)]
def carga(n, f):
    s = importlib.util.spec_from_file_location(n, R / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
M = carga("m1", "analisis/medir_copias_carta1.py"); E = carga("e3", "analisis/edicion_1610_v3.py"); E7 = carga("e7", "analisis/edicion_1610_v7.py")
COPIAS = [("A v1", "transcripcion_v1_carta2.txt"), ("A v2", "transcripcion_v2_carta2.txt"), ("A v3", "transcripcion_v3_carta2.txt")]
if fase == "despues": COPIAS += [("B", "transcripcion_v1_carta2_lectorB.txt"), ("consenso v4", "transcripcion_v4_carta2.txt")]


def main():
    claro = E.claro_f296(); pub = M.clave("datos/raw/cyphersolver_anover1610/key.tsv", 1); k7, mk7, _ = E7.leer_tabla("resultados/tabla_1610_v7.tsv"); f7 = E7.hacer(k7, mk7)
    k6, mk6, _ = E7.leer_tabla("resultados/tabla_1610_v6b.tsv"); f6 = E7.hacer(k6, mk6); res = []
    for n, f in COPIAS:
        tok = [g for gs in M.C.leer("resultados/" + f).values() for g in gs if g != "¶"]
        t = lambda val: "".join(E.norm((val(g) or "").replace("∅", "")) for g in tok)
        res.append({"copia": n, "grupos": len(tok), "publicada, con marcas": round(E.parecido(t(lambda g: M.valor(g, pub, True)), claro), 4),
                    "publicada, sin marcas": round(E.parecido(t(lambda g: M.valor(g, pub, False)), claro), 4),
                    "v6b, con marcas": round(E.parecido(t(f6), claro), 4), "v7, con marcas": round(E.parecido(t(f7), claro), 4)}); print(res[-1])
    s = R / ("resultados/medida_copias_carta2_antes.json" if fase == "antes" else "resultados/medida_copias_carta2.json")
    s.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__": main()
