# Prueba 2 (Milán) · La tabla v2 en la carta 2 del Mss/775, la parte apartada (2026-12-27)

- **Scripts:** `analisis/tabla_1610_v2.py .` (saca la tabla v2), `analisis/prueba_tabla1610_carta2.py . calibrar|comprobar` (la prueba).
- **Semillas:** 20290046 (tabla v2), 20290047 (prueba).
- **Orden:** tabla v2 → calibración → predicción, tabla y programas sellados (commit da0852c) → transcripción de la carta 2 (`resultados/transcripcion_v1_carta2.txt`) → comprobación.
- **Resultados:** `resultados/prueba2_calibracion.json`, `resultados/prueba2_carta2.json`.
- **Predicción sellada:** `resultados/prueba2_prediccion.json` (huellas en `resultados/PREDICCIONES_SELLADAS.tsv`).

## Antes de mirar

- La carta 2 (f. 298r-v, imágenes 301-302) se declaró reserva antes de transcribir nada (commit 2237216) y no se había ampliado ni copiado hasta después del sellado.
- Superada si M1 ≥ 0,60 y M2 mayor que la mejor de 200 tablas barajadas; refutada si M1 < 0,40 o M2 ≤ su mediana. Previsión escrita: superada, con margen pequeño (0,05 a 0,15).
- M3 (v2 frente a v1) solo se anota: la calibración ya mostraba que sale negativa aunque la v2 sea la tabla verdadera.

## Resultado

| Medida | Carta 2 | Umbral |
|:---|:---:|:---:|
| Grupos | 493 | — |
| M1 cobertura | 0,89 | ≥ 0,60 |
| M2 nota | −2,416 | > −2,626 (mejor barajada) |
| Mediana de las barajadas | −3,011 | — |
| M3 (solo se anota) | −0,044 | — |

- **Superada** según lo sellado (comprobado), con más margen del previsto: 0,21 sobre la mejor barajada (en la prueba 1, 0,09).
- **Lo que se ve en la salida literal, sin corregir nada** (comprobado: está en `prueba2_carta2.json`): empieza «la co pi a … pa ra ca r lo s ro ca»; sale otra vez «ca r lo s ro ca» más adelante; «re co n pe n sa», «particular», «residente», «e s ta e s la ca u sa», «re p re se n ta do», «co r e s po n di e n do». La copia en claro de la carta 1 habla de la recompensa de Carlos Roca: el tema coincide (inferido).
- Grupos sin valor (29 distintos): números de tres cifras (136, 220, 221, 230, 255, 259), varios de dos (10, 17, 48, 50, 66, 71, 85) y grupos de letras nuevos (bus, cax, xil, xol, xul, holt, lt, par, hil, A, d, p).

## Límite

- Un solo lector. La transcripción se hizo después del sellado y sin consultar la tabla, pero quien copió ya conocía la tabla: no es una copia ciega (NO VERIFICADO que no haya influido en las lecturas dudosas, marcadas con ?).
- La marca `30^o` no se quitó (el programa sellado solo quita ? : ~ _): cuenta como grupo sin valor. No cambia el resultado: baja la cobertura, no la sube.
- La reserva ya está abierta y gastada. Lo que se corrija a partir de aquí (tabla v3, lectura) es edición y no tiene ya texto apartado con el que comprobarse.
