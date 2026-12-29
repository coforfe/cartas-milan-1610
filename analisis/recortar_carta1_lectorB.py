"""Recortes de los renglones de la carta 1 (BNE Mss/775, f. 294r-v) para el segundo lector: un renglón por archivo, enderezado y ampliado
4 veces, en dos mitades que se solapan. No lleva ningún dato de la primera copia: solo las coordenadas de los renglones.
Uso: python3 -I analisis/recortar_carta1_lectorB.py . SALIDA"""
import sys
from pathlib import Path
from PIL import Image
R, S = Path(sys.argv[1]), Path(sys.argv[2])
S.mkdir(parents=True, exist_ok=True)
# renglón: imagen, x inicial, y del pie al empezar, x final, y del pie al acabar (en la foto reducida a 1300 de ancho)
L = {"r01": (297, 660, 154, 1215, 141), "r02": (297, 668, 179, 1165, 170), "r03": (297, 798, 263, 1200, 261), "r04": (297, 808, 291, 1206, 286),
     "r05": (297, 808, 320, 1225, 306), "r06": (297, 808, 354, 1235, 334), "r07": (297, 800, 389, 1192, 374), "r08": (297, 774, 434, 1235, 419),
     "r09": (297, 806, 467, 1228, 445), "r10": (297, 808, 498, 1243, 473), "r11": (297, 798, 530, 1228, 502), "r12": (297, 808, 559, 1228, 538),
     "r13": (297, 808, 589, 990, 584), "r14": (297, 806, 733, 1232, 717), "r15": (297, 806, 768, 1240, 747), "r16": (297, 806, 795, 1236, 775),
     "r17": (297, 780, 830, 1236, 810), "r18": (297, 794, 859, 1035, 851),
     "v01": (298, 276, 136, 660, 136), "v02": (298, 280, 165, 660, 166), "v03": (298, 280, 197, 660, 196)}
E = 4
for r, (n, x0, y0, x1, y1) in L.items():
    im = Image.open(R / f"datos/derivados/img{n}.jpeg").convert("RGB")
    k = im.width / 1300
    x0, y0, x1, y1 = (v * k for v in (x0, y0, x1, y1))
    m = (y1 - y0) / (x1 - x0)
    w, h, sube = x1 - x0, 58, 42          # alto del recorte y parte que queda por encima del pie
    # se sigue la pendiente del renglón: (u, v) del recorte -> (x0 + u/E, y0 - sube + v/E + m*u/E)
    t = im.transform((round(w * E), h * E), Image.AFFINE, (1 / E, 0, x0, m / E, 1 / E, y0 - sube), Image.BICUBIC)
    if w * E <= 1500:
        t.save(S / f"{r}.png")
    else:
        c, z = t.width // 2, 160
        t.crop((0, 0, c + z, t.height)).save(S / f"{r}_1.png")
        t.crop((c - z, 0, t.width, t.height)).save(S / f"{r}_2.png")
    print(r, t.size)
