# Prueba 1 (Milán) · La tabla de la carta de las imágenes 42-43 del Mss/8695, en la carta 1 del Mss/775 (2026-12-27)

- **Scripts:** `analisis/alinear_carta42_v4.py . real E` (saca la tabla), `analisis/prueba_tabla1610_carta1.py . calibrar|comprobar` (la prueba).
- **Semillas:** 20290044 (alineación), 20290045 (prueba).
- **Orden:** tabla v1 escrita → calibración → predicción, tabla y programa sellados (commit 7f452af) → comprobación.
- **Resultados:** `resultados/prueba1_calibracion.json`, `resultados/prueba1_carta1.json`.
- **Predicción sellada:** `resultados/prueba1_prediccion.json` (huellas en `resultados/PREDICCIONES_SELLADAS.tsv`).

## Antes de mirar

- La tabla v1 sale solo de la carta de 5 de marzo de 160? (Mss/8695, imágenes 42-43) casada con su texto en claro (imágenes 43-44). El método se comprobó antes con un control: una tabla inventada del mismo tipo se recupera en un 98 %.
- La alineación real final (modelo E) da un valor coherente en el 70 % de las apariciones de grupos repetidos. Rasgo principal, visto antes del modelo E: los grupos de letras conservan la vocal y cambian la consonante (J+vocal = s+vocal; f·l = l+vocal; cl+vocal = t+vocal; b+vocal = p+vocal).
- Superada si M1 ≥ 0,60 y M2 mayor que la mejor de 200 tablas barajadas; refutada si M1 < 0,40 o M2 ≤ su mediana.
- Calibración: el castellano cifrado con la tabla saca M2 entre −2,03 y −2,20 frente a una mejor barajada entre −2,68 y −2,85.

## Resultado

| Medida | Carta 1 | Umbral |
|:---|:---:|:---:|
| M1 cobertura | 0,83 | ≥ 0,60 |
| M2 nota | −2,338 | > −2,432 (mejor barajada) |
| Mediana de las barajadas | −2,850 | — |

- **Superada** según lo sellado (comprobado): la tabla v1 da en la carta 1 un texto más castellano que las 200 tablas barajadas.
- **El margen es pequeño** (0,09 sobre la mejor barajada; en el control positivo pasaba de 0,5): la tabla está incompleta y tiene valores sueltos mal puestos, o la carta 1 usa una tabla muy parecida pero no idéntica (inferido; no se puede separar con estos datos).
- **Lo que se ve en la salida, sin corregir nada:** «ca r le s ro ca» dos veces (Carles/Carlos Roca, de quien trata la carta según sus frases en claro); «que se ha», «cosas», «caso», «de Francia», «estar», «tan principal», «que en … haze tanta[s] prevenciones». El nombre no estaba en el texto con el que se sacó la tabla.
- Grupos de la carta 1 sin valor (29 distintos): números de tres cifras (101, 205, 230, 238), G, A, T, con, del, gli, gol, gul, hil, mi, mil, ni, pa, xul, yi, 08, 11, 17, 27, 3, 50, i, l, p.

## Límite

- Un solo lector en las dos transcripciones; el texto en claro tiene una palabra dudosa al final.
- La tabla v1 queda sellada tal cual. Corregirla con lo visto en la carta 1 es ya edición (tabla v2, en archivo nuevo); la carta 2 (reserva) sigue sin abrir y es la que podrá comprobar la tabla corregida.
