"""Comprobación (sin predicción sellada): ¿lee la tabla v4, sin cambiarla, la carta del 21-II-1610 (Mss/8695, imagen 16), que no se usó
para hacer ninguna tabla? Se copió el 2026-12-27, con la tabla v4 ya publicada (dd466f2).
  M1 cobertura = fracción de grupos con valor;  M2 nota = log-prob. media por letra con trigramas del Quijote;
  control negativo = 200 tablas con los mismos valores barajados entre los mismos grupos (p = fracción con nota >= la real).
Escribe resultados/comprobar_v4_carta16.json y resultados/edicion_v4_carta16.txt (salida literal; [x] = sin valor).
  python3 -I analisis/comprobar_v4_carta16.py ."""
import importlib.util, json, random, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); SEED = 20290051
def cargar(n, f):
    s = importlib.util.spec_from_file_location(n, R / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sys.argv = [sys.argv[0], str(R), "calibrar"]
E = cargar("v3", "analisis/edicion_1610_v3.py"); P = cargar("p2", "analisis/prueba_tabla1610_carta2.py")
k, mk = {}, {}
for ln in (R / "resultados/tabla_1610_v4.tsv").read_text(encoding="utf-8").splitlines():
    if ln.startswith("#") or ln.startswith("grupo\t") or not ln.strip(): continue
    g, v, o = ln.split("\t")[:3]
    if o.startswith("marco"): mk[g] = E.norm(v.rstrip("·"))
    else: k[g] = E.norm(v)
v4 = E.hacer(k, mk)
lin = E.lineas("resultados/transcripcion_v1_mss8695_carta16.txt")
tok = [E.limpio(g) for _, gs in lin for g in gs]
lp, _ = P.modelo(); rng = random.Random(SEED)
real = P.nota(tok, v4, lp); bar = P.barajar(tok, v4, lp, rng)
res = {"semilla": SEED, "grupos": len(tok), "sin_valor": sum(v4(t) is None for t in tok),
       "M1_cobertura": round(P.cobertura(tok, v4), 3), "M2_nota": round(real, 3),
       "barajadas_mediana": round(bar[len(bar)//2], 3), "barajadas_max": round(bar[-1], 3),
       "p": round(sum(b >= real for b in bar) / len(bar), 3)}
(R / "resultados/comprobar_v4_carta16.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
(R / "resultados/edicion_v4_carta16.txt").write_text("# Carta del 21-II-1610 (Mss/8695, img. 16) leída con la tabla v4 sin cambios. [x] = sin valor.\n" +
    "\n".join(f"{kk}  " + " ".join(v4(g) if v4(g) is not None else f"[{E.limpio(g)}]" for g in gs) for kk, gs in lin) + "\n", encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
