# Dos cartas en cifra de Felipe III sobre Carlos Roca (1610): lectura comentada

Biblioteca Nacional de España, Mss/775, ff. 294r-v y 298r-v (cifra) y f. 296r-v (copia en claro). Con ellas se ha usado la carta
de las imágenes 42-43 del Mss/8695, del mismo año y con la misma cifra. Fotos: BNE, dominio público, CC BY 4.0.

Versión 6, 29 de diciembre de 2026 (la v1 leía 17 renglones de la carta 1; la v2, con la tabla v4, 18; la v3 usa la tabla v5, que suma la clave publicada; la v4 recoge las comprobaciones que propuso Cyphersolver y lee 19; la v5 parte de una segunda copia independiente de la carta 1 y la lee casi entera; la v6 hace lo mismo con la carta 2 y con su copia en claro). La transcripción, la tabla y la lectura las ha hecho un modelo de IA (Claude, de Anthropic),
dirigido por el autor del proyecto. **Ninguna persona experta las ha revisado todavía.**

> **Versión 6 (29 de diciembre de 2026).** Otro lector ha copiado a ciegas la carta 2, y otro su copia en claro. La primera copia de la cifra era buena: coinciden 487 de 514 signos. En la copia en claro nos habíamos equivocado en siete sitios. El más importante está al final: Carlos Roca no estaba en Italia, sino en **Francia**, y era él quien corría el riesgo si cogían la carta. Cyphersolver ya había leído en la cifra «sucediese correría», «seré servido» y «le advirtáis». La lectura de la carta 1 no cambia.

> **Versión 5 (29 de diciembre de 2026).** Daniel Bourdeau pidió en Cyphersolver una segunda copia de la carta 1, hecha por otro lector. La hemos hecho a ciegas. Nuestra primera copia fallaba en uno de cada diez signos. Con la copia corregida se leen 142 de sus 149 palabras en cifra. Se aplica también la regla de las marcas que publicó Brice Dudout: los signos con un rasgo encima o subrayados no cuentan. Se corrige lo que decíamos del «rey» de la carta 2, que sí está anulado.

> **Versión 4 (28 de diciembre de 2026).** Cyphersolver (Daniel Bourdeau, [aviso 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) propuso mirar en las fotos un renglón que podía faltar en la carta 2, los subrayados de su r07, seis valores de la tabla y algunos signos de la carta 1. Lo hemos comprobado: faltaba el renglón, y los seis valores entran en la edición. Dos mejoran el parecido con la copia en claro; cuatro no se pueden medir así, o lo bajan un poco (`xul`), y entran solo porque encajan en la carta 1. Detalle en «Cómo se ha leído» y en las notas de cada carta.

> **Corrección (27 de diciembre de 2026).** La cifra ya estaba publicada: la reconstruyó Alberto Garvía García (Zenodo, 2026, doi 10.5281/zenodo.24174363) y la recoge Cyphersolver (`anover1610`), con añadidos de Damien Bauchau y Brice Dudout. Nuestra tabla se hizo sin conocerla. Las cartas del Mss/8695 de las imágenes 16 y 42-43 ya las había transcrito Brice Dudout, con sus claros de la época. La tabla v5 junta las dos claves (`resultados/edicion_v5_cartas.txt`), y desde la versión 3 esta lectura la usa.

## En pocas palabras

- **La carta 2** (f. 298r-v) es la carta de Felipe III a **Carlos Roca**, escrita en Valladolid el 10 de abril de 1610 y puesta en
  cifra. La sigue una nota de **Andrés de Prada**, también en cifra. El f. 296r-v guarda una copia en claro de las dos. **Leída
  (comprobado):** la tabla v2, sellada antes de copiar esa hoja, reproduce el 67 % de sus letras. La mejor de 200 tablas barajadas
  llega al 25 %. Desde la versión 6 se lee seguida, salvo lo que corta el borde.
- **La carta 1** (f. 294r-v) trata del mismo asunto y no tiene copia en claro. **Leída casi entera (edición):** 142 de sus 149 palabras en
  cifra; 3 son dudosas y 4 no se leen. Es lo que el rey manda responder al enviado de Carlos Roca: que acuda al conde de Fuentes y le cuente
  todo; que el rey lo protege y no lo entregará aunque lo pida el rey de Francia; que la Inquisición no pregunta por lo hecho fuera; y que se le
  recompensará.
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
| Tabla v4 | v3 + dos valores que dan las dos copias en claro: 60 = po («poner», «podrá»; **error de copia nuestro**: en la foto pone `bo`, y 60 vale «o») y yi = persona («vuestra persona») | parecido con la copia del f. 296: 0,818 (v3: 0,810) | edición |
| Lectura de la carta 1 (v2) | Lectura línea a línea con la v4, cotejada letra a letra con su salida literal | 89 % de las letras leídas casan | edición |
| Tabla v5 | v4 + la clave publicada (Garvía García 2026; Cyphersolver `anover1610`): 131 grupos nuevos y 24 valores que mejoran el parecido con las dos copias | copia del f. 296: 0,844; claro de las imágenes 43-44: 0,899 | edición |
| Lectura de la carta 1 (v3) | La misma lectura, revisada sobre la salida literal de la v5 | 92 % de las letras leídas casan | edición |
| Transcripción v2 de la carta 2 | Se añade el renglón r06b, que la v1 se saltó (visto en la imagen 301 a propuesta de Cyphersolver) | copia del f. 296 con la v5: 0,848 → 0,867 | comprobado |
| Tabla v6 | v5 + los valores que propone Cyphersolver y pasan la regla de la v5: 17 = d y 85 = agora | copia del f. 296: 0,874 | edición |
| Tabla v6b | v6 + G = s, gol = ministro, i = cho y xul = gu, que no se pueden medir con las copias en claro y encajan en la carta 1 | — | edición, inferido |
| Lectura de la carta 1 (v4) | Lectura revisada sobre la v6b y la transcripción v2 de la carta 1 (tres signos copiados otra vez) | 95 % de las letras leídas casan | edición |
| Segunda copia de la carta 1 | Otro lector, a ciegas; un tercero juzga los desacuerdos y un cuarto, las marcas | 291 de 328 signos iguales; 27 de 30 desacuerdos, para la copia nueva | comprobado |
| Medida de las copias | La clave publicada, sin cambiarla, sobre cada copia; nota por palabras | −2,751 → −2,439; mejor barajada, −2,949 | comprobado |
| Tabla v7 | v6b + once valores, casi todos de la clave publicada, y la regla de las marcas | copia del f. 296: 0,874 → 0,882 | edición |
| Lectura de la carta 1 (v5) | Lectura sobre la copia de consenso y la tabla v7 | 142 de 149 palabras; 99 % de las letras leídas casan | edición |
| Segunda copia de la carta 2 | Otro lector, a ciegas; un tercero juzga las dudas y un cuarto, las marcas | 487 de 514 signos iguales; 25 de 27 dudas, para la copia nueva | comprobado |
| Predicción L2 | La clave publicada, sin cambiarla, sobre la copia de consenso; sellada antes de la segunda lectura: 0,8346 o más | **0,8300: dudosa** (la refutaba menos de 0,8222) | comprobado |
| Segunda copia del texto en claro | Otro lector, sin ver la primera ni la cifra | siete sitios corregidos | comprobado |
| Tabla v8 | v7 + seis valores; seis marcas que no anulan | copia del f. 296: 0,882 → 0,905; con la copia en claro corregida, 0,932 | edición |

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
- **Signos sueltos**: R y S = que, V = de, B = me, C = mi, A = ma; G (g de cola larga) = s, desde la v6b.
- **Las marcas.** La regla la publicó Brice Dudout en Cyphersolver el 23 de diciembre de 2026 (`anover1610`, `contributor_dudout_bne8695`), con
  cartas del rey que tienen copia en claro. **Un rasgo encima o un subrayado anulan el signo. Dos puntos encima lo doblan** (`15:` = aa, `32:` = rr,
  `68:` = nn). `S:`, con los dos puntos al lado, es «qui». Aquí se cumple en la carta 2: al aplicarla, el parecido con su copia sube de 0,875
  a 0,882 (comprobado con la transcripción v3).
  **Qué no es una marca (v6).** Con la copia de consenso, seis «rasgos encima» no anulan nada: el valor del signo hace falta en la frase. En `yi`
  (dos veces) y en `mil` es el punto de la i, grueso o en forma de acento o de circulito. En `hol` es un lazo pegado a la l; en `e`, un gancho; en
  un `35`, una coma (inferido: lo decide la copia en claro). Sí anulan la tilde de `30`, el rasgo en T de `pan` y `40` y los subrayados.
- Tabla completa, con el origen de cada valor: `resultados/tabla_1610_v8.tsv` (las anteriores siguen en sus archivos). Algunos grupos que salen una sola vez tienen en ella
  valores de dos palabras pegadas (`220`, `glis`). Son restos del cotejo automático y no deben tomarse como lectura.

## Carta 2 (f. 298r-v): Felipe III a Carlos Roca, Valladolid, 10 de abril de 1610

El texto es el de la copia en claro del f. 296r-v (`resultados/claro_mss775_f296_v2.txt`), con la ortografía regularizada. La cifra lo
confirma renglón a renglón (comprobado: `resultados/edicion_v8_carta2.txt`). Las notas dicen dónde la cifra añade o difiere.

> La copia de la carta de Su Majestad para Carlos Roca. *[La cifra añade: «El Rey».]*
>
> Carlos Roca: He recibido vuestra carta de 30 de enero próximo pasado, en cuya creencia me ha referido la persona que aquí
> enviasteis todo lo que traía a cargo. Os agradezco mucho el celo que mostráis a mi servicio, correspondiendo en esto al que decís
> que vuestros predecesores hicieron al Emperador mi señor, que haya gloria. Y seré servido que acudáis al conde de
> Fuentes y le advirtáis, y comuniquéis con él todo lo que aquí se me ha representado de vuestra parte y lo demás que tuviereis por
> decir. Yo le he ordenado que os oiga muy gratamente y os honre como lo merece vuestra persona, y que trate y asiente con vos todo lo
> que se hubiere de hacer. Lo que toca a la recompensa, más particularmente lo entenderéis de él. Y podéis estar muy cierto de que
> tendré con vos la cuenta que es razón, y conforme al servicio que me hiciereis será la merced que os mandaré hacer.
>
> De Valladolid, a 10 de abril de 1610. *[En claro en la carta cifrada.]*
>
> El original de esta carta, firmada de Su Majestad, queda acá. No se le envía ahora a Vuestra Excelencia por el riesgo de que la cojan, y el que, si
> sucediese, correría Carlos Roca, hallándose ahora en Francia. Y así le podrá Vuestra Excelencia asegurar que ésta es la causa de no
> enviarla ahora, hasta otra ocasión, cuando sepa que ha llegado ahí. — Andrés de Prada.

**Notas**

- «Hallándose»: en la copia la palabra está cortada en el borde («alla nd[...]»), y la cifra da «…n do se» (inferido).
- **«En Francia»** (comprobado). **Corrección:** hasta la versión 5 leíamos «agora en Ita[lia]». La copia en claro pone «fr.ª», y la cifra, `156`,
  que vale Francia; lo habíamos copiado como `136`. Lo vieron por separado el lector de la cifra y el de la copia en claro.
- **«Y el que, si sucediese, correría Carlos Roca»** (comprobado en la cifra: `ji ju 48 56 35 je 51 73: 74 15`). **Corrección:** leíamos «se diese
  con ella a Carlos Roca». La copia pone «[...]çediesse correria». Cyphersolver ya lo leía así en la cifra. El segundo lector de la copia en claro
  vio la «ç», pero no reconoció la palabra «correria». «Y el que» está casi todo en lo que corta el borde (inferido).
- **«Seré servido», «le advirtáis»** (comprobado en la foto y en la cifra: `je 73 je 32 75 ni 57`, `15 17 75 ni 32 cla O`). **Corrección:** leíamos «he
  sido servido» y «le aviséis». Cyphersolver también lo leía ya así.
- «En cuya creencia»: lo dice la copia en claro. La cifra no trae «cuya», y escribe `14 73 35 28 49 15`, que da «breencia».
- «Será la merced»: el signo es `fun`, no `hin` («para que»), y ocupa el sitio de «merced» (inferido: sale una vez).
- «Hasta otra ocasión, cuando sepa»: en la copia, «q[uan]do s[...]»; antes leíamos «que V. S.». En la cifra, `hol ho po` (inferido). El primer signo
  lleva un lazo que quizá indica «otra» y no «otro» (NO VERIFICADO).
- La cifra dice «acudáis al Conde», sin «de Fuentes»; el nombre lo da la copia en claro.
- «Correspondiendo en esto al que decís que vuestros predecesores hicieron»: la copia escribe «de si q[ue] v[uest]ros», y la cifra lo aclara:
  `54 38 O R 254` = «de z is que vuestro», o sea, «dezís que vuestros» (comprobado en la salida literal; Cyphersolver lo lee igual). Hasta la
  versión 4 suplíamos aquí «de sí [dieron]», y sobraba. Está en un renglón de la cifra (r06b) que la transcripción v1 se saltó.
- «Al Emperador mi señor»: la cifra da «hizieron al rey mi señor emperador mi señor». **Corrección:** la versión 4 decía que `pan` (rey) no
  está anulado. No está subrayado, pero lleva encima un rasgo en forma de T, como el `40` de r19 (comprobado en la foto). Así que las tres
  palabras «rey mi señor» están anuladas, y la cifra dice lo mismo que la copia: «al Emperador mi señor». El último grupo está cortado por el
  borde y parece «C 220» (NO VERIFICADO).
- «Como lo merece» y «como más particularmente»: el signo es `bru` (como), y no `bu` (comprobado en la foto). La transcripción v3 de la carta 2
  corregía trece sitios como este; la v4 sale de dos copias completas e independientes.
- La nota de Prada se dirige a «Vuestra Excelencia» en la cifra (`259`). En la copia en claro se lee «V. S.ª» o «V. E.ª», y no es seguro. Que sea el conde de Fuentes es **inferido**, porque la carta manda a Roca acudir a él.
- La línea al pie del f. 298r, bajo la raya, es el comienzo de la nota: «el original desta carta firmada de Su Magestad».

## Carta 1 (f. 294r-v): lo que el rey manda responder al enviado de Carlos Roca

No tiene copia en claro. Mezcla renglones en cifra con frases en claro. En esta versión las frases en claro van enteras, copiadas de la foto.

**Texto seguido.** En cursiva, lo que está en claro. `[x]` es un signo que no se lee; `¿ ?`, algo dudoso. Ortografía de la época.

> Lo que Su Magestad manda responder a la persona que aquí ha venido en nombre de Carlos Roca: que acuda al Conde y le advierta y comunique
> con él todos los avisos que ha dado y lo demás que tuviere que dezir, que Su Magestad le ha ordenado le oiga muy gratamente y `[pa]` a las
> tres cosas que pide.
>
> [1] Le asegura Su Magestad la protección de su persona y de las que con él vinieren, y que por ningún caso ni instancia que se haga a Su
> Magestad por los Reyes de Francia y `[con]` no será entregado él ni ninguno de los que ¿vinieren en su? compañía.
>
> 2 *Que en los Reynos de su M[agesta]d el sancto off[ici]o de la inquisicion no acostumbra inquerir de los casos q[ue] fuera dellos han
> sucedido y q[ue] no cometiendolos* el dicho Carlos Roca y los que con él vinieren, el tiempo que estuvieren en los dichos reynos podrán
> estar seguros él y los suyos.
>
> *Su M[agesta]d le mandara recompensar el serui[ci]o q[ue] le hiziere conforme a su grandeza y q[ue] p[ar]a poderlo mejor hazer quiere
> q[ue]* pues `[b…]` al Conde, que es ministro tan principal, quien Su Magestad haze tanta `[lo]`, *trat[e] de lo q[ue] toca a la recompensa
> y q[ue] por su medio s[e] asiente lo q[ue] se huvi[er]e de hazer, pues como p[er]son[a] de tanta experiencia le sabra dar su deuido* […]

**Renglón a renglón** (solo la cifra; `resultados/lectura_carta1_v5.tsv`):

| Línea | Lectura |
|:---:|:---|
| r01 | Lo que Su Magestad manda responder a la persona que aquí ha |
| r02 | venido en nombre de Carlos Roca |
| r03 | que acuda al Conde y le advierta y |
| r04 | comunique con él todos los avisos que ha |
| r05 | dado y lo demás que tuviere que dezir |
| r06 | que Su Magestad le ha ordenado le oiga muy grata- |
| r07 | mente y [pa] a las tres cosas que pide |
| r08 | le asegura Su Magestad la protección de su |
| r09 | persona y de las que con él vinieren y que |
| r10 | por ningún caso ni instancia que se haga a Su Magestad por |
| r11 | los Reyes de Francia y [con] no será entregado él |
| r12 | ni ninguno de los que ¿vinieren? ¿en? ¿su? |
| r13 | compañía |
| r14 | el dicho Carlos Roca y los que con |
| r15 | él vinieren (anulado: a en estos reynos) |
| r16 | el tiempo que estuvieren en (anulado: esi) los di- |
| r17 | chos reynos podrán estar seguros él |
| r18 | y los suyos |
| v01 | pues [b...] |
| v02 | al Conde que es ministro tan principal |
| v03 | quien Su Magestad haze tanta [lo] |

- **Cuánto se lee** (`resultados/cotejo_lectura_carta1_v5.txt`): 142 de las 149 palabras en cifra; 3 son dudosas y 4 quedan sin leer. De
  las letras leídas, 573 de 580 (99 %) están en la salida literal de la tabla v7.
- **La segunda copia** (comprobado). Un segundo lector copió la carta entera sin ver la primera copia, la clave ni la lectura. Las dos copias
  coinciden en 291 de 328 signos (89 %). Un tercer lector juzgó 30 desacuerdos sin saber de quién era cada opción: dio la razón a la copia nueva
  en 27, y acertó los 12 controles. Un cuarto miró solo las marcas y coincidió con la copia nueva en 46 de 47 sitios. **Nuestra primera copia
  fallaba en uno de cada diez signos.** La copia de consenso es `resultados/transcripcion_v3_carta1.txt`.
- **Mejora sin tocar la clave** (comprobado, `resultados/medida_copias_carta1.json`). Con la clave publicada, sin cambiarla, la nota por palabras
  del *Quijote* pasa de −2,751 con la copia anterior a −2,439 con la de consenso; la mejor de 200 claves barajadas da −2,949. La nota por
  tríos de letras no cambia (−2,172 y −2,169): no distingue «les» de «los». La medida por palabras se añadió al ver eso.
- **Lo que se corrige:**
  - es **Carlos** Roca, no «Carles»: el signo es `fol` (lo), y lo copiamos como `fel` (le) nueve veces;
  - r01 empieza «Lo que Su Magestad manda responder»; antes «[…] responderá»;
  - r11 dice «no será entregado él ni ninguno de los que…»;
  - r13 es solo «compañía»; r18, «y los suyos»; r04, «todos los avisos».
- **Signos anulados** (la regla es de Brice Dudout; véase «El sistema de cifra»). Al final de r15 hay diez signos marcados que dicen «a en
  estos reynos». El secretario los anuló, y siguió con «el tiempo que estuvieren en los dichos reynos». En r16 anuló otros tres.
- **Lo que queda dudoso o sin leer:**
  - `pa` (r07): por el sitio, un verbo. `con` (r11): por el sitio, otro rey o país, porque dice «los Reyes de Francia y…» (inferido);
  - `lo` (v03): la clave publicada le da «prevención», que aquí no encaja. Tras `lo` hay un 50 anulado;
  - v01: «pues» y un signo más, `11?` (b), junto al pliegue. Al volver al claro el texto sigue con «al Conde»;
  - r12, final: los signos están medio tapados por el pliegue. «Vinieren en su» se propone por el sentido;
  - r17 «podrán»: la cifra trae `15` (a) donde haría falta `17` (d). Los dos lectores ven 15; parece un descuido del secretario (inferido);
  - `gel` = manda sale de la clave publicada; aquí lleva detrás dos trazos cruzados que no sabemos qué añaden.
- **Qué es (inferido).** No es una carta a Roca. Es la respuesta que el rey manda dar a su enviado, punto por punto. Los números del margen (un
  «2» en claro, y lo que parece un «1» en r08) cuentan las «tres cosas que pide»: que lo protejan y no lo entreguen, que la Inquisición no le
  pida cuentas, y la recompensa.
- Quién era Carlos Roca queda **NO VERIFICADO**. Que temiera ser entregado al rey de Francia se deduce de lo que se le promete. El tema cuadra con la
  primavera de 1610, cuando Enrique IV preparaba la guerra.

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

- La carta 1 tiene ya dos copias independientes, pero **todos los lectores son el mismo tipo de programa** (modelos Claude) y pueden compartir
  errores. No sustituyen a una persona. El segundo lector veía las frases en claro de la carta, que están en la misma foto.
- La carta 2 y su copia en claro tienen también dos copias independientes, con el mismo límite. Las cartas del Mss/8695 siguen con un solo lector.
- La carta 2 ya no puede probar ninguna tabla nuestra: las v3 a v8 se ajustaron con ella, y la copia en claro corregida usó la cifra en tres dudas.
  Cuatro valores de la v8 (`fun`, `ho`, `po`, `lt`) se apoyan solo en esa copia, en un sitio cada uno. El `24` que va delante de `lt` no se explica.
- La copia en claro del f. 296 tiene palabras cortadas en el borde derecho del vuelto, que no se han adivinado.
- La lectura de la carta 1 es edición, sin texto apartado. Cuatro palabras no se leen y tres son dudosas. Algunos valores (G, gol, i, xul, hilp,
  gli) se aceptan sobre todo porque encajan en ella.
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
| `resultados/transcripcion_v2_carta1.txt`, `resultados/transcripcion_v2_carta2.txt` | Transcripciones v2 (carta 1: tres signos copiados otra vez; carta 2: el renglón r06b) |
| `resultados/tabla_1610_v6.tsv`, `resultados/edicion_v6_cartas.txt`, `resultados/edicion_v6_medidas.json` | Tabla v6, salida literal y medidas de las seis propuestas de Cyphersolver |
| `resultados/tabla_1610_v6b.tsv`, `resultados/edicion_v6b_cartas.txt` | Tabla v6b y salida literal que usaba la versión 4 |
| `resultados/transcripcion_v1_carta1_lectorB.txt`, `analisis/protocolo_segunda_lectura_carta1.md` | Segunda copia de la carta 1, hecha a ciegas, y sus reglas |
| `resultados/comparacion_lectores_AB_carta1.tsv`, `resultados/juicio_ciego_carta1_*.tsv`, `resultados/juicio_marcas_carta1_*.tsv` | Comparación de las dos copias, juicio de los desacuerdos y de las marcas |
| `resultados/transcripcion_v3_carta1.txt`, `resultados/transcripcion_v3_carta2.txt` | Copia de consenso de la carta 1; carta 2 con trece sitios corregidos |
| `resultados/medida_copias_carta1.json` | Las dos claves, sin cambiarlas, sobre las cuatro copias |
| `resultados/tabla_1610_v7.tsv`, `resultados/edicion_v7_cartas.txt`, `resultados/edicion_v7_medidas.json` | Tabla v7, salida literal y medida que usa la lectura de la carta 1 |
| `resultados/transcripcion_v1_carta2_lectorB.txt`, `analisis/protocolo_segunda_lectura_carta2.md` | Segunda copia de la carta 2, hecha a ciegas, y sus reglas con la predicción sellada |
| `resultados/comparacion_lectores_AB_carta2.tsv`, `resultados/juicio_ciego_carta2_*.tsv`, `resultados/juicio_marcas_carta2_*.tsv` | Comparación de las dos copias, juicio de las dudas y de las marcas |
| `resultados/transcripcion_v4_carta2.txt`, `resultados/medida_copias_carta2.json` | Copia de consenso de la carta 2 y medida sellada |
| `resultados/claro_mss775_f296_lectorB.txt`, `resultados/claro_mss775_f296_v2.txt` | Segunda copia del texto en claro y versión corregida, con el motivo de cada cambio |
| `resultados/tabla_1610_v8.tsv`, `resultados/edicion_v8_carta2.txt`, `resultados/edicion_v8_medidas.json` | Tabla v8, salida literal de la carta 2 y medidas |
| `resultados/lectura_carta1_v5.tsv`, `resultados/cotejo_lectura_carta1_v5.txt` | Lectura v5 de la carta 1 y su cotejo |
| `resultados/lectura_carta1_v4.tsv`, `resultados/cotejo_lectura_carta1_v4.txt` | Lectura v4 de la carta 1 y su cotejo (las anteriores, en `..._v1.tsv` a `..._v3.tsv` y sus cotejos) |
| `resultados/transcripcion_v1_mss8695_carta16.txt`, `resultados/edicion_v4_carta16.txt`, `resultados/comprobar_v4_carta16.json` | Carta del 21-II-1610: transcripción, salida literal con la v4 y medida |
