# Cotejo v1: carta cifrada de las imágenes 42-43 y su texto en claro de las 43-44 (Mss/8695), 2026-12-27

Fuentes: `transcripcion_v1_mss8695_carta42.txt` (cifra) y `claro_mss8695_43-44.txt` (texto en claro). Conteos en `cotejo_carta42_conteos.txt` (`python3 -I analisis/cotejo_carta42.py .`).
Nada de esto se ha usado sobre la carta 2 del Mss/775 (reserva), y la carta 1 no se ha leído con ello.

## Tramos (comprobado)

Las frases en claro de la carta cifrada están, palabra por palabra, en el texto en claro, y separan cuatro tramos cifrados:

| Tramo | Grupos | Texto en claro que le corresponde |
|:---:|:---:|:---|
| S1 | 85 | «de las prevenciones que el Rey de Francia hazía para que los rebeldes poblasen y fortificassen a Isladeras y los ynconvinientes que dello podrían resultar, que es cossa que obliga a poner la cuydado en el remedio» |
| S2 | 5 | «de Francia» |
| S3 | 16 | «al secretario de mi embaxada residente allí» |
| S4 | 267 | «Y juntamente he escrito a Flandes … el remedio necessario, pues no es cossa que … dissimulación» (unas 115 palabras) |

Hay unos 0,8 grupos por sílaba: es una cifra **de sílabas y palabras**, no de letras (inferido). Los números de tres cifras parecen palabras enteras: 155, 156, 102.

## Anclas: lo que se repite en la cifra y en el claro a la vez

| En la cifra | Dónde | En el claro, en los dos sitios | Estado |
|:---|:---:|:---|:---|
| `35 26 pla` | a05 y d13 | «el remedio» (S1 «en el remedio»; S4 «se prevenga el remedio») | inferido, firme |
| `dar` | a05 y d11 | «cuydado» (S1 «la cuydado»: `fla dar`; S4 «particular cuydado»: `ya dar`) | inferido, firme |
| `18 45 47` | a03 y d04 | S1 y S4 comparten «rebeldes», «poblar-», «fortifica-»; no se sabe cuál | sin decidir |
| `bo 12 fal` | a02 y d04 | ídem | sin decidir |

## Final de S4, casado tramo a tramo (inferido)

Entre `dar` (= «cuydado») y `35 26 pla` (= «el remedio») hay 33 grupos para 31 sílabas:

| Cifra | Claro |
|:---|:---|
| `37` | y |
| `B fol` | me lo |
| `102` | avisareis |
| `hin 51 28` | para que (también en S1, donde el claro dice «para que») |
| `18 mol B` | con-for-me (`B` = «me», como en `B fol`) |
| `15 fol` | a lo (`15` = «a», como en `15 155` = «a Flandes»; `fol` = «lo») |
| `R V clo 33` | que de todas |
| `ba 32 cle 33 30 28 cle 28 56 mel 35 Je 29 73 70 35 28 fal xal` | partes se entendiere se prevenga (sin casar grupo a grupo: sobran grupos; puede haber nulos) |

Otras equivalencias que salen del contexto inmediato: `15 155` = «a Flandes»; `156` = «Francia» (S2).

## Comparación con la carta 1 del Mss/775 (comprobado, sin leerla)

- Comparten 48 de los 93 grupos distintos de la carta 1 y los números más frecuentes (28, 35, 33, 15), además de las parejas `35 28`, `35 26`, `51 28` y `35 33`.
- **Diferencia:** la carta 1 tiene `fel` 13 veces y `G` 9; aquí no hay `fel` (sí `fal`, `fol`, `fil`) y `g` sale dos veces. Puede ser la misma tabla con lecturas distintas de la vocal en la carta 1 (inferido: hay que volver a mirar esos `fel`), o una tabla parecida pero no igual.

## Límite y siguiente paso

- Un solo lector, sin segunda lectura; el claro tiene una palabra dudosa al final.
- Las equivalencias son provisionales y salen del mismo texto: **no son una lectura** hasta cerrar la tabla, sellarla y probarla en texto que no se usó para sacarla (la carta 1; al final, la carta 2).
- Siguiente: casar S1 y el resto de S4 grupo a grupo, con un programa que busque la asignación más coherente para todo el texto a la vez, y volver a mirar los `fel` de la carta 1.
