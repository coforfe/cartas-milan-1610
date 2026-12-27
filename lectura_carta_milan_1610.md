# Dos cartas en cifra de Felipe III sobre Carlos Roca (1610): lectura comentada

Biblioteca Nacional de España, Mss/775, ff. 294r-v y 298r-v (cifra) y f. 296r-v (copia en claro). Con ellas se ha usado la carta
de las imágenes 42-43 del Mss/8695, del mismo año y con la misma cifra. Fotos: BNE, dominio público, CC BY 4.0.

Versión 3, 27 de diciembre de 2026 (la v1 leía 17 renglones de la carta 1; la v2, con la tabla v4, 18; la v3 usa la tabla v5, que suma la clave publicada). La transcripción, la tabla y la lectura las ha hecho un modelo de IA (Claude, de Anthropic),
dirigido por el autor del proyecto. **Ninguna persona experta las ha revisado todavía.**

> **Corrección (27 de diciembre de 2026).** La cifra ya estaba publicada: la reconstruyó Alberto Garvía García (Zenodo, 2026, doi 10.5281/zenodo.24174363) y la recoge Cyphersolver (`anover1610`), con añadidos de Damien Bauchau y Brice Dudout. Nuestra tabla se hizo sin conocerla. Las cartas del Mss/8695 de las imágenes 16 y 42-43 ya las había transcrito Brice Dudout, con sus claros de la época. La tabla v5 junta las dos claves (`resultados/edicion_v5_cartas.txt`), y desde la versión 3 esta lectura la usa.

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
| Lectura de la carta 1 (v2) | Lectura línea a línea con la v4, cotejada letra a letra con su salida literal | 89 % de las letras leídas casan | edición |
| Tabla v5 | v4 + la clave publicada (Garvía García 2026; Cyphersolver `anover1610`): 131 grupos nuevos y 24 valores que mejoran el parecido con las dos copias | copia del f. 296: 0,844; claro de las imágenes 43-44: 0,899 | edición |
| Lectura de la carta 1 (v3) | La misma lectura, revisada sobre la salida literal de la v5 | 92 % de las letras leídas casan | edición |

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
  - `g·l` = d· (gol do; en la v5, `gul` = muy);
  - `m·l` = la vocal sola (mel e, mol o).
- **Números de tres cifras y algunos grupos de letras**: palabras enteras. Entre ellos, 230 = Su Magestad, 221 = servicio,
  255 = vuestra, 156 = Francia, 155 = Flandes, `bus` = carta, `pan` = rey, `par` = razón, `pla` = remedio,
  `per` = rebeldes, `dar` = cuidado, `ya` = particular.
- **Signos sueltos**: R y S = que, V = de, B = me, C = mi, A = ma.
- Tabla completa, con el origen de cada valor: `resultados/tabla_1610_v5.tsv` (la v3 y la v4 siguen en sus archivos). Algunos grupos que salen una sola vez tienen en ella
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

Lectura de la cifra con la tabla v5. Entre corchetes va lo que no se lee, y entre ¿? lo dudoso. Las líneas r12, r18 y v01 no
dan texto seguido y quedan sin leer.

| Línea | Lectura |
|:---:|:---|
| r01 | […] Su Majestad […] responderá a la persona que aquí ha |
| r02 | […] venido […] con que […] de Carles Roca, a que |
| r03 | […] que acuda al Conde y le ¿advierta? y |
| r04 | comunique con él todos […] aviso que ha |
| r05 | dado, y lo demás que tuviere que decir, que |
| r06 | Su Majestad le ha ordenado que le oiga muy grata- |
| r07 | mente y […] a las ¿otras? cosas que pide, que |
| r08 | que le asegurará Su Majestad la protección de [su] |
| r09 | persona y de los que con él vinieren, y que |
| r10 | por ¿ningún? caso ni instancia que se haga a Su Majestad por |
| r11 | los de Francia y […] no será entregado el |
| r13 | compañía que |
| r14 | a él, dicho Carles Roca, y [a] los que con |
| r15 | él vinieren a estos reinos, que |
| r16 | el tiempo que estuvieren en […] y le que di- |
| r17 | -chos reinos que podrán estar seguros el |
| v02 | al Conde, que es de tan principal |
| v03 | que en Su Majestad hace tantas prevenciones que |

- **Cotejo letra a letra** (comprobado, `resultados/cotejo_lectura_carta1_v3.txt`): de las letras que esta lectura da por leídas,
  523 de 567 (92 %) están en la salida literal de la tabla v5. El resto son vocales o letras sueltas puestas por el sentido, sobre
  todo en «ningún», «asegurará» y «dichos». Con la v4 casaban 484 de 542 (89 %).
- **Lo que cambia con la v5** (comprobado en la salida literal): «muy», «vinieren», «reinos», «estuvieren» y «decir», que antes se
  suplían por el sentido, ya salen de la tabla. Tres grupos que no tenían valor se leen con valores de la clave publicada: `101` =
  aviso (r04), `205` = instancia (r10) y `238` = tiempo (r16). En r03 la v5 da «a o u i er ta», que encaja mejor con «advierta» que
  con «avise»; queda dudoso, porque la carta 2 dice en el mismo paso «le aviséis».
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

## Una tercera carta: San Lorenzo, 21 de febrero de 1610 (Mss/8695, imagen 16), sobre el príncipe de Condé

Original de Felipe III al conde de Fuentes, firmado «Yo el Rey» y «Andrés de Prada». Empieza en claro, *«Después que os escriví la carta cuyo duplicado va con esta»*, y sigue en cifra, unos 19 renglones y 425 grupos. **No se usó para hacer ninguna tabla.** Se copió el 27 de diciembre de 2026, con la tabla v4 ya publicada, y se leyó con ella sin cambiarla.

> **No es una lectura nueva.** La carta tiene en el mismo tomo su texto en claro de la época: empieza en la imagen 15 y acaba en la mitad izquierda de la imagen 16, al lado de la cifra; no lo vimos al copiarla. Brice Dudout transcribió en Cyphersolver la cifra y ese claro (`anover1610`, carpeta `contributor_dudout_bne8695`, 23 de diciembre de 2026). El lugar de la fecha es «S.t Lor.ço», San Lorenzo (comprobado en la foto); las versiones anteriores decían Valladolid por error.

**Comprobado con la tabla v4** (`analisis/comprobar_v4_carta16.py`, sin predicción sellada):
- La tabla v4 da valor a 376 de los 425 grupos (0,885).
- El texto se parece más al castellano del *Quijote* que con cualquiera de las 200 tablas barajadas: nota −2,217; la mejor barajada, −2,331.

**El claro de la época:**
- **Comprobado** en nuestra imagen 16: el final, «…y porque se entiende que en Fran[cia] dessean que el Pr[íncip]e vaya a Roma, estaréis advertido para no consentirlo de ninguna manera sin tener orden mía para ello».
- **Según la transcripción de Dudout** (NO VERIFICADO por nosotros: no tenemos la imagen 15), empieza «A tocante al P(rincipe) de Conde he resuelto que salga de Fland(e)s y passe a esse estado». El rey manda a Fuentes recibir al príncipe bajo su protección y amparo. Le pide también que, aunque muestre en público deseo de que se componga con el rey de Francia (inferido), procure en secreto lo contrario.

**Con la tabla v5** (salida literal en `resultados/edicion_v5_cartas.txt`). La v5 lleva la clave publicada, así que esto no es una prueba. El grupo `yal`, que esa clave lee «Príncipe», sale tres veces. En la salida literal se leen, entre otras, «al Principe», «que salga de flandes i pase a el estado», «por la poca seguridad que», «con la prudencia que de uos me prometo» y «que el Principe uaia a Roma» (comprobado). Al grupo `25` le dábamos el valor **e** por inferencia, y la clave publicada le da el mismo. No se ha medido letra a letra el parecido con el claro (NO VERIFICADO).

**Lo que cambia respecto a la versión anterior.** La hipótesis del príncipe de Condé, que dábamos como NO VERIFICADA, la confirma el texto en claro de la época. Que el «Carlos Roca» de las cartas de abril tenga que ver con Condé sigue siendo una hipótesis (NO VERIFICADO).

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
| `resultados/tabla_1610_v5.tsv`, `resultados/edicion_v5_cartas.txt`, `resultados/edicion_v5_medidas.json` | Tabla v5, salida literal de las cuatro cartas y medidas |
| `resultados/lectura_carta1_v3.tsv`, `resultados/cotejo_lectura_carta1_v3.txt` | Lectura v3 de la carta 1 y su cotejo (las anteriores, en `..._v1.tsv`, `..._v2.tsv` y sus cotejos) |
| `resultados/transcripcion_v1_mss8695_carta16.txt`, `resultados/edicion_v4_carta16.txt`, `resultados/comprobar_v4_carta16.json` | Carta del 21-II-1610: transcripción, salida literal con la v4 y medida |
