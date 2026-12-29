# Dos cartas en cifra de Felipe III sobre Carlos Roca, 1610: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1610).

> **Estado:**
> - **La cifra ya estaba publicada**, aunque no lo supimos hasta el 27 de diciembre: es la de Felipe III de 1610 que reconstruyó [Alberto Garvía García (Zenodo, 2026)](https://doi.org/10.5281/zenodo.24174363) y que recoge [Cyphersolver, `anover1610`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/anover1610). Nuestra tabla se reconstruyó aparte, coincide con la suya en lo principal y pasó dos pruebas con predicción sellada. La edición v8 junta las dos y recoge las comprobaciones que propuso Cyphersolver.
> - **Carta 2:** leída entera, salvo lo que corta el borde, sobre dos copias independientes. Es la carta del rey a Carlos Roca, y su copia en claro de la época confirma la lectura.
> - **Carta 1:** leída casi entera, 142 de sus 149 palabras en cifra (edición), sobre dos copias independientes. No tiene copia en claro, y no hemos encontrado ninguna lectura anterior.
> - **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 29 de diciembre de 2026.*

En abril de 1610 la corte de Felipe III, en Valladolid, preparó dos cartas en cifra sobre un tal **Carlos Roca**. Iban para el gobierno de Milán, donde mandaba el conde de Fuentes. Se conservan en la Biblioteca Nacional de España, Mss/775, ff. 294r-v y 298r-v, junto con una copia en claro de la segunda (f. 296r-v).

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVII.

![A la izquierda, el principio de la copia en claro del f. 296r: «La copia de la carta de Su Magestad para Carlos Roca. Carlos Roca, he recivido vuestra carta de los 30 de Enero…»; a la derecha, el principio de la cifra del f. 298r: «fal 51 bi 15 54 fal bus 54 230 ba 72 47 32 fol 33 76 47», «35 26 pan» y los primeros renglones de números y sílabas](docs/img/carta2_copia_y_cifra.jpg)

*Carta 2. A la izquierda, la copia en claro (f. 296r); a la derecha, la misma carta en cifra (f. 298r). Las dos empiezan igual: «La copia de la carta de Su Magestad para Carlos Roca». Foto: Biblioteca Nacional de España, Mss/775, CC BY 4.0; recortada y montada.*

### Lo que sabemos

- **La clave no es nueva.** La misma cifra la había reconstruido Alberto Garvía García en noviembre de 2026 con cartas de Felipe III al conde de Añover; Cyphersolver la amplió con Damien Bauchau y Brice Dudout. Nuestra tabla, hecha sin conocerla, da el mismo valor en 69 de los 119 grupos que comparten, entre ellos los más frecuentes.
- **La tabla sale de otra carta.** En otro tomo de la BNE, el Mss/8695, hay una carta del rey a Fuentes del mismo año y con la misma cifra que trae al lado su texto en claro. Casando las dos, grupo a grupo, salió la tabla v1.
- **Prueba 1.** La tabla v1, sellada, lee la carta 1, que no se usó para sacarla. Cobertura 0,83, y texto más castellano que con cualquiera de 200 tablas barajadas.
- **Prueba 2.** La carta 2 se apartó desde el principio y no se copió hasta sellar la tabla v2. Cobertura 0,89, y un margen sobre la mejor barajada más del doble que en la prueba 1.
- **La copia de la época lo confirma.** La tabla v2, sellada antes de transcribir la copia del f. 296, reproduce el 67 % de sus letras; la mejor de 200 tablas barajadas, el 25 %.

- **La carta 1 es la respuesta al enviado de Roca**, punto por punto (inferido). Una segunda copia, hecha a ciegas por otro lector, corrigió uno de cada diez signos de la primera, y con ella se lee casi entera.

- **Carlos Roca estaba en Francia** en abril de 1610 (comprobado). Lo dicen la cifra (`156`) y la copia en claro («fr.ª»). Por eso no le mandan el original firmado: si lo cogían, el riesgo lo corría él.

### Lo que no sabemos

- **Quién era Carlos Roca**, y por qué podía temer a la Inquisición o que lo entregaran a Francia.
- **Cuatro palabras de la carta 1**, y tres más que son dudosas.
- **Cuánto fallan las transcripciones.** Las dos cartas tienen ya dos copias independientes, pero todos los lectores son modelos Claude.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** En la primavera de 1610 Enrique IV de Francia preparaba la guerra, y en abril firmó con el duque de Saboya el tratado de Bruzolo, contra el Milanesado español. Enrique IV fue asesinado el 14 de mayo, y el tratado quedó en nada.

**Qué preocupaba.** Las cartas no dicen qué ofrecía Carlos Roca, que estaba entonces en Francia. Por lo que se le promete, temía que lo entregaran al rey de Francia y que la Inquisición le pidiera cuentas (inferido). El original firmado se quedó en la Corte: si lo cogían, el riesgo lo correría él.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg"><img src="docs/img/retratos/1605_felipe_iii.jpg" width="110" alt="Retrato de Felipe III"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_III_de_Espa%C3%B1a">Felipe III</a></b><br>escribe</sub></td>
</tr>
</table>

- *Escribe:* **[Felipe III](https://es.wikipedia.org/wiki/Felipe_III_de_Espa%C3%B1a)**, rey de España.
- *Recibe:* **Carlos Roca**, de quien no hemos encontrado una biografía.
- *Se menciona a:* el **[conde de Fuentes](https://es.wikipedia.org/wiki/Pedro_Enr%C3%ADquez_de_Acevedo)**, Pedro Enríquez de Acevedo, gobernador de Milán, que murió en julio de 1610; y el Emperador, «mi señor, que haya gloria», a quien sirvieron los antepasados de Roca.
- *Firma la nota:* **[Andrés de Prada](https://es.wikipedia.org/wiki/Andr%C3%A9s_de_Prada)**, secretario de Estado.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Felipe III:** Pedro Antonio Vidal, 1617. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg)

</details>

<!-- /contexto -->

## Qué dicen las cartas, en español y en inglés

Lectura comentada completa: [en español](lectura_carta_milan_1610.md) · [in English](lectura_carta_milan_1610.en.md).

### Carta 2 · el rey a Carlos Roca, Valladolid, 10 de abril de 1610

- El rey ha recibido la carta de Roca de 30 de enero, y la persona que envió le ha contado lo que traía a cargo.
- Le agradece el celo en su servicio, el mismo que mostraron sus antepasados con el Emperador.
- Le manda acudir al conde de Fuentes y contarle todo. Fuentes lo oirá, lo honrará y tratará con él lo que haya que hacer, también la recompensa.
- Al pie, una nota de Andrés de Prada: el original firmado se queda en la Corte, por el riesgo de que lo cojan y por el que correría Roca, «hallándose ahora en Francia».

> «Carlos Roca, he recibido vuestra carta de 30 de enero próximo pasado […] y seré servido que acudáis al conde de Fuentes y le advirtáis y comuniquéis con él todo lo que aquí se me ha representado de vuestra parte […] y conforme al servicio que me hiciereis será la merced que os mandaré hacer.»

*In English.* The king thanks Carlos Roca for his zeal and tells him to go to the Count of Fuentes in Milan and tell him everything. Fuentes will hear him, honour him and settle his reward. Andrés de Prada adds that the signed original stays at court: it might be seized, and that would put Roca, who is now in France, in danger.

### Carta 1 · lo que el rey manda responder al enviado de Carlos Roca

- Que Roca acuda al Conde y le cuente todo. El rey ha ordenado al Conde que lo oiga «muy gratamente».
- A las «tres cosas que pide», el rey contesta:
  - lo protege, y no lo entregará ni a él ni a los suyos, aunque lo pida el rey de Francia;
  - la Inquisición «no acostumbra inquerir» lo sucedido fuera de los reinos, y en ellos estarán seguros;
  - le recompensará el servicio, y eso se tratará con el Conde.

> «Lo que Su Majestad manda responder a la persona que aquí ha venido en nombre de Carlos Roca: que acuda al Conde y le advierta y comunique con él todos los avisos que ha dado […]. Le asegura Su Majestad la protección de su persona y de las que con él vinieren, y que por ningún caso ni instancia que se haga a Su Majestad por los Reyes de Francia y […] no será entregado él ni ninguno de los que [vinieren en su] compañía.»

*In English.* Letter 1 is the answer to Roca's envoy. He is to go to the Count and tell him everything. The king protects him and will not hand him over, even if the King of France asks. The Inquisition does not inquire into what happened abroad. His service will be rewarded.

<!-- clave -->
## La clave y el sistema de cifrado

**Origen.** La cifra es la de Felipe III de 1610, ya reconstruida por [Alberto Garvía García (Zenodo, 2026)](https://doi.org/10.5281/zenodo.24174363) y recogida en [Cyphersolver, `anover1610`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/anover1610), con añadidos de Damien Bauchau y Brice Dudout. No lo sabíamos al empezar: nuestra tabla se reconstruyó aparte. Sale de casar la carta de las imágenes 42-43 del Mss/8695 con su texto en claro (tabla v1), de la carta 1 (v2) y de la carta 2 con su copia (v3). Las claves de la época que ya había en Cyphersolver para la correspondencia de Fuentes (`fuentes1605` y `vivas1610`) no dan castellano en la carta 1.

**El sistema** es un silabario con homófonos y un nomenclátor:
- **Números de una o dos cifras** para letras y sílabas: 15 = a, 28 = n, 33 = s, 35 = e, 51 = co, 54 = de, 57 = do, 73 = re, 76 = ro.
- **Grupos de letras con una vocal** que **conservan la vocal y cambian la consonante**, por marcos fijos:

| Marco | Vale | Ejemplos |
|:---:|:---:|:---:|
| J· | s· | Ja sa, Je se, Ji si, Ju su |
| b· | p· | ba pa, be pe, bo po |
| cl· | t· | cla ta, cle te, clo to |
| f·l | l· | fal la, fel le, fol lo, fil li |
| x·l | g· | xal ga, xil gi, xol go |
| g·l | d· | gol do |
| m·l | la vocal | mel e, mol o |

- **Números de tres cifras y algunos grupos de letras** para palabras: 230 = Su Magestad, 221 = servicio, 255 = vuestra, 156 = Francia, 155 = Flandes; bus = carta, pan = rey, par = razón, pla = remedio, per = rebeldes, dar = cuidado.
- **Signos sueltos:** R y S = que, V = de, B = me, C = mi, A = ma, G = s.
- **Las marcas** (regla publicada por Brice Dudout en Cyphersolver el 23 de diciembre de 2026): un rasgo encima del signo, o un subrayado, lo anulan; dos puntos encima lo doblan (`15:` = aa, `32:` = rr, `68:` = nn). `S:`, con los dos puntos al lado, es «qui». El punto de la i, aunque sea grande o en forma de acento, no es una de estas marcas (visto en `yi` y `mil`, carta 2).

**Los grupos más frecuentes en las tres cartas** (tabla v3):

| Grupo | Valor | Grupo | Valor | Grupo | Valor |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 35 | e | 28 | n | 33 | s |
| 15 | a | 37 | i | 54 | de |
| 26 | l | 32 | r | 51 | co |
| R | que | fal | la | fol | lo |
| fel | le | Je | se | cle | te |
| 230 | Su Magestad | 221 | servicio | 255 | vuestra |

La tabla completa, con el origen de cada valor, está en [`resultados/tabla_1610_v8.tsv`](resultados/tabla_1610_v8.tsv) (v8: la v7 más seis valores; las anteriores siguen en sus archivos). Los seis son 99 = assí, de la clave publicada, `d` = mo, que ya daba Cyphersolver, y cuatro que salen de la carta 2 y su copia: `fun` = merced, `ho` = ocasión, `po` = cuando y `lt` = trate. Estos cuatro están en un solo sitio cada uno (inferido). La v7 retiró un error nuestro: 60 no vale «po», sino «o», como en la clave publicada; donde leímos 60 pone `bo`. Algunos grupos que salen una sola vez tienen allí dos palabras pegadas (`220`, `glis`). Son restos del cotejo automático, no lecturas.
<!-- /clave -->

## Cambios recientes y conclusiones

### La carta 2, copiada otra vez a ciegas: Carlos Roca estaba en Francia · 29 de diciembre de 2026

![Arriba, dos renglones de cifra de la carta 2, f. 298v: «ji ju 48 56 35 je 51 73 74 15 47 32 fol 33 76 47» y «28 57 je 85 35 28 156 37 99 fel bo 17 72 259»; abajo, el mismo pasaje en la copia en claro del f. 296v: «cediesse correria Carlos Roca, alla nd…» y «agora en fr.ª y assi le podra…»](docs/img/carta2_correria_francia.jpg)

*Carta 2. Arriba, la cifra (f. 298v): «si sucediese correría Carlos Roca», «[hallá]ndose agora en **Francia** [`156`], y assí le podrá Vuestra Excelencia». Abajo, lo mismo en la copia en claro (f. 296v): «cediesse correria Carlos Roca…», «agora en **fr.ª**». Foto: Biblioteca Nacional de España, Mss/775, imágenes 302 y 300, CC BY 4.0; recortada y montada.*

Otro lector ha copiado la carta 2 sin ver nuestra copia, la clave ni la lectura. También hemos hecho una segunda copia del texto en claro.

- **La primera copia era buena** (comprobado). Coinciden 487 de 514 signos (95 %), más que en la carta 1 (89 %). Un tercero juzgó 27 dudas sin saber de quién era cada opción: 25 para la copia nueva, y 12 de 12 controles acertados.
- **La predicción sellada queda en duda.** Con la clave publicada, la copia de consenso tenía que parecerse a la copia en claro en 0,8346 o más. Da **0,8300**. No baja de 0,8222, que la habría refutado, pero tampoco llega.
- **Por qué no llega** (inferido, visto después). Los signos corregidos mejoran la medida. La bajan seis marcas que tomamos por rasgos de anular y no lo son. En `yi` (dos veces) y `mil`, por ejemplo, es el punto de la i. Sin esas seis da 0,8441, pero eso ya no cuenta como prueba.
- **Cambia el final de la carta** (comprobado en la cifra y en la copia). Habíamos leído «se diese con ella a Carlos Roca, hallándose ahora en Italia». Dice que, si la cogiesen, el riesgo lo «correría Carlos Roca, hallándose ahora en **Francia**». Cyphersolver ya había leído «sucediese correría» en la cifra. Lo nuevo es «Francia»: en la foto pone `156`, y nosotros habíamos copiado `136`.
- **Otros errores nuestros en la copia en claro.** Pone «seré servido», no «he sido»; «le advirtáis», no «le aviséis»; «en cuya creencia», «al que decís» y «otra ocasión, cuando sepa». La lectura de Cyphersolver, hecha sobre la cifra, ya traía «seré servido», «le advirtáis» y «al que decís».
- **La carta se lee seguida.** De 514 signos quedan dos sin valor, cortados por el borde. Cuatro valores se apoyan solo en la copia en claro, en un sitio cada uno: entre ellos `fun` = merced.
- **Límite.** Todos los lectores son modelos Claude y pueden compartir errores. La lectura comentada pasa a la versión 6.

### Una segunda copia a ciegas: la carta 1 se lee casi entera · 29 de diciembre de 2026

![Cuatro renglones de la carta 1, f. 294r. En el segundo, los diez últimos signos, «15 35 28 30 33 clo G pan 69 G», llevan un rasgo encima o un subrayado; en el tercero están subrayados «35 33 40»](docs/img/carta1_signos_anulados.jpg)

*Carta 1, f. 294r. En el segundo renglón, los diez últimos signos llevan un rasgo encima o un subrayado. Dicen «a en estos reynos», y el secretario los anuló. La frase sigue abajo: «el tiempo que estuvieren en los dichos reynos». Foto: Biblioteca Nacional de España, Mss/775, imagen 297, CC BY 4.0; recortada.*

Daniel Bourdeau pidió en Cyphersolver ([aviso 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) que otro lector copiara la carta 1. Lo hemos hecho:

- **La copia** (comprobado). El segundo lector no vio la primera copia, la clave ni la lectura. Coinciden 291 de 328 signos (89 %). Un tercero juzgó 30 desacuerdos sin saber de quién era cada opción: 27 para la copia nueva, y 12 de 12 controles acertados. Nuestra primera copia fallaba en uno de cada diez signos.
- **El resultado mejora sin tocar la clave** (comprobado). Con la clave publicada, la nota por palabras pasa de −2,751 a −2,439; la mejor de 200 claves barajadas da −2,949. La nota por tríos de letras no cambia.
- **Se leen 142 de 149 palabras en cifra.** Quedan 3 dudosas y 4 sin leer. Los signos `pa`, `con` y `lo` siguen sin valor, y no los adivinamos.
- **La carta es la respuesta al enviado de Roca** (inferido), y no unas instrucciones sueltas. Dice que no lo entregarán aunque lo pida el rey de Francia.
- **Errores nuestros que se corrigen.** Es «Carlos», no «Carles». El signo 60 no vale «po». En la carta 2, `pan` («rey») sí está anulado: lleva un rasgo encima, y la cifra dice lo mismo que la copia en claro.
- **La regla de las marcas es de Brice Dudout**, que la publicó en Cyphersolver. Aplicada a la carta 2, el parecido con su copia sube de 0,875 a 0,882.
- **Límite.** Todos los lectores son modelos Claude y pueden compartir errores. La carta 2 sigue con una sola copia. La lectura comentada pasa a la versión 5.

### Un renglón que faltaba y seis valores que propuso Cyphersolver · 28 de diciembre de 2026

![Cinco renglones de números y sílabas de la carta 2, f. 298r. El tercero, «30 33 clo 20 26 R 54 38 O R 254 … 29 73 54 48 … 73», faltaba en nuestra copia; en el cuarto se ven subrayados «C» y «220», y no «pan»](docs/img/carta2_renglon_r06b.jpg)

*Carta 2, f. 298r. El tercer renglón, «30 33 clo 20 26 R 54 38…», faltaba en nuestra transcripción: dice «esto al que de […] vuestros predecesores». En el cuarto, «C» y «220» («mi señor») están subrayados y «pan» («rey») no. Foto: Biblioteca Nacional de España, Mss/775, imagen 301, CC BY 4.0; recortada.*

Cyphersolver (Daniel Bourdeau, [aviso 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) propuso mirar varias cosas en las fotos. Lo hemos hecho:

- **Faltaba un renglón de la carta 2** (comprobado). Entre nuestros r06 y r07 hay otro, que la primera copia se saltó: «esto al que de […] vuestros predecesores», como en la copia en claro. Con él, el parecido con esa copia sube de 0,848 a 0,867.
- **Subrayados** (comprobado). En el paso «al Emperador mi señor», la cifra dice «al rey mi señor emperador mi señor», con «mi señor» subrayado; «rey» no lo está. Si el subrayado anula, el secretario tachó «mi señor» y no «rey» (inferido).
- **Seis valores de la tabla.** Dos mejoran el parecido con la copia en claro y entran en la tabla v6: 17 = d y 85 = agora (0,874). Otros cuatro solo salen en la carta 1, o bajan un poco el parecido (`xul`), y entran en la edición v6b porque encajan en ella (inferido): G = s («avisos», «tres cosas», «reinos»), gol = ministro («al Conde, que es ministro tan principal»), i = cho («el dicho Carles Roca», «dichos reinos») y xul = gu («ninguno»).
- **La carta 1 se lee ahora en 19 de sus 21 renglones**, uno de ellos solo en parte. El 95 % de las letras leídas está en la salida literal de la tabla (antes, el 92 %). Copiados otra vez, el «11» de r10 resulta ser un 15 («se haga»), y v01 se transcribe de otro modo; «pa» y «con» siguen sin valor.
- **No cambia lo que dicen las cartas.** La lectura comentada pasa a la versión 4.

### La carta de la imagen 16 trata del príncipe de Condé; la lectura pasa a la tabla v5 · 27 de diciembre de 2026

![Final del texto en claro de la carta del 21 de febrero de 1610: «avisareisme de lo que se fuere ofreciendo y porque se entiende que en Francia dessean que el Pr. vaya a Roma, estareis advertido para no consentirlo de ninguna manera sin tener orden mía para ello»](docs/img/carta_21feb1610_claro.jpg)

*Final del texto en claro de la época de la carta del 21 de febrero de 1610, en la página izquierda de la imagen 16: «…que el Pr[íncip]e vaya a Roma». Foto: Biblioteca Nacional de España, Mss/8695, imagen 16, CC BY 4.0; recortada.*

- **La carta de la imagen 16 trata del príncipe de Condé.** Tiene en el mismo tomo su texto en claro de la época, en las imágenes 15 y 16, y no lo vimos al copiar la cifra. Su final se lee en nuestra foto (comprobado): «en Francia dessean que el Pr[íncip]e vaya a Roma, estaréis advertido para no consentirlo de ninguna manera sin tener orden mía para ello». El principio, según la transcripción de Brice Dudout en Cyphersolver, dice «tocante al Príncipe de Condé» (NO VERIFICADO por nosotros: no tenemos la imagen 15). La hipótesis que dábamos queda confirmada por el claro.
- **Fecha corregida.** La carta se escribió en San Lorenzo («S.t Lor.ço», comprobado en la foto), no en Valladolid como dijimos.
- **Carta 1 con la tabla v5** (edición). La lectura comentada pasa a la versión 3 y sigue leyendo 18 de 21 renglones. Ahora el 92 % de las letras leídas está en la salida literal de la tabla; antes, el 89 %. «Muy», «vinieren», «reinos» y «estuvieren» ya salen de la tabla, y tres grupos sin valor se leen con valores de la clave publicada: «aviso», «instancia» y «tiempo».

### La clave ya estaba publicada: corrección y tabla v5 · 27 de diciembre de 2026

![A la izquierda, la copia en claro de la carta 2; a la derecha, la misma carta en cifra](docs/img/carta2_copia_y_cifra.jpg)

*Carta 2: copia en claro (f. 296r) y cifra (f. 298r). Foto: Biblioteca Nacional de España, Mss/775, CC BY 4.0; recortada y montada.*

- **Corrección.** La cifra de estas cartas ya estaba reconstruida: la publicó Alberto Garvía García en Zenodo (noviembre de 2026, [10.5281/zenodo.24174363](https://doi.org/10.5281/zenodo.24174363)) con cédulas de Felipe III al conde de Añover, y Cyphersolver la recoge en [`anover1610`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/anover1610). Lo vimos el 27 de diciembre en sus notas. Nuestra tabla se hizo sin conocerla y no es una clave nueva.
- **Coinciden en lo principal.** De los 119 grupos que tienen las dos, 69 valen lo mismo, entre ellos los más frecuentes (fal = la, fol = lo, R = que, 28 = n, 35 = e, cla = ta).
- **Tabla v5 (edición).** La v4 más los 131 grupos que solo tiene la publicada y 24 valores suyos que mejoran el parecido con las dos copias de la época. Entre ellos, 216 = secretario («al secretario de mi embajada»), 259 = Vuestra Excelencia y 30 = e. Parecido con la copia del f. 296: de 0,818 a 0,844; con el claro de las imágenes 43-44: de 0,859 a 0,899. Cobertura en las cuatro cartas: 0,98.
- **Las cartas del Mss/8695 no eran inéditas.** Brice Dudout transcribió en Cyphersolver (23 de diciembre de 2026) las de las imágenes 16 y 42-43, cada una con su hoja en claro de la época. Lo que dijimos de la carta de la imagen 16 como «tercera carta» leída por nosotros queda corregido: tiene su descifrado de la época, que no hemos visto.
- **Siguen sin lectura anterior conocida** las dos cartas del Mss/775 sobre Carlos Roca.

### Una tercera carta, leída con la tabla sin tocarla · 27 de diciembre de 2026

![Principio de la carta del 21 de febrero de 1610: el saludo y la primera frase en claro, y siete renglones de números y sílabas](docs/img/carta_21feb1610.jpg)

*Carta de Felipe III al conde de Fuentes, Valladolid, 21 de febrero de 1610. Foto: Biblioteca Nacional de España, Mss/8695, imagen 16, CC BY 4.0; recortada.*

- **La tabla v4 lee una carta que no se usó para hacerla.** Da valor a 376 de sus 425 grupos y gana a las 200 tablas barajadas (sin predicción sellada).
- **Qué dice** (inferido): alguien sale de Flandes hacia Milán. El rey pide a Fuentes que lo reciba, lo honre y mire por su persona, y que no consienta nada sin orden suya, porque en Francia se busca otra cosa.
- **Hipótesis, NO VERIFICADA:** la huida del príncipe de Condé a Milán en febrero de 1610. Ningún grupo leído dice su nombre. Detalle en la [lectura](lectura_carta_milan_1610.md).

### Un renglón más de la carta 1 · 27 de diciembre de 2026

![A la izquierda, la copia en claro de la carta 2; a la derecha, la misma carta en cifra](docs/img/carta2_copia_y_cifra.jpg)

*Carta 2: copia en claro (f. 296r) y cifra (f. 298r). Foto: Biblioteca Nacional de España, Mss/775, CC BY 4.0; recortada y montada.*

- **Dos valores corregidos con las copias en claro** (tabla v4, edición): el grupo `60` es «po» («obliga a poner», «le podrá») y `yi` es «persona» («vuestra persona»).
- **La carta 1 se lee ahora en 18 de sus 21 renglones.** Empieza «… Su Majestad … responderá a la persona que aquí ha venido», y el rey asegura «la protección de su persona y de los que con él vinieren»; «podrán estar seguros» en estos reinos.
- El parecido de la carta 2 con su copia sube de 0,810 a 0,818: el cambio no empeora nada.

### Las dos cartas de Milán, leídas con una tabla reconstruida · 27 de diciembre de 2026

![A la izquierda, la copia en claro de la carta 2; a la derecha, la misma carta en cifra](docs/img/carta2_copia_y_cifra.jpg)

*Carta 2: copia en claro (f. 296r) y cifra (f. 298r). Foto: Biblioteca Nacional de España, Mss/775, CC BY 4.0; recortada y montada.*

- **La tabla se sacó de una carta con su texto en claro** (Mss/8695) y pasó dos pruebas selladas: en la carta 1 y en la carta 2, que estaba apartada.
- **La carta 2 tenía su copia en claro** en el mismo tomo, y no lo sabíamos hasta después de la prueba. La tabla sellada reproduce el 67 % de sus letras.
- **La carta 1 se lee en parte.** Son las instrucciones para recibir a Carlos Roca y protegerlo.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida | Umbral |
|:---:|:---|:---:|:---:|:---:|
| 1 | ¿Lee la tabla v1, sacada de la carta del Mss/8695, la carta 1? | Superada | cobertura 0,83; nota −2,338 frente a −2,432 de la mejor barajada | cobertura ≥ 0,60 y nota > mejor barajada |
| 2 | ¿Lee la tabla v2 la carta 2, apartada? | Superada | cobertura 0,89; nota −2,416 frente a −2,626 | cobertura ≥ 0,60 y nota > mejor barajada |
| — | Cotejo con la copia del f. 296 (sin sellar) | Coincide | 0,673 de las letras; mejor barajada 0,253 | — |
| — | ¿Lee la tabla v4, sin cambios, la carta del 21-II-1610 (Mss/8695, img. 16)? Sin sellar | Sí | cobertura 0,885; nota −2,217 frente a −2,331 de la mejor barajada | — |
| — | Edición v5: v4 más la clave publicada (Garvía García 2026; Cyphersolver `anover1610`). No es prueba | Mejor parecido | copia del f. 296 0,818 → 0,844; claro de las imágenes 43-44 0,859 → 0,899 | — |
| — | Edición v6: renglón r06b de la carta 2 y dos valores que propuso Cyphersolver (17 = d, 85 = agora). No es prueba | Mejor parecido | copia del f. 296 0,848 → 0,874 | — |
| — | Segunda copia de la carta 1, a ciegas. No es prueba | Corrige la primera | 291 de 328 signos iguales; 27 de 30 desacuerdos, para la nueva; controles 12 de 12 | — |
| — | ¿Mejora la carta 1 con la copia de consenso y la clave publicada sin cambiar? Sin sellar | Sí, por palabras | por palabras, −2,751 → −2,439 (mejor barajada −2,949); por tríos de letras, −2,172 → −2,169 | — |
| — | Edición v7: once valores y la regla de las marcas. No es prueba | Mejor parecido | copia del f. 296 0,874 → 0,882 | — |
| — | Segunda copia de la carta 2, a ciegas. No es prueba | Confirma casi toda la primera | 487 de 514 signos iguales; 25 de 27 dudas, para la nueva; controles 12 de 12 | — |
| L2 | ¿Se parece la carta 2, con la copia de consenso y la clave publicada sin cambiar, a su copia en claro al menos tanto como antes? | **Dudosa** | 0,8300 (copias anteriores: 0,8015, 0,8222 y 0,8346); la copia nueva sola, 0,8277 | cumple ≥ 0,8346; refutada < 0,8222 |
| — | Edición v8: seis valores, seis marcas que no anulan y copia en claro corregida. No es prueba | Mejor parecido | copia del f. 296: 0,882 → 0,905; con la copia en claro corregida, 0,932 | — |

Detalle, predicciones selladas y límites en [`resultados/prueba1_resultado.md`](resultados/prueba1_resultado.md) y [`resultados/prueba2_resultado.md`](resultados/prueba2_resultado.md). Huellas de las predicciones, en [`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Límites

- **Lectores.** Las dos cartas y la copia en claro tienen dos copias independientes, pero todos los lectores son modelos Claude y pueden compartir errores. Las cartas del Mss/8695 siguen con un solo lector.
- **La carta 2 no puede probar ya ninguna clave nuestra.** Las tablas v3 a v8 se ajustaron con ella, y la copia en claro corregida usó la cifra para resolver tres dudas.
- **La carta 1 es edición.** Las tablas v3 y v4 se sacaron con la carta 2 y su copia, y ya no queda texto apartado. Lo leído casa letra a letra con la salida de la tabla v7 en el 99 % (con la v6b, el 95 %). Algunos valores (G, gol, i, xul, hilp, gli) entran sobre todo porque encajan en ella.
- **La copia en claro** tiene palabras cortadas en el borde, que no se han adivinado.
- **Búsqueda de lecturas anteriores.** La clave ya estaba publicada (Garvía García 2026; Cyphersolver `anover1610`), y las cartas del Mss/8695 de las imágenes 16 y 42-43 ya estaban transcritas por Brice Dudout. No hemos encontrado ninguna lectura anterior de las dos cartas del Mss/775. Al principio se pasó por alto porque buscamos por la signatura de Milán y no por la cifra.

## Cómo reproducirlo

Los programas solo leen las transcripciones de estas cartas y el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en `datos/referencia/`). Las fotos no van en el repositorio: se descargan de la BNE, como explica [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/alinear_carta42_v4.py . real E
python3 -I analisis/prueba_tabla1610_carta1.py . comprobar
python3 -I analisis/tabla_1610_v2.py .
python3 -I analisis/prueba_tabla1610_carta2.py . comprobar
python3 -I analisis/alinear_carta2_v5.py .
python3 -I analisis/edicion_1610_v3.py .
python3 -I analisis/cotejo_lectura_1610.py .
python3 -I analisis/edicion_1610_v4.py .
python3 -I analisis/cotejo_lectura_1610_v2.py .
python3 -I analisis/comprobar_v4_carta16.py .
python3 -I analisis/edicion_1610_v5.py .
python3 -I analisis/cotejo_lectura_1610_v3.py .
python3 -I analisis/edicion_1610_v6.py .
python3 -I analisis/edicion_1610_v6b.py .
python3 -I analisis/cotejo_lectura_1610_v4.py .
python3 -I analisis/comparar_lectores_carta1.py . resultados/transcripcion_v2_carta1.txt resultados/transcripcion_v1_carta1_lectorB.txt resultados/comparacion_lectores_AB_carta1.tsv
python3 -I analisis/consenso_carta1.py .
python3 -I analisis/medir_copias_carta1.py .
python3 -I analisis/edicion_1610_v7.py .
python3 -I analisis/cotejo_lectura_1610_v5.py .
python3 -I analisis/comparar_lectores_carta2.py .
python3 -I analisis/consenso_carta2.py .
python3 -I analisis/medir_copias_carta2.py . despues
python3 -I analisis/edicion_1610_v8.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, Mss/775 y Mss/8695, CC BY 4.0.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Retrato:** Wikimedia Commons, dominio público; véase [su apartado](#contexto-histórico-y-personajes).
- **Clave publicada antes:** Alberto Garvía García, «Felipe III y el conde de Añover (1610)…», Zenodo, 2026, doi 10.5281/zenodo.24174363, CC BY 4.0; Cyphersolver, `targets/anover1610`, con añadidos de Damien Bauchau y Brice Dudout. La regla de las marcas es de Brice Dudout.
- Transcripción, tabla y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
