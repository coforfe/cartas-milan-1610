"""Recortes de los renglones de la carta 2 (BNE Mss/775, f. 298r-v) para el segundo lector: un renglón por archivo, enderezado y ampliado
4 veces, en dos mitades que se solapan, y las dos páginas de cifra sin la página de al lado (en la foto 301 se trasluce la copia en claro).
No lleva ningún dato de la primera copia: solo las coordenadas de los renglones.
Uso: python3 -I analisis/recortar_carta2_lectorB.py . SALIDA"""
import sys
from pathlib import Path
from PIL import Image
R, S = Path(sys.argv[1]), Path(sys.argv[2])
S.mkdir(parents=True, exist_ok=True)
# renglón: imagen, x inicial, y del pie al empezar, x final, y del pie al acabar (en píxeles de la foto original)
L = {"e01": (301, 1150, 265, 1950, 237), "e02": (301, 1545, 324, 1735, 313),
     "r01": (301, 1412, 400, 2110, 361), "r02": (301, 1425, 448, 2130, 414), "r03": (301, 1427, 498, 2185, 463), "r04": (301, 1424, 549, 2180, 520),
     "r05": (301, 1433, 597, 2185, 576), "r06": (301, 1433, 650, 2200, 620), "r07": (301, 1430, 706, 2190, 667), "r08": (301, 1418, 750, 2200, 723),
     "r09": (301, 1427, 803, 2190, 775), "r10": (301, 1429, 861, 2190, 828), "r11": (301, 1429, 918, 2180, 882), "r12": (301, 1436, 969, 2195, 931),
     "r13": (301, 1430, 1037, 2180, 986), "r14": (301, 1420, 1090, 2180, 1043), "r15": (301, 1425, 1149, 2180, 1100), "r16": (301, 1440, 1208, 2205, 1152),
     "r17": (301, 1435, 1263, 2180, 1214), "r18": (301, 1430, 1316, 2195, 1272), "r19": (301, 1433, 1373, 2212, 1331), "r20": (301, 1440, 1423, 2200, 1383),
     "r21": (301, 1436, 1482, 2205, 1438), "r22": (301, 1435, 1540, 2212, 1493), "p01": (301, 1305, 1711, 2180, 1684),
     "v01": (302, 436, 182, 1130, 185), "v02": (302, 443, 239, 1130, 240), "v03": (302, 414, 308, 1130, 298), "v04": (302, 449, 367, 1130, 356),
     "v05": (302, 446, 429, 1130, 426), "v06": (302, 451, 488, 1130, 485), "v07": (302, 446, 546, 1100, 548)}
E, H, SUBE = 4, 76, 50                    # ampliación, alto del recorte y parte que queda por encima del pie
FOTO = {n: Image.open(R / f"datos/derivados/img{n}.jpeg").convert("RGB") for n in (301, 302)}


def franja(n, x0, y0, x1, y1, e=E, h=H, sube=SUBE):
    m, w = (y1 - y0) / (x1 - x0), x1 - x0
    return FOTO[n].transform((round(w * e), h * e), Image.AFFINE, (1 / e, 0, x0, m / e, 1 / e, y0 - sube), Image.BICUBIC)


if __name__ == "__main__":
    for r, c in L.items():
        t = franja(*c)
        if t.width <= 1500: t.save(S / f"{r}.png")
        else:
            c, z = t.width // 2, 180
            t.crop((0, 0, c + z, t.height)).save(S / f"{r}_1.png"); t.crop((c - z, 0, t.width, t.height)).save(S / f"{r}_2.png")
    FOTO[301].crop((1145, 150, 2230, 1760)).save(S / "pagina_1.png"); FOTO[302].crop((380, 120, 1160, 600)).save(S / "pagina_2.png")
    print(len(L), "renglones")
