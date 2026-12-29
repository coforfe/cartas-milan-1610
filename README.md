# Two cipher letters of Philip III about Carlos Roca, 1610: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas).** It lists every letter in historical order, with [the background and people of this one](https://github.com/coforfe/cartas-cifradas#carta-1610).

> **Status:**
> - **The cipher had already been published**, though we only learnt it on 27 December: it is Philip III's cipher of 1610, rebuilt by [Alberto Garvía García (Zenodo, 2026)](https://doi.org/10.5281/zenodo.24174363) and held in [Cyphersolver, `anover1610`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/anover1610). Our table was rebuilt separately, agrees with it on the main values and passed two tests with sealed predictions. Edition v7 joins the two and takes in the checks Cyphersolver proposed.
> - **Letter 2:** read. It is the king's letter to Carlos Roca, and its period clear copy confirms the reading.
> - **Letter 1:** read almost in full, 142 of its 149 cipher words (editing), from two independent copies. It has no clear copy, and we have found no earlier reading.
> - **Still needed:** a review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What the letters say](#what-the-letters-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-tests-in-order) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Summary

*Last updated: 29 December 2026.*

In April 1610 the court of Philip III, at Valladolid, prepared two cipher letters about one **Carlos Roca**. They were for the government of Milan, where the Count of Fuentes was in charge. They are kept in the Biblioteca Nacional de España, Mss/775, ff. 294r-v and 298r-v, together with a clear copy of the second (f. 296r-v).

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these seventeenth-century texts.

![Left, the start of the clear copy on f. 296r: "La copia de la carta de Su Magestad para Carlos Roca. Carlos Roca, he recivido vuestra carta de los 30 de Enero…"; right, the start of the cipher on f. 298r: "fal 51 bi 15 54 fal bus 54 230 ba 72 47 32 fol 33 76 47", "35 26 pan" and the first lines of numbers and syllables](docs/img/carta2_copia_y_cifra.jpg)

*Letter 2. Left, the clear copy (f. 296r); right, the same letter in cipher (f. 298r). Both begin the same way: "Copy of His Majesty's letter to Carlos Roca". Images: Biblioteca Nacional de España, Mss/775, CC BY 4.0; cropped and combined.*

### What we know

- **The key is not new.** Alberto Garvía García had rebuilt the same cipher in November 2026 from Philip III's letters to the Count of Añover; Cyphersolver extended it with Damien Bauchau and Brice Dudout. Our table, made without knowing it, gives the same value in 69 of the 119 groups the two share, among them the most frequent.
- **The table comes from another letter.** Another BNE volume, Mss/8695, holds a letter from the king to Fuentes of the same year and in the same cipher, with its clear text beside it. Matching the two, group by group, gave table v1.
- **Test 1.** Sealed table v1 reads letter 1, which was not used to build it. Coverage 0.83, and text more like Spanish than with any of 200 shuffled tables.
- **Test 2.** Letter 2 was held out from the start and not copied until table v2 was sealed. Coverage 0.89, and a margin over the best shuffled table more than twice that of test 1.
- **The period copy confirms it.** Table v2, sealed before the copy on f. 296 was transcribed, reproduces 67% of its letters; the best of 200 shuffled tables, 25%.

- **Letter 1 is the answer to Roca's envoy**, point by point (inferred). A second copy, made blind by another reader, corrected one sign in ten of the first, and with it the letter reads almost in full.

### What we do not know

- **Who Carlos Roca was**, and why he might fear the Inquisition or being handed over to France.
- **Four words of letter 1**, and three more that are doubtful.
- **How many errors the transcription of letter 2 has.** A single reader, a Claude model, made it: the same one that was wrong in one sign out of ten in letter 1.

<!-- contexto -->
## Historical context and people

**Why it was written.** In the spring of 1610 Henry IV of France was preparing for war, and in April he signed the Treaty of Brussol with the Duke of Savoy, aimed at Spanish Milan. Henry IV was murdered on 14 May, and the treaty came to nothing.

**What was worrying them.** The letters do not say what Carlos Roca was offering. Judging by what he is promised, he feared being handed over to the King of France and being called to account by the Inquisition (inferred). The signed original stayed at court, for fear that it might be seized.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg"><img src="docs/img/retratos/1605_felipe_iii.jpg" width="110" alt="Portrait of Philip III"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_III_of_Spain">Philip III</a></b><br>writer</sub></td>
</tr>
</table>

- *Writer:* **[Philip III](https://en.wikipedia.org/wiki/Philip_III_of_Spain)**, King of Spain.
- *Recipient:* **Carlos Roca**, for whom we have found no biography.
- *Mentioned:* the **[Count of Fuentes](https://en.wikipedia.org/wiki/Pedro_Henriquez_de_Acevedo,_Count_of_Fuentes)**, Pedro Enríquez de Acevedo, governor of Milan, who died in July 1610; and the Emperor, “my lord, may he be in glory”, whom Roca's forebears served.
- *Signs the note:* **[Andrés de Prada](https://es.wikipedia.org/wiki/Andr%C3%A9s_de_Prada)** (in Spanish), secretary of state.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Philip III:** Pedro Antonio Vidal, 1617. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Felipe-III-de-Espana_A-Vidal.jpg)

</details>

<!-- /contexto -->

## What the letters say, in Spanish and English

Full annotated reading: [in English](lectura_carta_milan_1610.en.md) · [en español](lectura_carta_milan_1610.md).

### Letter 2 · the king to Carlos Roca, Valladolid, 10 April 1610

- The king has received Roca's letter of 30 January, and the person Roca sent has told him what he was charged with.
- He thanks him for his zeal in his service, the same his forebears showed the Emperor.
- He tells him to go to the Count of Fuentes and tell him everything. Fuentes will hear him, honour him and settle with him what is to be done, including the reward.
- At the foot, a note from Andrés de Prada: the signed original stays at court, for fear that it might be seized.

> «Carlos Roca, he recibido vuestra carta de 30 de enero próximo pasado […] y he sido servido que acudáis al conde de Fuentes y le aviséis y comuniquéis con él todo lo que aquí se me ha representado de vuestra parte […] y conforme al servicio que me hiciereis será la merced que os mandaré hacer.»

*In English.* "Carlos Roca, I have received your letter of 30 January last […] and it is my pleasure that you go to the Count of Fuentes and inform him, and tell him all that has been put to me here on your behalf […] and the favour I grant you will match the service you do me."

### Letter 1 · what the king orders to be answered to Carlos Roca's envoy

- Roca is to go to the Count and tell him everything. The king has ordered the Count to hear him "very kindly".
- To the "three things he asks", the king answers:
  - he protects him, and will not hand over him or his people, even if the King of France asks;
  - the Inquisition "is not accustomed to inquire into" what happened outside the kingdoms, and within them they will be safe;
  - he will reward his service, and that will be settled with the Count.

> «Lo que Su Majestad manda responder a la persona que aquí ha venido en nombre de Carlos Roca: que acuda al Conde y le advierta y comunique con él todos los avisos que ha dado […]. Le asegura Su Majestad la protección de su persona y de las que con él vinieren, y que por ningún caso ni instancia que se haga a Su Majestad por los Reyes de Francia y […] no será entregado él ni ninguno de los que [vinieren en su] compañía.»

*In English.* "What His Majesty orders to be answered to the person who has come here in the name of Carlos Roca: that he go to the Count, and inform him and tell him of all the notices he has given […]. His Majesty assures him of the protection of his person and of those who come with him, and that in no case, and at no request made to His Majesty by the Kings of France and […], will he be handed over, nor any of those who [come in his] company."

<!-- clave -->
## The key and the cipher system

**Origin.** The cipher is Philip III's of 1610, already rebuilt by [Alberto Garvía García (Zenodo, 2026)](https://doi.org/10.5281/zenodo.24174363) and held in [Cyphersolver, `anover1610`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/anover1610), with additions by Damien Bauchau and Brice Dudout. We did not know it when we began: our table was rebuilt separately. It comes from matching the letter on images 42-43 of Mss/8695 with its clear text (table v1), from letter 1 (v2), and from letter 2 with its copy (v3). The period keys already in Cyphersolver for Fuentes's correspondence (`fuentes1605` and `vivas1610`) give no Spanish on letter 1.

**The system** is a syllabary with homophones and a nomenclator:
- **One- and two-digit numbers** for letters and syllables: 15 = a, 28 = n, 33 = s, 35 = e, 51 = co, 54 = de, 57 = do, 73 = re, 76 = ro.
- **Letter groups with one vowel**, which **keep the vowel and change the consonant**, through fixed frames:

| Frame | Value | Examples |
|:---:|:---:|:---:|
| J· | s· | Ja sa, Je se, Ji si, Ju su |
| b· | p· | ba pa, be pe, bo po |
| cl· | t· | cla ta, cle te, clo to |
| f·l | l· | fal la, fel le, fol lo, fil li |
| x·l | g· | xal ga, xil gi, xol go |
| g·l | d· | gol do |
| m·l | the vowel | mel e, mol o |

- **Three-digit numbers and some letter groups** for words: 230 = Su Magestad, 221 = servicio, 255 = vuestra, 156 = Francia, 155 = Flandes; bus = carta, pan = rey, par = razón, pla = remedio, per = rebeldes, dar = cuidado.
- **Single signs:** R and S = que, V = de, B = me, C = mi, A = ma, G = s.
- **The marks** (rule published by Brice Dudout on Cyphersolver on 23 December 2026): a stroke above a sign, or an underline, cancels it; two dots above double it (`15:` = aa, `32:` = rr, `68:` = nn). `S:`, with the two dots beside it, is "qui".

**The most frequent groups in the three letters** (table v3):

| Group | Value | Group | Value | Group | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 35 | e | 28 | n | 33 | s |
| 15 | a | 37 | i | 54 | de |
| 26 | l | 32 | r | 51 | co |
| R | que | fal | la | fol | lo |
| fel | le | Je | se | cle | te |
| 230 | Su Magestad | 221 | servicio | 255 | vuestra |

The full table, with the source of each value, is in [`resultados/tabla_1610_v7.tsv`](resultados/tabla_1610_v7.tsv) (v7: v6b plus eleven values, almost all from the published key; the earlier ones stay in their files). v7 withdraws an error of ours: 60 is not "po" but "o", as in the published key; where we read 60 the image has `bo`. A few groups that occur only once have two words run together there (`220`, `glis`). These are leftovers of the automatic match, not readings.
<!-- /clave -->

## Recent changes and conclusions

### A second, blind copy: letter 1 reads almost in full · 29 December 2026

![Four lines of letter 1, f. 294r. In the second, the last ten signs, "15 35 28 30 33 clo G pan 69 G", have a stroke above or an underline; in the third, "35 33 40" are underlined](docs/img/carta1_signos_anulados.jpg)

*Letter 1, f. 294r. In the second line, the last ten signs have a stroke above or an underline. They say "a en estos reynos" (to in these kingdoms), and the secretary cancelled them. The sentence goes on below: "el tiempo que estuvieren en los dichos reynos" (for the time they are in the said kingdoms). Photo: Biblioteca Nacional de España, Mss/775, image 297, CC BY 4.0; cropped.*

On Cyphersolver ([notice 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) Daniel Bourdeau asked for another reader to copy letter 1. We have done so:

- **The copy** (checked). The second reader did not see the first copy, the key or the reading. 291 of 328 signs agree (89%). A third judged 30 disagreements without knowing whose each option was: 27 for the new copy, with 12 of 12 controls right. Our first copy was wrong in one sign out of ten.
- **The result improves without touching the key** (checked). With the published key, the score by words goes from −2.751 to −2.439; the best of 200 shuffled keys gives −2.949. The score by three-letter runs does not change.
- **142 of 149 cipher words are read.** 3 are doubtful and 4 unread. The signs `pa`, `con` and `lo` still have no value, and we do not guess them.
- **The letter is the answer to Roca's envoy** (inferred), not loose instructions. It says that he will not be handed over even if the King of France asks.
- **Errors of ours now corrected.** It is "Carlos", not "Carles". Sign 60 is not "po". In letter 2, `pan` ("rey", king) is cancelled: it has a stroke above, and the cipher says the same as the clear copy.
- **The rule for the marks is Brice Dudout's**, who published it on Cyphersolver. Applied to letter 2, the match with its copy rises from 0.875 to 0.882.
- **Limit.** All the readers are Claude models and may share errors. Letter 2 still has a single copy. The annotated reading moves to version 5.

### A missing line and six values proposed by Cyphersolver · 28 December 2026

![Five lines of numbers and syllables of letter 2, f. 298r. The third, "30 33 clo 20 26 R 54 38 O R 254 … 29 73 54 48 … 73", was missing from our copy; in the fourth, "C" and "220" are underlined and "pan" is not](docs/img/carta2_renglon_r06b.jpg)

*Letter 2, f. 298r. The third line, "30 33 clo 20 26 R 54 38…", was missing from our transcription: it says "esto al que de […] vuestros predecesores" (in this to that which your forebears…). In the fourth, "C" and "220" ("mi señor", my lord) are underlined and "pan" ("rey", king) is not. Photo: Biblioteca Nacional de España, Mss/775, image 301, CC BY 4.0; cropped.*

Cyphersolver (Daniel Bourdeau, [notice 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) proposed checking several things on the images. We have done so:

- **A line of letter 2 was missing** (checked). Between our r06 and r07 there is another, which the first copy skipped: "esto al que de […] vuestros predecesores", as in the clear copy. With it, the match with that copy rises from 0.848 to 0.867.
- **Underlines** (checked). At "to the Emperor my lord", the cipher says "al rey mi señor emperador mi señor", with "mi señor" underlined; "rey" is not. If underlining cancels, the secretary struck out "mi señor" but not "rey" (inferred).
- **Six values of the table.** Two improve the match with the clear copy and enter table v6: 17 = d and 85 = agora (0.874). The other four occur only in letter 1, or lower the match slightly (`xul`), and enter edition v6b because they fit that letter (inferred): G = s ("avisos", "tres cosas", "reinos"), gol = ministro ("al Conde, que es ministro tan principal"), i = cho ("el dicho Carles Roca", "dichos reinos") and xul = gu ("ninguno").
- **Letter 1 now reads in 19 of its 21 lines**, one of them only in part. 95% of the letters read are in the literal output of the table (before, 92%). Copied again, the "11" in r10 turns out to be a 15 ("se haga"), and v01 is transcribed differently; "pa" and "con" still have no value.
- **What the letters say does not change.** The annotated reading moves to version 4.

### The letter on image 16 is about the Prince of Condé; the reading moves to table v5 · 27 December 2026

![End of the clear text of the letter of 21 February 1610: "avisareisme de lo que se fuere ofreciendo y porque se entiende que en Francia dessean que el Pr. vaya a Roma, estareis advertido para no consentirlo de ninguna manera sin tener orden mía para ello"](docs/img/carta_21feb1610_claro.jpg)

*End of the period clear text of the letter of 21 February 1610, on the left page of image 16: "…que el Pr[íncip]e vaya a Roma". Image: Biblioteca Nacional de España, Mss/8695, image 16, CC BY 4.0; cropped.*

- **The letter on image 16 is about the Prince of Condé.** The volume holds its period clear text, on images 15 and 16, which we missed when copying the cipher. Its end can be read in our image (checked): "in France they wish the Prince to go to Rome; you shall be warned not to allow it in any way without my order". According to Brice Dudout's transcription in Cyphersolver, the beginning says "tocante al Príncipe de Condé" (NOT VERIFIED by us: we do not have image 15). The clear text confirms the hypothesis we gave.
- **Date corrected.** The letter was written at San Lorenzo ("S.t Lor.ço", checked in the image), not at Valladolid as we said.
- **Letter 1 with table v5** (editing). The annotated reading moves to version 3 and still reads 18 of 21 lines. Now 92% of the letters read are in the table's literal output, up from 89%. "Muy", "vinieren", "reinos" and "estuvieren" now come out of the table, and three groups without a value are read with values from the published key: "aviso", "instancia" and "tiempo".

### The key had already been published: correction and table v5 · 27 December 2026

![Left, the clear copy of letter 2; right, the same letter in cipher](docs/img/carta2_copia_y_cifra.jpg)

*Letter 2: clear copy (f. 296r) and cipher (f. 298r). Image: Biblioteca Nacional de España, Mss/775, CC BY 4.0; cropped and combined.*

- **Correction.** The cipher of these letters had already been rebuilt: Alberto Garvía García published it on Zenodo (November 2026, [10.5281/zenodo.24174363](https://doi.org/10.5281/zenodo.24174363)) from Philip III's cédulas to the Count of Añover, and Cyphersolver holds it as [`anover1610`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/anover1610). We saw it in its notes on 27 December. Our table was made without knowing it and is not a new key.
- **They agree on the main values.** Of the 119 groups both have, 69 have the same value, among them the most frequent (fal = la, fol = lo, R = que, 28 = n, 35 = e, cla = ta).
- **Table v5 (edition).** Table v4 plus the 131 groups only the published key has, and 24 of its values that improve the match with the two period clear copies. Among them 216 = secretario ("al secretario de mi embajada"), 259 = Vuestra Excelencia and 30 = e. Match with the copy of f. 296: from 0.818 to 0.844; with the clear text of images 43-44: from 0.859 to 0.899. Coverage on the four letters: 0.98.
- **The letters of Mss/8695 were not unpublished.** Brice Dudout transcribed those on images 16 and 42-43 in Cyphersolver (23 December 2026), each with its period clear leaf. What we said about the letter on image 16 as a "third letter" read by us is corrected: it has its period decipherment, which we have not seen.
- **No earlier reading is known** of the two letters of Mss/775 about Carlos Roca.

### A third letter, read with the table unchanged · 27 December 2026

![Start of the letter of 21 February 1610: the greeting and first sentence in clear, then seven lines of numbers and syllables](docs/img/carta_21feb1610.jpg)

*Letter from Philip III to the Count of Fuentes, Valladolid, 21 February 1610. Image: Biblioteca Nacional de España, Mss/8695, image 16, CC BY 4.0; cropped.*

- **Table v4 reads a letter that was not used to build it.** It gives a value to 376 of its 425 groups and beats 200 shuffled tables (no sealed prediction).
- **What it says** (inferred): someone leaves Flanders for Milan. The king asks Fuentes to receive him, honour him and look after his person, and to allow nothing without his order, because France wants something else.
- **Hypothesis, NOT VERIFIED:** the flight of the Prince of Condé to Milan in February 1610. No group read gives his name. Details in the [reading](lectura_carta_milan_1610.en.md).

### One more line of letter 1 · 27 December 2026

![Left, the clear copy of letter 2; right, the same letter in cipher](docs/img/carta2_copia_y_cifra.jpg)

*Letter 2: clear copy (f. 296r) and cipher (f. 298r). Images: Biblioteca Nacional de España, Mss/775, CC BY 4.0; cropped and combined.*

- **Two values corrected with the clear copies** (table v4, editing): group `60` is "po" ("obliga a poner", "le podrá") and `yi` is "persona" ("vuestra persona").
- **Letter 1 now reads in 18 of its 21 lines.** It begins "… His Majesty … will answer the person who has come here", and the king promises "the protection of his person and of those who come with him"; they "may be safe" in these kingdoms.
- The likeness of letter 2 to its copy rises from 0.810 to 0.818: the change makes nothing worse.

### The two Milan letters, read with a rebuilt table · 27 December 2026

![Left, the clear copy of letter 2; right, the same letter in cipher](docs/img/carta2_copia_y_cifra.jpg)

*Letter 2: clear copy (f. 296r) and cipher (f. 298r). Images: Biblioteca Nacional de España, Mss/775, CC BY 4.0; cropped and combined.*

- **The table was built from a letter with its clear text** (Mss/8695) and passed two sealed tests: on letter 1, and on letter 2, which had been held out.
- **Letter 2 had its clear copy** in the same volume, and we did not know it until after the test. The sealed table reproduces 67% of its letters.
- **Letter 1 reads in part.** It holds the instructions for receiving and protecting Carlos Roca.

## All tests, in order

| Test | Question | Result | Measure | Threshold |
|:---:|:---|:---:|:---:|:---:|
| 1 | Does table v1, built from the Mss/8695 letter, read letter 1? | Passed | coverage 0.83; score −2.338 against −2.432 for the best shuffled table | coverage ≥ 0.60 and score > best shuffled |
| 2 | Does table v2 read letter 2, held out? | Passed | coverage 0.89; score −2.416 against −2.626 | coverage ≥ 0.60 and score > best shuffled |
| — | Check against the copy on f. 296 (not sealed) | Matches | 0.673 of the letters; best shuffled 0.253 | — |
| — | Does table v4, unchanged, read the letter of 21-II-1610 (Mss/8695, img. 16)? Not sealed | Yes | coverage 0.885; score −2.217 against −2.331 for the best shuffled | — |
| — | Edition v5: v4 plus the published key (Garvía García 2026; Cyphersolver `anover1610`). Not a test | Better match | f. 296 copy 0.818 → 0.844; clear of images 43-44 0.859 → 0.899 | — |
| — | Edition v6: line r06b of letter 2 and two values Cyphersolver proposed (17 = d, 85 = agora). Not a test | Better match | f. 296 copy 0.848 → 0.874 | — |
| — | Second copy of letter 1, blind. Not a test | Corrects the first | 291 of 328 signs equal; 27 of 30 disagreements for the new one; controls 12 of 12 | — |
| — | Does letter 1 improve with the agreed copy and the published key unchanged? Not sealed | Yes, by words | by words, −2.751 → −2.439 (best shuffled −2.949); by three-letter runs, −2.172 → −2.169 | — |
| — | Edition v7: eleven values and the rule for the marks. Not a test | Better match | f. 296 copy 0.874 → 0.882 | — |

Details, sealed predictions and limits in [`resultados/prueba1_resultado.md`](resultados/prueba1_resultado.md) and [`resultados/prueba2_resultado.md`](resultados/prueba2_resultado.md) (in Spanish). The hashes of the predictions are in [`resultados/PREDICCIONES_SELLADAS.tsv`](resultados/PREDICCIONES_SELLADAS.tsv).

## Limits

- **Readers.** Letter 1 has two independent copies, but all the readers are Claude models and may share errors. Letter 2, those of Mss/8695 and the clear copy still have a single reader. Letter 2 was copied after sealing, but the copyist already knew the table.
- **Letter 1 is editing.** Tables v3 and v4 were built with letter 2 and its copy, so no held-out text is left. The reading matches the output of table v7 letter by letter for 99% (with v6b, 95%). Some values (G, gol, i, xul, hilp, gli) enter mainly because they fit it.
- **The clear copy** has words cut at the edge, which have not been guessed.
- **Search for earlier readings.** The key had already been published (Garvía García 2026; Cyphersolver `anover1610`), and the letters of Mss/8695 on images 16 and 42-43 had been transcribed by Brice Dudout. We have found no earlier reading of the two letters of Mss/775. It was missed at first because we searched by the Milan shelfmark, not by the cipher.

## How to reproduce it

The scripts only read the transcriptions of these letters and the text of *Don Quixote* (Project Gutenberg, book 2000, in `datos/referencia/`). The images are not in the repository: they are downloaded from the BNE, as [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) explains.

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
```

## Licence and credits

- **Images:** Biblioteca Nacional de España, Mss/775 and Mss/8695, CC BY 4.0.
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Portrait:** Wikimedia Commons, public domain; see [its section](#historical-context-and-people).
- **Key published earlier:** Alberto Garvía García, "Felipe III y el conde de Añover (1610)…", Zenodo, 2026, doi 10.5281/zenodo.24174363, CC BY 4.0; Cyphersolver, `targets/anover1610`, with additions by Damien Bauchau and Brice Dudout. The rule for the marks is Brice Dudout's.
- Transcription, table and reading made with Claude Code (Claude, by Anthropic), under the author's direction.
