# Dos cartas en cifra de Felipe III sobre Carlos Roca (1610): lectura comentada

Biblioteca Nacional de España, Mss/775, ff. 294r-v y 298r-v (cifra) y f. 296r-v (copia en claro). Con ellas se ha usado la carta
de las imágenes 42-43 del Mss/8695, del mismo año y con la misma cifra. Fotos: BNE, dominio público, CC BY 4.0.

Versión 2, 27 de diciembre de 2026 (la v1 leía 17 renglones de la carta 1; la v2, con la tabla v4, 18). La transcripción, la tabla y la lectura las ha hecho un modelo de IA (Claude, de Anthropic),
dirigido por el autor del proyecto. **Ninguna persona experta las ha revisado todavía.**

> **Corrección (27 de diciembre de 2026).** La cifra ya estaba publicada: la reconstruyó Alberto Garvía García (Zenodo, 2026, doi 10.5281/zenodo.24174363) y la recoge Cyphersolver (`anover1610`), con añadidos de Damien Bauchau y Brice Dudout. Nuestra tabla se hizo sin conocerla. Las cartas del Mss/8695 de las imágenes 16 y 42-43 ya las había transcrito Brice Dudout, con sus claros de la época. La tabla v5 junta las dos claves (`resultados/edicion_v5_cartas.txt`); esta lectura sigue en la v4.

## En pocas palabras

- **La carta 2** (f. 298r-v) es la carta de Felipe III a **Carlos Roca**, escrita en Valladolid el 10 de abril de 1610 y puesta en
  cifra. La sigue una nota de **Andrés de Prada**, también en cifra. El f. 296r-v guarda una copia en claro de las dos. **Leída
  (comprobado):** la tabla v2, sellada antes de copiar esa hoja, reproduce el 67 % de sus letras. La mejor de 200 tablas barajadas
  llega al 25 %.
- **La carta 1** (f. 294r-v) trata del mismo asunto y no tiene copia en claro. **Leída en parte:** 18 de sus 21 renglones en cifra
  dan texto seguido. Lo que se lee: Carlos Roca debe acudir al conde de Fuentes y comunicarle todo; el rey le asegura su protección;
  él y los que vengan con él estarán seguros en estos reinos; no será entregado.
- **La tabla** sale de casar con su texto en claro la carta de las imágenes 42-43 del Mss/8695. Superó dos pruebas, con predicción
  sellada antes de mirar: la de la carta 1 y la de la carta 2, que estaba apartada.
- No hemos encontrado ninguna lectura anterior de estas dos cartas: no están en las listas de Cyphersolver. La búsqueda fuera de
  ahí está **sin hacer (NO VERIFICADO)**.

## Cómo se ha leído

| Paso | Qué se hizo | Resultado | Nivel |
|:---|:---|:---:|:---:|
| Tabla v1 | Cotejo grupo a grupo de la carta 42-43 (Mss/8695) con su texto en claro. El método se probó antes con una tabla inventada, y recuperaba el 98 % | 106 grupos | comprobado |
| Prueba 1 | Tabla v1 sellada, aplicada a la carta 1 (no usada para sacarla) | superada: cobertura 0,83; margen 0,09 | comprobado |
| Tabla v2 | v1 + marcos + 11 valores ajustados con la carta 1 (control del ajuste: 76 %) | sellada (commit da0852c) | comprobado |
| Prueba 2 | Tabla v2 aplicada a la carta 2, apartada desde el principio y copiada después del sellado | superada: cobertura 0,89; margen 0,21 | comprobado |
| Cotejo externo | Carta 2 con la tabla v2 frente a la copia en claro del f. 296 (no usada para ninguna tabla) | 0,673 de las letras; mejor barajada 0,253 | comprobado |
| Tabla v3 | Cotejo de las dos cartas con texto en claro (42-43 y carta 2) | 145 grupos | edición |
| Tabla v4 | v3 + dos valores que dan las dos copias en claro: 60 = po («poner», «podrá») y yi = persona («vuestra persona») | parecido con la copia del f. 296: 0,818 (v3: 0,810) | edición |
| Lectura de la carta 1 | Lectura línea a línea con la v4, cotejada letra a letra con su salida literal | 89 % de las letras leídas casan | edición |

La tabla v3 se sacó con la carta 2 y su copia: ya no hay texto apartado con el que comprobarla. La lectura de la carta 1 es, por tanto,
edición. Su respaldo son las pruebas 1 y 2, hechas con las tablas anteriores.

## El sistema de cifra

- **Números de una o dos cifras**: letras o sílabas sueltas. Valen lo mismo en las tres cartas, por ejemplo 15 = a, 28 = n, 33 = s,
  35 = e, 32 = r, 51 = co, 54 = de, 57 = do, 72 = ra, 73 = re, 76 = ro.
- **Grupos de letras con una vocal**: **conservan la vocal y cambian la consonante**, y lo hacen por «marcos» fijos (inferido, firme):
  - `J·` = s· (Ja sa, Je se, Ji si, Ju su);
  - `b·` = p· (ba pa, be pe, bo po);
  - `cl·` = t· (cla ta, cle te, clo to);
  - `f·l` = l· (fal la, fel le, fol lo, fil li);
  - `x·l` = g· (xal ga, xil gi, xol go);
  - `g·l` = d· (gol do, gul du);
  - `m·l` = la vocal sola (mel e, mol o).
- **Números de tres cifras y algunos grupos de letras**: palabras enteras. Entre ellos, 230 = Su Magestad, 221 = servicio,
  255 = vuestra, 259 = agora, 156 = Francia, 155 = Flandes, `bus` = carta, `pan` = rey, `par` = razón, `pla` = remedio,
  `per` = rebeldes, `dar` = cuidado, `ya` = particular.
- **Signos sueltos**: R y S = que, V = de, B = me, C = mi, A = ma.
- Tabla completa, con el origen de cada valor: `resultados/tabla_1610_v3.tsv`. Algunos grupos que salen una sola vez tienen en ella
  valores de dos palabras pegadas (`220`, `xul`, `lo`, `glis`). Son restos del cotejo automático y no deben tomarse como lectura.

## Carta 2 (f. 298r-v): Felipe III a Carlos Roca, Valladolid, 10 de abril de 1610

El texto es el de la copia en claro del f. 296r-v (`resultados/claro_mss775_f296.txt`), con la ortografía regularizada. La cifra lo
confirma (comprobado: `resultados/edicion_v3_cartas.txt`, carta 2). Las notas dicen dónde la cifra añade o difiere.

> La copia de la carta de Su Majestad para Carlos Roca. *[La cifra añade: «El Rey».]*
>
> Carlos Roca: He recibido vuestra carta de 30 de enero próximo pasado, y en vuestra creencia me ha referido la persona que aquí
> enviasteis todo lo que traía a cargo. Os agradezco mucho el celo que mostráis a mi servicio, correspondiendo en esto al que de sí
> [dieron] vuestros predecesores, que [lo] hicieron al Emperador mi señor, que haya gloria. Y he sido servido que acudáis al conde de
> Fuentes y le aviséis, y comuniquéis con él todo lo que aquí se me ha representado de vuestra parte y lo demás que tuviereis por
> decir. Yo le he ordenado que os oiga muy gratamente y os honre como lo merece vuestra persona, y que trate y asiente con vos todo lo
> que se hubiere de hacer. Lo que toca a la recompensa, más particularmente lo entenderéis de él. Y podéis estar muy cierto de que
> tendré con vos la cuenta que es razón, y conforme al servicio que me hiciereis será la merced que os mandaré hacer.
>
> De Valladolid, a 10 de abril de 1610. *[En claro en la carta cifrada.]*
>
> El original de esta carta, firmada de Su Majestad, queda acá. No se le envió ahora por el riesgo de que la cojan, y [...] se diese
> con ella a Carlos Roca, hallándose ahora en Italia. Así le podrá Vuestra Señoría asegurar que ésta es la causa de no enviarla
> ahora, hasta otra ocasión, que sepa que ha llegado ahí. — Andrés de Prada.

**Notas**

- «Hallándose»: en la copia la palabra está cortada en el borde («alla nd[...]»), y la cifra da «…n do se» (inferido). La copia lee
  «agora en Ita[lia]»; la cifra trae en ese lugar el grupo `136`, que no sale en otra parte.
- «Al Emperador mi señor»: la cifra da «hizieron al rey mi…» seguido de tres grupos (`220`, `cax`, `C22`) cuyo valor solo se conoce
  por esta frase. Si la cifra decía «rey» o «Emperador» queda **NO VERIFICADO**.
- La nota de Prada se dirige a «Vuestra Señoría». Que sea el conde de Fuentes es **inferido**, porque la carta manda a Roca acudir a él.
- La línea al pie del f. 298r, bajo la raya, es el comienzo de la nota: «el original desta carta firmada de Su Magestad».

## Carta 1 (f. 294r-v): sobre cómo recibir a Carlos Roca

No tiene copia en claro. Trae tres frases en claro, que dan el tema:

- «Que en los Reynos de Su Magestad el Sancto Officio de la Inquisicion no acostumbra inquerir de los casos [que] fuera dellos han
  sucedido, y que no cometiendoles…»
- «Su Magestad le mandara recompensar el servicio que le hiziere conforme a su grandeza…»
- «tratar de lo que toca a la recompensa…»

Lectura de la cifra con la tabla v4. Entre corchetes va lo que no se lee, y entre ¿? lo dudoso. Las líneas r12, r18 y v01 no
dan texto seguido y quedan sin leer.

| Línea | Lectura |
|:---:|:---|
| r01 | […] Su Majestad […] responderá a la persona que aquí ha |
| r02 | […] venido […] con que […] de Carles Roca, a que |
| r03 | se acuda al Conde y le avise […] y |
| r04 | comunique con él todo […] que ha |
| r05 | dado, y lo demás que tuviere que decir, que |
| r06 | Su Majestad le ha ordenado que le oiga muy grata- |
| r07 | mente y […] a las ¿otras? cosas que pide, que |
| r08 | que le asegurará Su Majestad la protección de [su] |
| r09 | persona y de los que con él vinieren, y que |
| r10 | por ¿ningún? caso ni […] que se haga a Su Majestad por |
| r11 | los de Francia y no será entregado el |
| r13 | compañía que |
| r14 | a él, dicho Carles Roca, y [a] los que con |
| r15 | él vinieren a estos reinos, que |
| r16 | el […] que estuvieren en […] y le que di- |
| r17 | -chos reinos que podrán estar seguros el |
| v02 | al Conde, que es de tan principal |
| v03 | que en Su Majestad hace tantas prevenciones que |

- **Cotejo letra a letra** (comprobado, `resultados/cotejo_lectura_carta1_v2.txt`): de las letras que esta lectura da por leídas,
  484 de 542 (89 %) están en la salida literal de la tabla. El resto son vocales o letras sueltas puestas por el sentido: «avise»,
  «muy», «ningún», «reinos», «estuvieren».
- **Lo que dice (inferido):** son las instrucciones para recibir a Carlos Roca. Ha de acudir al conde de Fuentes y comunicarle todo.
  El rey ha ordenado que se le oiga y le asegura su protección. Ni él ni los que vengan con él a estos reinos serán entregados, y
  estarán seguros; las frases en claro añaden que la Inquisición no pregunta por lo sucedido fuera de los reinos. Su servicio se le
  recompensará.
- «Carles Roca» en esta carta, «Carlos Roca» en la otra. Quién era, y por qué podía temer a la Inquisición o que lo entregaran a
  Francia, queda **NO VERIFICADO**. El tema cuadra con la primavera de 1610, cuando Enrique IV preparaba la guerra.

## La carta de las imágenes 42-43 del Mss/8695

Es la carta de Felipe III al conde de Fuentes con la que se sacó la tabla. Trata de las prevenciones del rey de Francia para que los
rebeldes poblaran y fortificaran («a Isladeras», dice la copia), y de la paz con los de las islas. Su texto en claro está en las imágenes 43-44 del mismo
tomo (`resultados/claro_mss8695_43-44.txt`). No es una lectura nueva: el claro de la época está en el tomo.

## Una tercera carta: Valladolid, 21 de febrero de 1610 (Mss/8695, imagen 16)

Original de Felipe III al conde de Fuentes, firmado «Yo el Rey» y «Andrés de Prada». Empieza en claro, *«Después que os escriví la carta cuyo duplicado va con esta»*, y sigue en cifra, unos 19 renglones y 425 grupos. **No se usó para hacer ninguna tabla.** Se copió el 27 de diciembre de 2026, con la tabla v4 ya publicada, y se leyó con ella sin cambiarla.

**Comprobado** (`analisis/comprobar_v4_carta16.py`, sin predicción sellada):
- La tabla v4 da valor a 376 de los 425 grupos (0,885).
- El texto se parece más al castellano del *Quijote* que con cualquiera de las 200 tablas barajadas: nota −2,217; la mejor barajada, −2,331.

**Inferido:** el grupo `25`, que no está en la tabla y sale 26 veces, vale **e** («se fue ofreciendo», «se entiende», «los bien»). No entra en la medida.

**Lectura de edición** (literal en `resultados/edicion_v4_carta16.txt`; ‹…› = sin leer; entre corchetes, lo que se suple):

> ‹…› que salga de Flandes y pase ‹…› para ‹…›; y os encargo ‹…› le recib[á]is, honréis y [a]cariciéis, y miréis por su persona ‹…› he recibido ‹…› de mi protección y [am]paro ‹…› por la poca ‹…› que ‹…› de sus promesas ‹…› Por una parte, ‹…› deseo de que se componga con él; por otra, procuréis ‹…› lo contrario, con la ‹…› que de vos me prometo; y remitiéndome ‹…› lo que toca ‹…› se fue ofreciendo; y porque se entiende que en Francia ‹…› para ‹…› consentirlo en ninguna manera sin tener orden mía para ello.

**Comentario** (inferido):
- El rey anuncia a Fuentes que alguien sale de Flandes y pasa a su gobierno. Le pide que lo reciba, lo honre y lo acaricie, y que mire por su persona bajo su protección y amparo.
- No debe consentir nada, «en ninguna manera», sin una orden del rey, porque en Francia se busca otra cosa.
- **Hipótesis, NO VERIFICADA:** encaja con la huida del príncipe de Condé, que en febrero de 1610 dejó Bruselas por Milán para escapar de Enrique IV. Si fuera así, el «Carlos Roca» de las cartas de abril podría ser el mismo asunto. Ningún grupo leído dice «Condé». El `133`, tras «pase el…», queda sin valor.

## Límites

- Un solo lector, un modelo de IA, para las tres cartas y la copia. Las dudas de la transcripción van marcadas con «?». La carta 2 se
  copió después del sellado, pero quien la copió ya conocía la tabla.
- La copia en claro del f. 296 tiene palabras cortadas en el borde derecho del vuelto, que no se han adivinado.
- La lectura de la carta 1 es edición, sin texto apartado. Tres de sus renglones en cifra no se leen.
- No se ha buscado en otros archivos quién era Carlos Roca, ni ninguna lectura anterior fuera de Cyphersolver.

## Archivos

| Archivo | Qué es |
|:---|:---|
| `resultados/transcripcion_v1_carta1.txt`, `..._carta2.txt`, `..._mss8695_carta42.txt` | Transcripciones de la cifra |
| `resultados/claro_mss775_f296.txt`, `resultados/claro_mss8695_43-44.txt` | Textos en claro de la época |
| `resultados/prueba1_resultado.md`, `resultados/prueba2_resultado.md` | Las dos pruebas selladas |
| `resultados/tabla_1610_v3.tsv`, `resultados/edicion_v3_cartas.txt` | Tabla v3 y salida literal línea a línea |
| `resultados/edicion_v3_medidas.json` | Cotejo con la copia del f. 296 |
| `resultados/tabla_1610_v4.tsv`, `resultados/edicion_v4_cartas.txt`, `resultados/edicion_v4_medidas.json` | Tabla v4, salida literal y medida |
| `resultados/lectura_carta1_v2.tsv`, `resultados/cotejo_lectura_carta1_v2.txt` | Lectura de la carta 1 y su cotejo (la v1, en `..._v1.tsv` y `cotejo_lectura_carta1.txt`) |
| `resultados/transcripcion_v1_mss8695_carta16.txt`, `resultados/edicion_v4_carta16.txt`, `resultados/comprobar_v4_carta16.json` | Carta del 21-II-1610: transcripción, salida literal y medida |
