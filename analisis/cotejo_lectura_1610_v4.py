"""Coteja letra a letra la lectura de la carta 1 con la salida literal de la tabla v6b (transcripción v2), línea por línea.
  python3 -I analisis/cotejo_lectura_1610_v4.py .   -> resultados/cotejo_lectura_carta1_v4.txt
Cuenta solo las letras de la lectura fuera de [ ] (lo que se afirma leer); mide qué fracción casa con la salida literal (difflib)."""
import difflib, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve()
def norm(w):
    w = unicodedata.normalize("NFD", w.replace("ñ", "n~")); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("n~", "ñ").lower().replace("v", "u").replace("j", "i").replace("y", "i").replace("ç", "z")
    return re.sub(r"[^a-zñ]", "", w)
lit = {}
sec = (R / "resultados/edicion_v6b_cartas.txt").read_text(encoding="utf-8").split("## ")[1]
for l in sec.splitlines()[1:]:
    if l.strip(): k, t = l.split("  ", 1); lit[k] = norm(re.sub(r"\[[^\]]*\]", "", t))
out, tot_ok, tot = [], 0, 0
for l in (R / "resultados/lectura_carta1_v4.tsv").read_text(encoding="utf-8").splitlines():
    if l.startswith("#") or l.startswith("linea\t") or not l.strip(): continue
    k, t = l.split("\t"); a = norm(re.sub(r"\[[^\]]*\]", "", t)); b = lit[k]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); ok = sum(m.size for m in sm.get_matching_blocks())
    tot_ok += ok; tot += len(a)
    out.append(f"{k}\t{ok}/{len(a)} = {ok/len(a):.2f}\tlectura: {a}\n\t\tliteral: {b}")
out.append(f"\nletras de la lectura que casan con la salida literal: {tot_ok}/{tot} = {tot_ok/tot:.2f}")
(R / "resultados/cotejo_lectura_carta1_v4.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); print("\n".join(out))
