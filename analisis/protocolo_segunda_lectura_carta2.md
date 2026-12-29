# Segunda lectura de la carta 2 (BNE Mss/775, f. 298r-v): reglas y predicción · 2026-12-29

Escritas antes de hacer la segunda lectura. Siguen las de la carta 1 (`analisis/protocolo_segunda_lectura_carta1.md`), con tres cambios.

## Quién lee y qué ve

- **Lector A:** `resultados/transcripcion_v1_carta2.txt` y `transcripcion_v2_carta2.txt` (Claude, 27 y 28 de diciembre). No se corrigen. La v3 corrige
  trece sitios vistos en la foto al revisar la carta 1; no es una lectura independiente y no entra en la comparación.
- **Lector B:** una sesión nueva de Claude. Ve solo las reglas de copia y los recortes de `datos/derivados/franjas_lectorB_carta2/`, hechos con
  `analisis/recortar_carta2_lectorB.py`. **No ve las fotos enteras:** en la página de al lado se trasluce la copia en claro de esta carta.
- Su archivo, `resultados/transcripcion_v1_carta2_lectorB.txt`, no se corrige nunca.

## Cómo se copia y cómo se comparan

- Los mismos signos, marcas y dudas que en la carta 1. Son 32 renglones: e01, e02, r01 a r22, p01 y v01 a v07. El r07 es el que la primera
  copia se saltó (allí se llama r06b), y los siguientes llevan un número más que en ella (r08 = r07 de antes… r22 = r21).
- Cada desacuerdo entre A (v2) y B lo mira un **tercer lector**, con el recorte, las dos opciones en orden sorteado y controles, sin saber de quién es
  cada una. Un **cuarto lector** mira solo las marcas. La copia de consenso (v4) toma lo que digan. No se decide por el sentido ni por la copia en claro.

## Predicción (sellada antes de la segunda lectura)

Esta carta tiene su copia en claro de la época (f. 296r-v), que da un juez de fuera. La clave que decide es la publicada (`anover1610`), sin tocarla:
no usó esta carta para nada. Medida: parecido letra a letra con el f. 296, con la regla de las marcas (`analisis/medir_copias_carta2.py`).

| Copia | Clave publicada |
|:---:|:---:|
| A v1 | 0,8015 |
| A v2 | 0,8222 |
| A v3 (trece sitios corregidos) | 0,8346 |

- **Se predice:** la copia de consenso da **0,8346 o más**, es decir, no queda por debajo de ninguna de las anteriores.
- **Lo refuta:** un valor menor que 0,8222. Entre los dos, resultado dudoso, y se dice.
- **Control:** se da también la copia B sola, sin el juicio del tercer lector.

**Límite, dicho de antemano:** los lectores son el mismo tipo de programa y pueden equivocarse igual. El texto en claro mide el conjunto, no cada signo:
la copia de la época no es letra a letra igual que la cifra.
