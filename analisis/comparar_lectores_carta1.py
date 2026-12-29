"""Compara grupo a grupo dos copias de la carta 1 (reglas: analisis/protocolo_segunda_lectura_carta1.md).
  python3 -I analisis/comparar_lectores_carta1.py . COPIA_A COPIA_B SALIDA   (rutas dentro del proyecto)
Alinea cada renglón por programación dinámica. Cuenta aparte el grupo (sin marcas) y las marcas (~ : . _ + ^o). Lo que va entre [ ] no se
cuenta; un {rasgo} solo cuenta si la otra copia ve un signo en ese sitio. En una duda doble («35/33?») vale la primera lectura. «Je» y «je» son el
mismo grupo escrito con otra convención, no un desacuerdo."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1])


def leer(fn):
    d = {}
    for l in (R / fn).read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"): continue
        l = re.sub(r"\{[^}]*\}", " ¶ ", re.sub(r"(?<!\?)\[[^\]]*\]", " ", l))
        k, *g = re.sub(r"\?\[[^\]]*\]", lambda m: m.group(0).replace(" ", "·"), l).replace(":", ":", 1).split()
        d[k.rstrip(":")] = g
    return d


def base(g):
    if g.startswith("?["): return g
    g = re.sub(r"[~:._+?]|\^o", "", g.split("/")[0])
    return g.lower() if re.fullmatch(r"J[aeiou]", g) else g


def marcas(g): return "" if g.startswith("?[") else "".join(sorted(set(re.findall(r"[~:._+]", g.split("/")[0]))))


def dist(a, b):
    f = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        n = [i]
        for j, y in enumerate(b, 1): n.append(min(f[j] + 1, n[-1] + 1, f[j - 1] + (x != y)))
        f = n
    return f[-1]


def alinear(a, b):
    c = lambda x, y: 0 if x == y else 0.4 + 0.6 * dist(x, y) / max(len(x), len(y), 1)
    n, m = len(a), len(b); D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if i or j:
                D[i][j] = min(([D[i - 1][j] + .8] if i else []) + ([D[i][j - 1] + .8] if j else [])
                              + ([D[i - 1][j - 1] + c(base(a[i - 1]), base(b[j - 1]))] if i and j else []))
    i, j, o = n, m, []
    while i or j:
        if i and j and abs(D[i][j] - D[i - 1][j - 1] - c(base(a[i - 1]), base(b[j - 1]))) < 1e-9: i, j = i - 1, j - 1; o.append((a[i], b[j]))
        elif i and abs(D[i][j] - D[i - 1][j] - .8) < 1e-9: i -= 1; o.append((a[i], "—"))
        else: j -= 1; o.append(("—", b[j]))
    return o[::-1]


def main():
    A, B = leer(sys.argv[2]), leer(sys.argv[3]); assert list(A) == list(B), (list(A), list(B))
    fil, ig, tot, mk = [], 0, 0, 0
    for k in A:
        for n, (x, y) in enumerate(alinear(A[k], B[k]), 1):
            if (x, y) == ("—", "¶"): continue
            tot += 1; e = base(x) == base(y); ig += e; me = marcas(x) == marcas(y); mk += e and not me
            if not e or not me: fil.append(f"{k}\t{n}\t{x}\t{y}\t{'marca' if e else 'grupo'}")
    cab = [f"# Copias comparadas: A = {sys.argv[2]}; B = {sys.argv[3]}. analisis/comparar_lectores_carta1.py",
           f"# grupos alineados: {tot}; iguales sin contar marcas: {ig} = {ig / tot:.3f}; distintos: {tot - ig}; iguales con distinta marca: {mk}",
           "renglon\tpuesto\tA\tB\ttipo"]
    (R / sys.argv[4]).write_text("\n".join(cab + fil) + "\n", encoding="utf-8"); print("\n".join(cab + fil))


if __name__ == "__main__": main()
