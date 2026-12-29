# Two cipher letters of Philip III about Carlos Roca (1610): an annotated reading

Biblioteca Nacional de España, Mss/775, ff. 294r-v and 298r-v (cipher) and f. 296r-v (clear copy). Used with them: the letter on
images 42-43 of Mss/8695, from the same year and in the same cipher. Images: BNE, public domain, CC BY 4.0.

Version 5, 29 December 2026 (v1 read 17 lines of letter 1; v2, with table v4, 18; v3 uses table v5, which adds the published key; v4 takes in the checks Cyphersolver proposed and reads 19; v5 starts from a second, independent copy of letter 1 and reads almost all of it). The transcription, table and reading were made by an AI model (Claude, by Anthropic) under the
direction of the project's author. **No expert has reviewed them yet.**

> **Version 5 (29 December 2026).** On Cyphersolver, Daniel Bourdeau asked for a second copy of letter 1, by another reader. We have made it, blind. Our first copy was wrong in one sign out of ten. With the corrected copy, 142 of its 149 cipher words can be read. We also apply the rule for the marks published by Brice Dudout: signs with a stroke above, or underlined, do not count. What we said about "rey" in letter 2 is corrected: it is cancelled.

> **Version 4 (28 December 2026).** Cyphersolver (Daniel Bourdeau, [notice 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) proposed checking on the images a line that might be missing in letter 2, the underlines in its r07, six values of the table and some signs of letter 1. We have checked them: the line was missing, and all six values enter the edition. Two improve the match with the clear copy; four cannot be measured that way, or lower it slightly (`xul`), and enter only because they fit letter 1. Details under "How it was read" and in the notes to each letter.

> **Correction (27 December 2026).** The cipher had already been published: Alberto Garvía García rebuilt it (Zenodo, 2026, doi 10.5281/zenodo.24174363) and Cyphersolver holds it (`anover1610`), with additions by Damien Bauchau and Brice Dudout. Our table was made without knowing it. The letters of Mss/8695 on images 16 and 42-43 had already been transcribed by Brice Dudout, with their period clear leaves. Table v5 joins the two keys (`resultados/edicion_v5_cartas.txt`), and from version 3 this reading uses it.

## In brief

- **Letter 2** (f. 298r-v) is Philip III's letter to **Carlos Roca**, written at Valladolid on 10 April 1610 and put into cipher. It
  is followed by a note from **Andrés de Prada**, also in cipher. Folio 296r-v holds a clear copy of both. **Read (checked):** table
  v2, sealed before that leaf was copied, reproduces 67% of its letters. The best of 200 shuffled tables reaches 25%.
- **Letter 1** (f. 294r-v) deals with the same matter and has no clear copy. **Read almost in full (editing):** 142 of its 149 cipher words;
  3 are doubtful and 4 cannot be read. It is what the king orders to be answered to Carlos Roca's envoy: that he go to the Count of Fuentes and
  tell him everything; that the king protects Roca and will not hand him over even if the King of France asks; that the Inquisition does not ask
  about what was done abroad; and that he will be rewarded.
- **The table** comes from matching the letter on images 42-43 of Mss/8695 with its clear text. It passed two tests, each with a
  prediction sealed before looking: on letter 1, and on letter 2, which had been held out.
- We have found no earlier reading of these two letters: they are not in Cyphersolver's lists. A search beyond that is **not done
  (NOT VERIFIED)**.

## How it was read

| Step | What was done | Result | Level |
|:---|:---|:---:|:---:|
| Table v1 | Group-by-group match of letter 42-43 (Mss/8695) with its clear text. The method was tested first on an invented table, and recovered 98% of it | 106 groups | checked |
| Test 1 | Sealed table v1 applied to letter 1 (not used to build it) | passed: coverage 0.83; margin 0.09 | checked |
| Table v2 | v1 + frames + 11 values fitted on letter 1 (control of the fit: 76%) | sealed (commit da0852c) | checked |
| Test 2 | Table v2 applied to letter 2, held out from the start and copied after sealing | passed: coverage 0.89; margin 0.21 | checked |
| External check | Letter 2 with table v2 against the clear copy on f. 296 (used for no table) | 0.673 of the letters; best shuffled 0.253 | checked |
| Table v3 | Match of both letters that have a clear text (42-43 and letter 2) | 145 groups | editing |
| Table v4 | v3 + two values given by both clear copies: 60 = po ("poner", "podrá"; **our copying error**: the image has `bo`, and 60 is "o") and yi = persona ("vuestra persona") | likeness to the copy on f. 296: 0.818 (v3: 0.810) | editing |
| Reading of letter 1 (v2) | Line-by-line reading with v4, checked letter by letter against its literal output | 89% of the letters read match | editing |
| Table v5 | v4 + the published key (Garvía García 2026; Cyphersolver `anover1610`): 131 new groups and 24 values that improve the match with both copies | copy on f. 296: 0.844; clear of images 43-44: 0.899 | editing |
| Reading of letter 1 (v3) | The same reading, revised on the literal output of v5 | 92% of the letters read match | editing |
| Transcription v2 of letter 2 | Line r06b added, which v1 had skipped (seen on image 301 at Cyphersolver's suggestion) | copy on f. 296 with v5: 0.848 → 0.867 | checked |
| Table v6 | v5 + the values Cyphersolver proposes that pass the v5 rule: 17 = d and 85 = agora | copy on f. 296: 0.874 | editing |
| Table v6b | v6 + G = s, gol = ministro, i = cho and xul = gu, which cannot be measured on the clear copies and fit letter 1 | — | editing, inferred |
| Reading of letter 1 (v4) | Reading revised on v6b and on transcription v2 of letter 1 (three signs copied again) | 95% of the letters read match | editing |
| Second copy of letter 1 | Another reader, blind; a third judges the disagreements and a fourth, the marks | 291 of 328 signs equal; 27 of 30 disagreements for the new copy | checked |
| Measuring the copies | The published key, unchanged, on each copy; score by words | −2.751 → −2.439; best shuffled, −2.949 | checked |
| Table v7 | v6b + eleven values, almost all from the published key, and the rule for the marks | copy on f. 296: 0.874 → 0.882 | editing |
| Reading of letter 1 (v5) | Reading on the agreed copy and table v7 | 142 of 149 words; 99% of the letters read match | editing |

Table v3 was built with letter 2 and its copy, so no held-out text is left to test it. The reading of letter 1 is therefore editing.
It rests on tests 1 and 2, made with the earlier tables.

## The cipher system

- **One- and two-digit numbers**: single letters or syllables. They have the same values in all three letters, for example
  15 = a, 28 = n, 33 = s, 35 = e, 32 = r, 51 = co, 54 = de, 57 = do, 72 = ra, 73 = re, 76 = ro.
- **Letter groups with one vowel**: they **keep the vowel and change the consonant**, through fixed "frames" (inferred, firm):
  - `J·` = s· (Ja sa, Je se, Ji si, Ju su);
  - `b·` = p· (ba pa, be pe, bo po);
  - `cl·` = t· (cla ta, cle te, clo to);
  - `f·l` = l· (fal la, fel le, fol lo, fil li);
  - `x·l` = g· (xal ga, xil gi, xol go);
  - `g·l` = d· (gol do; in v5, `gul` = muy);
  - `m·l` = the vowel alone (mel e, mol o).
- **Three-digit numbers and some letter groups**: whole words. Among them: 230 = Su Magestad, 221 = servicio, 255 = vuestra,
  156 = Francia, 155 = Flandes, `bus` = carta, `pan` = rey, `par` = razón, `pla` = remedio, `per` = rebeldes,
  `dar` = cuidado, `ya` = particular.
- **Single signs**: R and S = que, V = de, B = me, C = mi, A = ma; G (long-tailed g) = s, from v6b.
- **The marks.** Brice Dudout published the rule on Cyphersolver on 23 December 2026 (`anover1610`, `contributor_dudout_bne8695`), from letters of
  the king that have a clear copy. **A stroke above a sign, or an underline, cancels it. Two dots above double it** (`15:` = aa, `32:` = rr,
  `68:` = nn). `S:`, with the two dots beside it, is "qui". The rule holds in letter 2: when it is applied, the match with its copy rises from
  0.875 to 0.882 (checked).
- The full table, with the source of each value, is in `resultados/tabla_1610_v7.tsv` (the earlier ones stay in their files). A few groups that occur only once have two
  words run together there (`220`, `glis`). These are leftovers of the automatic match and should not be taken as
  readings.

## Letter 2 (f. 298r-v): Philip III to Carlos Roca, Valladolid, 10 April 1610

The text is that of the clear copy on f. 296r-v (`resultados/claro_mss775_f296.txt`), translated. The cipher confirms it (checked:
`resultados/edicion_v3_cartas.txt`, letter 2). The notes say where the cipher adds something or differs.

> Copy of His Majesty's letter to Carlos Roca. *[The cipher adds: "The King".]*
>
> Carlos Roca: I have received your letter of 30 January last, and on the strength of your credentials the person you sent here has
> told me all that he was charged with. I am most grateful for the zeal you show in my service, answering in this to the service you
> say your forebears did the Emperor my lord, may he be in glory. And it is my pleasure that you go to the Count of Fuentes and inform him,
> and tell him all that has been put to me here on your behalf and whatever else you have to say. I have ordered him to hear you
> very kindly and to honour you as you deserve, and to discuss and settle with you all that is to be done. As for the reward, you
> will learn more of it from him. And you may be quite sure that I will take the account of you that is due, and that the favour I
> grant you will match the service you do me.
>
> Valladolid, 10 April 1610. *[In clear in the cipher letter.]*
>
> The original of this letter, signed by His Majesty, stays here. It was not sent now for fear that it might be seized, and […] it
> should be handed to Carlos Roca, who is now in Italy. So Your Lordship can assure him that this is why it is not sent now, until
> another occasion, once he knows that it has arrived there. — Andrés de Prada.

**Notes**

- "Who is now": in the copy the word is cut at the edge ("alla nd[…]", *hallándose*), and the cipher gives "…n do se" (inferred). The
  copy reads "agora en Ita[lia]"; at that place the cipher has the group `136`, which occurs nowhere else.
- "Answering in this to the service you say your forebears did": the copy writes "de si q[ue] v[uest]ros", and the cipher makes it clear:
  `54 38 O R 254` = "de z is que vuestro", that is, "dezís que vuestros" (you say that your; checked in the literal output; Cyphersolver reads it
  the same way). Up to version 4 we supplied "de sí [dieron]" here, which was not needed. It is on a cipher line (r06b) that transcription v1
  skipped.
- "The Emperor my lord": the cipher gives "hizieron al rey mi señor emperador mi señor". **Correction:** version 4 said that `pan` (king) is not
  cancelled. It is not underlined, but it has a T-shaped stroke above, like the `40` in r19 (checked on the image). So all three words, "rey mi
  señor", are cancelled, and the cipher says the same as the copy: "al Emperador mi señor". The last group is cut by the edge and looks like
  "C 220" (NOT VERIFIED).
- "As you deserve" and "more particularly": the sign is `bru` (como), not `bu` (checked on the image). Transcription v3 of letter 2 corrects
  thirteen places like this one. **It is not a full second copy:** one is still needed.
- Prada's note is addressed to "Your Lordship". That this is the Count of Fuentes is **inferred**, because the letter sends Roca to
  him.
- The line at the foot of f. 298r, below the rule, is the start of the note: "el original desta carta firmada de Su Magestad".

## Letter 1 (f. 294r-v): what the king orders to be answered to Carlos Roca's envoy

It has no clear copy. It mixes cipher lines with phrases in clear. In this version the clear phrases are given in full, copied from the image.

**The text in Spanish.** Italics: what is in clear. `[x]` is a sign that cannot be read; `¿ ?`, something doubtful. Period spelling.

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

**In English:**

> What His Majesty orders to be answered to the person who has come here in the name of Carlos Roca: that he go to the Count, and inform him and
> tell him of all the notices he has given and whatever else he may have to say, for His Majesty has ordered him to hear him very kindly and
> `[pa]` to the three things he asks.
>
> [1] His Majesty assures him of the protection of his person and of those who come with him, and that in no case, and at no request made to His
> Majesty by the Kings of France and `[con]`, will he be handed over, nor any of those who ¿come in his? company.
>
> 2 *That in His Majesty's kingdoms the Holy Office of the Inquisition is not accustomed to inquire into cases that have happened outside them,
> and that if they commit none* the said Carlos Roca and those who come with him, for the time they are in the said kingdoms, may be safe, he
> and his people.
>
> *His Majesty will have the service he does him rewarded according to his greatness, and, the better to do it, wishes that* since `[b…]` to the
> Count, who is so important a minister, whom His Majesty so much `[lo]`, *he deal with what concerns the reward, and that through him what is to
> be done be settled, for as a person of such experience he will know how to give it its due* […]

**Line by line** (cipher only; `resultados/lectura_carta1_v5.tsv`):

| Line | Reading |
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
| r15 | él vinieren (cancelled: a en estos reynos) |
| r16 | el tiempo que estuvieren en (cancelled: esi) los di- |
| r17 | chos reynos podrán estar seguros él |
| r18 | y los suyos |
| v01 | pues [b...] |
| v02 | al Conde que es ministro tan principal |
| v03 | quien Su Magestad haze tanta [lo] |

- **How much is read** (`resultados/cotejo_lectura_carta1_v5.txt`): 142 of the 149 words in cipher; 3 are doubtful and 4 remain unread. Of
  the letters read, 573 of 580 (99%) are in the literal output of table v7.
- **The second copy** (checked). A second reader copied the whole letter without seeing the first copy, the key or the reading. The two copies
  agree on 291 of 328 signs (89%). A third reader judged 30 disagreements without knowing whose each option was: they sided with the new copy in
  27, and got all 12 controls right. A fourth looked only at the marks and agreed with the new copy in 46 of 47 places. **Our first copy was
  wrong in one sign out of ten.** The agreed copy is `resultados/transcripcion_v3_carta1.txt`.
- **It improves without touching the key** (checked, `resultados/medida_copias_carta1.json`). With the published key, unchanged, the score by
  words of *Don Quixote* goes from −2.751 with the earlier copy to −2.439 with the agreed one; the best of 200 shuffled keys gives −2.949. The
  score by three-letter runs does not change (−2.172 and −2.169): it does not tell "les" from "los". The word score was added after seeing that.
- **What is corrected:**
  - it is **Carlos** Roca, not "Carles": the sign is `fol` (lo), which we had copied as `fel` (le) nine times;
  - r01 begins "Lo que Su Magestad manda responder" (what His Majesty orders to be answered); before, "[…] responderá";
  - r11 says "no será entregado él ni ninguno de los que…" (he will not be handed over, nor any of those who…);
  - r13 is just "compañía"; r18, "y los suyos"; r04, "todos los avisos".
- **Cancelled signs** (the rule is Brice Dudout's; see "The cipher system"). At the end of r15 ten marked signs say "a en estos reynos" (to in
  these kingdoms). The secretary cancelled them and went on with "el tiempo que estuvieren en los dichos reynos". In r16 three more are cancelled.
- **What stays doubtful or unread:**
  - `pa` (r07): by its place, a verb. `con` (r11): by its place, another king or country, since it says "the Kings of France and…" (inferred);
  - `lo` (v03): the published key gives "prevención", which does not fit here. After `lo` there is a cancelled 50;
  - v01: "pues" and one more sign, `11?` (b), by the fold. The text goes on with "al Conde";
  - r12, end: the signs are half hidden by the fold. "Vinieren en su" is proposed from the sense;
  - r17 "podrán": the cipher has `15` (a) where `17` (d) is needed. Both readers see 15; it looks like a slip of the secretary's (inferred);
  - `gel` = manda comes from the published key; here it is followed by two crossed strokes whose meaning we do not know.
- **What it is (inferred).** It is not a letter to Roca. It is the answer the king orders to be given to his envoy, point by point. The numbers in
  the margin (a "2" in clear, and what looks like a "1" in r08) count the "three things he asks": to be protected and not handed over, that the
  Inquisition should not call him to account, and the reward.
- Who Carlos Roca was is **NOT VERIFIED**. That he feared being handed over to the King of France is deduced from what he is promised. The subject
  fits the spring of 1610, when Henry IV was preparing for war.

## The letter on images 42-43 of Mss/8695

This is Philip III's letter to the Count of Fuentes from which the table was built. It deals with the King of France's preparations
for the rebels to settle and fortify ("a Isladeras", the copy says), and with the peace with those of the islands. Its clear text is
on images 43-44 of the same volume (`resultados/claro_mss8695_43-44.txt`). It is not a new reading: the period clear text is in the
volume.

## A third letter: San Lorenzo, 21 February 1610 (Mss/8695, image 16), on the Prince of Condé

An original from Philip III to the Count of Fuentes, signed "Yo el Rey" and "Andrés de Prada". It opens in clear, *"Después que os escriví la carta cuyo duplicado va con esta"* ("Since I wrote you the letter whose duplicate goes with this one"), and goes on in cipher, some 19 lines and 425 groups. **It was not used to build any table.** It was copied on 27 December 2026, with table v4 already published, and read with it unchanged.

> **It is not a new reading.** The volume holds the letter's period clear text: it starts on image 15 and ends on the left half of image 16, beside the cipher. We did not notice it when copying the cipher. Brice Dudout transcribed the cipher and that clear text in Cyphersolver (`anover1610`, folder `contributor_dudout_bne8695`, 23 December 2026). The place in the date is "S.t Lor.ço", San Lorenzo (checked in the image); earlier versions said Valladolid in error.

**Checked with table v4** (`analisis/comprobar_v4_carta16.py`, no sealed prediction):
- Table v4 gives a value to 376 of the 425 groups (0.885).
- The text is closer to the Spanish of the *Quijote* than with any of 200 shuffled tables: score −2.217; the best shuffled, −2.331.

**The period clear text:**
- **Checked** in our image 16: the end, "…y porque se entiende que en Fran[cia] dessean que el Pr[íncip]e vaya a Roma, estaréis advertido para no consentirlo de ninguna manera sin tener orden mía para ello" ("and since it is understood that in France they wish the Prince to go to Rome, you shall be warned not to allow it in any way without my order").
- **According to Dudout's transcription** (NOT VERIFIED by us: we do not have image 15), it begins "A tocante al P(rincipe) de Conde he resuelto que salga de Fland(e)s y passe a esse estado" ("As to the Prince of Condé, I have resolved that he leave Flanders and pass to that state"). The king orders Fuentes to receive the prince under his protection. He also asks Fuentes to show in public a wish that the prince come to terms with the King of France (inferred) while working in secret for the contrary.

**With table v5** (literal output in `resultados/edicion_v5_cartas.txt`). Table v5 includes the published key, so this is not a test. Group `yal`, which that key reads "Príncipe", occurs three times. The literal output gives, among others, "al Principe", "que salga de flandes i pase a el estado", "por la poca seguridad que", "con la prudencia que de uos me prometo" and "que el Principe uaia a Roma" (checked). Group `25` we had inferred to be **e**; the published key gives the same value. The match with the clear text has not been measured letter by letter (NOT VERIFIED).

**What changes from the earlier version.** The Prince of Condé hypothesis, given as NOT VERIFIED, is confirmed by the period clear text. Whether the "Carlos Roca" of the April letters is connected with Condé is still a hypothesis (NOT VERIFIED).

## Limits

- Letter 1 now has two independent copies, but **all the readers are the same kind of program** (Claude models) and may share errors. They do not
  replace a person. The second reader could see the letter's clear phrases, which are on the same image.
- Letter 2, those of Mss/8695 and the clear copy still have a single reader. In letter 1 that first copy was wrong in one sign out of ten.
  Letter 2 was copied after sealing, but the copyist already knew the table.
- The clear copy on f. 296 has words cut at the right edge of the verso, which have not been guessed.
- The reading of letter 1 is editing, with no held-out text. Four words cannot be read and three are doubtful. Some values (G, gol, i, xul, hilp,
  gli) are accepted mainly because they fit it.
- No search has been made in other archives for who Carlos Roca was, nor for any earlier reading outside Cyphersolver.

## Files

| File | What it is |
|:---|:---|
| `resultados/transcripcion_v1_carta1.txt`, `..._carta2.txt`, `..._mss8695_carta42.txt` | Transcriptions of the cipher |
| `resultados/claro_mss775_f296.txt`, `resultados/claro_mss8695_43-44.txt` | Period clear texts |
| `resultados/prueba1_resultado.md`, `resultados/prueba2_resultado.md` | The two sealed tests |
| `resultados/tabla_1610_v3.tsv`, `resultados/edicion_v3_cartas.txt` | Table v3 and literal line-by-line output |
| `resultados/edicion_v3_medidas.json` | Check against the copy on f. 296 |
| `resultados/tabla_1610_v4.tsv`, `resultados/edicion_v4_cartas.txt`, `resultados/edicion_v4_medidas.json` | Table v4, literal output and measure |
| `resultados/tabla_1610_v5.tsv`, `resultados/edicion_v5_cartas.txt`, `resultados/edicion_v5_medidas.json` | Table v5, literal output of the four letters and measures |
| `resultados/transcripcion_v2_carta1.txt`, `resultados/transcripcion_v2_carta2.txt` | Transcriptions v2 (letter 1: three signs copied again; letter 2: line r06b) |
| `resultados/tabla_1610_v6.tsv`, `resultados/edicion_v6_cartas.txt`, `resultados/edicion_v6_medidas.json` | Table v6, literal output and measures of Cyphersolver's six proposals |
| `resultados/tabla_1610_v6b.tsv`, `resultados/edicion_v6b_cartas.txt` | Table v6b and the literal output version 4 used |
| `resultados/transcripcion_v1_carta1_lectorB.txt`, `analisis/protocolo_segunda_lectura_carta1.md` | Second copy of letter 1, made blind, and its rules |
| `resultados/comparacion_lectores_AB_carta1.tsv`, `resultados/juicio_ciego_carta1_*.tsv`, `resultados/juicio_marcas_carta1_*.tsv` | Comparison of the two copies, judgement of the disagreements and of the marks |
| `resultados/transcripcion_v3_carta1.txt`, `resultados/transcripcion_v3_carta2.txt` | Agreed copy of letter 1; letter 2 with thirteen places corrected |
| `resultados/medida_copias_carta1.json` | Both keys, unchanged, on the four copies |
| `resultados/tabla_1610_v7.tsv`, `resultados/edicion_v7_cartas.txt`, `resultados/edicion_v7_medidas.json` | Table v7, literal output and measure this reading uses |
| `resultados/lectura_carta1_v5.tsv`, `resultados/cotejo_lectura_carta1_v5.txt` | Reading v5 of letter 1 and its check |
| `resultados/lectura_carta1_v4.tsv`, `resultados/cotejo_lectura_carta1_v4.txt` | Reading v4 of letter 1 and its check (earlier ones in `..._v1.tsv` to `..._v3.tsv` and their checks) |
| `resultados/transcripcion_v1_mss8695_carta16.txt`, `resultados/edicion_v4_carta16.txt`, `resultados/comprobar_v4_carta16.json` | Letter of 21-II-1610: transcription, literal output with v4 and measure |
