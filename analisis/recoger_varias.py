"""Recoge un PDF de varias páginas del visor de la BNE, lo guarda entero en datos/raw y extrae cada fotografía sin recomprimir.
Uso: python3 -I analisis/recoger_varias.py . IMAGEN [IMAGEN ...]   (la primera puede estar ya suelta: se compara)"""
import sys, time, hashlib, shutil
from pathlib import Path
import pymupdf
R, N = Path(sys.argv[1]).resolve(), [int(x) for x in sys.argv[2:]]
MSS, PATRON = "775", "Papeles*Pedro*.pdf"
dst = R / f"datos/raw/bne_mss{MSS}_imgs{N[0]}-{N[-1]}.pdf"
assert not dst.exists(), "ya existe: no se sobrescribe"
fin = time.time() + 50; c = []
while time.time() < fin:
    c = sorted(Path.home().glob("Downloads/" + PATRON))
    if c and all(a.stat().st_size == (time.sleep(1) or a.stat().st_size) for a in c): break
    time.sleep(1)
assert len(c) == 1, f"hay {len(c)} archivos: {c}"
d = pymupdf.open(c[0]); assert len(d) == len(N), f"{len(d)} páginas, se esperaban {len(N)}"
h = hashlib.sha256(c[0].read_bytes()).hexdigest()
shutil.copy2(c[0], dst); assert hashlib.sha256(dst.read_bytes()).hexdigest() == h
c[0].unlink()  # la copia de Descargas la acaba de crear esta misma descarga
print(dst.name, dst.stat().st_size, time.strftime("%H:%M"), h)
d = pymupdf.open(dst); vistas = {}
for n, pg in zip(N, d):
    x = max((d.extract_image(i[0]) for i in pg.get_images(full=True)), key=lambda x: x["width"] * x["height"])
    hi = hashlib.sha256(x["image"]).hexdigest(); assert hi not in vistas, f"{n} igual que {vistas[hi]}"; vistas[hi] = n
    out = R / f"datos/derivados/img{n}.{x['ext']}"
    if out.exists(): print(n, "IGUAL que la suelta" if hashlib.sha256(out.read_bytes()).hexdigest() == hi else "DISTINTA de la suelta", x["width"], "x", x["height"])
    else: out.write_bytes(x["image"]); print(n, x["width"], "x", x["height"], x["ext"], len(x["image"]), hi)
