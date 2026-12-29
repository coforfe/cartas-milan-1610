# Segunda lectura de la carta 1 (BNE Mss/775, f. 294r-v): reglas · 2026-12-29

Escritas antes de hacer la segunda lectura. La pidió Cyphersolver (incidencia 4479): hasta ahora la carta tenía un solo lector.

## Quién lee y qué ve

- **Lector A:** `resultados/transcripcion_v1_carta1.txt` y `transcripcion_v2_carta1.txt` (Claude, 27 y 28 de diciembre). No se corrigen.
- **Lector B:** una sesión nueva de Claude. Ve solo este apartado de reglas, los recortes de `datos/derivados/franjas_lectorB/`
  (hechos con `analisis/recortar_carta1_lectorB.py`) y las dos fotos enteras. No ve la copia A, la clave, el texto ni la incidencia.
- Su archivo, `resultados/transcripcion_v1_carta1_lectorB.txt`, no se corrige nunca.

## Cómo se copia

Se anota lo que se ve, sin suponer qué significa. Un renglón de texto por renglón de la carta: `r01 grupo grupo grupo…`.

- **Grupos.** Separados por espacios, de izquierda a derecha. Los números van de dos en dos cifras casi siempre, y a veces de tres; los grupos de
  letras se copian en minúscula tal como se ven, mirando cada letra, sobre todo la vocal (a, e, i, o, u), que cambia el grupo.
- **Cifras y letras parecidas.** Decidir en cada caso por la forma: 6 o b, 0 u o, 1 o 7, 5 o s, 9 o g.
- **Figuras sueltas:** `R` = R grande con la pata larga; `G` = signo bajo con lazo y cola, parecido a «fi» o a una g de cola larga, que no es
  sílaba; `S` = trazo alto y curvo, como una s larga suelta; `l` = trazo vertical suelto; `A`, `B`, `C`, `V`, `O` = esas letras sueltas.
  Otra figura: `?[descripción breve]`.
- **Marcas, detrás del grupo:** `~` tilde o rasgo encima; `:` dos puntos encima o al lado; `.` un punto; `_` subrayado; `+` tachado.
- **Duda:** `?` pegado al grupo (`35?`). Si hay dos lecturas posibles, la mejor primero: `35/33?`.
- **Texto en letra corriente:** entre corchetes, `[poderlo mejor…]`. Los rasgos largos de cierre de renglón o de párrafo: `{rasgo}`.
- La tinta del revés, más clara y al revés, es del otro lado de la hoja: no se copia.

## Cómo se comparan

1. Se alinean las dos copias grupo a grupo y se cuenta en cuántos coinciden.
2. **Cada desacuerdo lo mira un tercer lector**, que recibe solo el recorte del signo y las dos lecturas en orden sorteado, sin saber de quién es cada
   una ni qué significan. Puede contestar que no es ninguna de las dos.
3. La copia de consenso (v3) toma lo que diga ese tercer lector. No se decide por el sentido. Lo que siga dudoso lleva `?`.
4. Después se pasa la clave, sin cambiarla, por las tres copias y se dice qué cambia en la lectura.

**Límite, dicho de antemano:** los tres lectores son el mismo tipo de programa y pueden equivocarse igual. No sustituye a una persona experta.
