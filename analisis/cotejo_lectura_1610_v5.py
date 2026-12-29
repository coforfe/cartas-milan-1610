"""Coteja letra a letra la lectura v5 de la carta 1 con la salida literal de la tabla v7 (copia de consenso v3), y cuenta palabras.
  python3 -I analisis/cotejo_lectura_1610_v5.py .   -> resultados/cotejo_lectura_carta1_v5.txt
Letras: solo las de la lectura fuera de [ ] y ( ). Palabras: las de los renglones en cifra; leída = sin [ ] ni ¿?."""
import difflib, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve()


def norm(w):
    w = unicodedata.normalize("NFD", w.replace("ñ", "n~")); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = w.replace("n~", "ñ").lower().replace("v", "u").replace("j", "i").replace("y", "i").replace("ç", "z").replace("dez", "dez")
    return re.sub(r"[^a-zñ]", "", w)


lit = {}
for l in (R / "resultados/edicion_v7_cartas.txt").read_text(encoding="utf-8").split("## ")[1].splitlines()[1:]:
    if l.strip(): k, t = l.split("  ", 1); lit[k] = norm(re.sub(r"\[[^\]]*\]", "", t))
out, ok, tot, pl, pd, pn = [], 0, 0, 0, 0, 0
for l in (R / "resultados/lectura_carta1_v5.tsv").read_text(encoding="utf-8").splitlines():
    c = l.split("\t")
    if l.startswith("#") or len(c) < 3 or c[1] != "cifra": continue
    t = re.sub(r"\([^)]*\)", "", c[2]); a, b = norm(re.sub(r"\[[^\]]*\]", "", t)), lit[c[0]]
    m = sum(x.size for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()); ok += m; tot += len(a)
    for w in t.split(): n = "[" in w; d = "¿" in w; pn += n; pd += d; pl += not n and not d
    if c[2].endswith("-"): pl -= 1                            # palabra partida entre dos renglones
    out.append(f"{c[0]}\t{m}/{len(a)}\tlectura: {a}\n\t\tliteral: {b}")
out.append(f"\nletras de la lectura que están en la salida literal: {ok}/{tot} = {ok / tot:.3f}\npalabras en cifra: {pl + pd + pn}; leídas {pl}; dudosas {pd}; sin leer {pn}")
(R / "resultados/cotejo_lectura_carta1_v5.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); print("\n".join(out))
