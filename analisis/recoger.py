"""Recoge en datos/raw la imagen recién descargada del visor de la BNE y la comprueba.
Uso: python3 -I analisis/recoger.py . N   (espera hasta 9 min a que el PDF esté en ~/Downloads)"""
import sys, time, hashlib, shutil
from pathlib import Path
import pymupdf
R, n = Path(sys.argv[1]).resolve(), int(sys.argv[2])
dst = R / f"datos/raw/bne_mss775_img{n}.pdf"
assert not dst.exists(), "ya existe: no se sobrescribe"
fin = time.time() + 540
while time.time() < fin:
    c = sorted(Path.home().glob("Downloads/Papeles*Pedro*.pdf"))
    if c and all(a.stat().st_size == (time.sleep(1) or a.stat().st_size) for a in c): break
    time.sleep(1)
assert len(c) == 1, f"hay {len(c)} archivos: {c}"
h = hashlib.sha256(c[0].read_bytes()).hexdigest()
for v in R.glob("datos/raw/bne_mss775_img*.pdf"):
    assert hashlib.sha256(v.read_bytes()).hexdigest() != h, f"repetida: igual que {v.name}"
shutil.copy2(c[0], dst); assert hashlib.sha256(dst.read_bytes()).hexdigest() == h
c[0].unlink()  # la copia de Descargas la acaba de crear esta misma descarga
d = pymupdf.open(dst); im = d[0].get_images(full=True); x = d.extract_image(im[0][0])
out = R / f"datos/derivados/img{n}.{x['ext']}"; out.write_bytes(x["image"])
print(n, dst.stat().st_size, "páginas", len(d), "imágenes", len(im), x["width"], "x", x["height"], x["ext"], time.strftime("%H:%M"), h)
