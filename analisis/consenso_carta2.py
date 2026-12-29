"""Copia de consenso (v4) de la carta 2, hecha por regla (analisis/protocolo_segunda_lectura_carta2.md) y no por el sentido ni por la copia en claro:
  - donde A (v2) y B coinciden, eso; donde no, lo que diga el tercer lector (resultados/juicio_ciego_carta2_respuestas.tsv); con seguridad baja, «?»;
  - si contesta «ninguna», se escribe lo que da OTRA (transcripción de su motivo, decidida al leer la respuesta y anotada en la cabecera);
  - las marcas, según el cuarto lector (resultados/juicio_marcas_carta2_respuestas.tsv); los grupos que no se le preguntaron no llevan.
  python3 -I analisis/consenso_carta2.py .   -> resultados/transcripcion_v4_carta2.txt
Los renglones llevan los nombres de la copia A (r06b es el que se saltó la v1)."""
import csv, importlib.util, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.argv = [sys.argv[0], str(R)]
s = importlib.util.spec_from_file_location("cmp2", R / "analisis/comparar_lectores_carta2.py"); K = importlib.util.module_from_spec(s); s.loader.exec_module(K); C = K.C
def tsv(f): return list(csv.DictReader(open(R / f, encoding="utf-8"), delimiter="\t"))
TEXTO = {"r07:15": ("C 22?", "C 220?"), "r14:4": ("bu", "bru"), "r14:13": ("lt", "14"), "r17:3": ("bu", "bru"), "r18:15": ("1?", "5?"), "v01:15": ("", "3?"), "v02:15": ("", "2?"),
         "v03:0": ("G", "ji"), "v06:11": ("holt", "hol")}
NOMBRE = {"G": "fi", "car": "cax"}                              # el mismo signo, con el nombre que usan las copias A y la clave publicada
OTRA = {}                                                       # sitio -> texto, si el tercer lector contesta «ninguna»


def main():
    cla = {r["pregunta"]: r for r in tsv("resultados/juicio_ciego_carta2_clave.tsv")}; dec, ctl, notas = {}, [0, 0], []
    for r in tsv("resultados/juicio_ciego_carta2_respuestas.tsv"):
        k = cla[r["pregunta"]]; x = r["respuesta"].strip().lower(); q = "ninguna" if x == "ninguna" else k["a_es"] if x == "a" else "AB".replace(k["a_es"], "")
        if k["clase"] == "c": ctl[1] += 1; ctl[0] += q == "A"; continue
        op = {"A": k["opcion_a"] if k["a_es"] == "A" else k["opcion_b"], "B": k["opcion_b"] if k["a_es"] == "A" else k["opcion_a"]}
        t = OTRA[k["sitio"]] if q == "ninguna" else TEXTO.get(k["sitio"], (op["A"], op["B"]))[q == "B"]
        dec[k["sitio"]] = (t + "?" * (r["seguridad"].startswith("baja") and "?" not in t and bool(t)), q, r["seguridad"])
    mk = {r["pregunta"]: r for r in tsv("resultados/juicio_marcas_carta2_clave.tsv")}; marca, iguales = {}, [0, 0]
    for r in tsv("resultados/juicio_marcas_carta2_respuestas.tsv"):
        k = mk[r["pregunta"]]; m = r["marca"].lower()
        v = ("~" if "rasgo encima" in m else "") + (":" if "dos puntos" in m else "") + ("." if "punto suelto" in m else "") + ("_" if "subrayado" in m else "")
        marca[(K.nom(k["renglon"]), k["grupo"], int(k["orden"]))] = v; iguales[1] += 1; iguales[0] += sorted(v) == sorted(k["B"].strip("-"))
    out, usadas = [], set()
    for k, par in K.parejas().items():
        g = []
        for n, (x, y) in enumerate(par):
            si = f"{k}:{n}"
            if si in dec:
                t, q, c = dec[si]; usadas.add(si); g += t.split(); notas.append(f"# {si}: A {x} / B {y} -> {t or 'nada'} ({q}, {c})")
            elif K.base(x) == K.base(y): g.append(K.base(y))
            elif si == "r07:16": continue                       # va con r07:15
            else: raise SystemExit(f"desacuerdo sin juicio: {si} {x} {y}")
        cu = {}
        for i, t in enumerate(g):
            b = C.base(t); j = cu.get(b, 0); cu[b] = j + 1; v = marca.get((k, b, j), "")
            if v: marca.pop((k, b, j)); g[i] = t.replace("?", "") + v + "?" * ("?" in t)
        g = [NOMBRE.get(C.base(t), C.base(t)) + t[len(C.base(t)):] if C.base(t) in NOMBRE else t for t in g]
        out.append(f"{k} " + " ".join(g))
    resto = {k: v for k, v in marca.items() if v}
    assert usadas == set(dec) and not resto, (set(dec) - usadas, resto)
    res = [f"# Tercer lector: {sum(q == 'B' for _, q, _ in dec.values())} para B, {sum(q == 'A' for _, q, _ in dec.values())} para A, {sum(q == 'ninguna' for _, q, _ in dec.values())} ninguna, de {len(dec)}; controles {ctl[0]} de {ctl[1]}.",
           f"# Lector de las marcas: coincide con B en {iguales[0]} de {iguales[1]}."]
    cab = ["# Carta 2, BNE Mss/775, f. 298r-v (imágenes 301-302). Transcripción v4, de consenso (2026-12-29). Hecha con analisis/consenso_carta2.py; no se corrige a mano.",
           "# Copia A (v2), copia B (independiente) y dos lectores a ciegas para los desacuerdos y las marcas. Reglas: analisis/protocolo_segunda_lectura_carta2.md.",
           "# ~ rasgo encima; : dos puntos; . punto suelto; _ subrayado; ? dudoso o cortado; j = la J de las copias anteriores.",
           "# fi = signo bajo con lazo y cola (en la copia B y en la carta 1 se escribe G) y cax (en la copia B, car): mismo signo, con el nombre de la clave publicada.",
           "# fun (r21): la copia A leía hin, que es el nombre de la clave publicada; B y el tercer lector ven fun. Puede ser el mismo signo (NO VERIFICADO)."] + res
    (R / "resultados/transcripcion_v4_carta2.txt").write_text("\n".join(cab + notas + out) + "\n", encoding="utf-8"); print("\n".join(res + notas + out))


if __name__ == "__main__": main()
