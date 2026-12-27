# Two cipher letters of Philip III about Carlos Roca (1610): an annotated reading

Biblioteca Nacional de España, Mss/775, ff. 294r-v and 298r-v (cipher) and f. 296r-v (clear copy). Used with them: the letter on
images 42-43 of Mss/8695, from the same year and in the same cipher. Images: BNE, public domain, CC BY 4.0.

Version 2, 27 December 2026 (v1 read 17 lines of letter 1; v2, with table v4, reads 18). The transcription, table and reading were made by an AI model (Claude, by Anthropic) under the
direction of the project's author. **No expert has reviewed them yet.**

> **Correction (27 December 2026).** The cipher had already been published: Alberto Garvía García rebuilt it (Zenodo, 2026, doi 10.5281/zenodo.24174363) and Cyphersolver holds it (`anover1610`), with additions by Damien Bauchau and Brice Dudout. Our table was made without knowing it. The letters of Mss/8695 on images 16 and 42-43 had already been transcribed by Brice Dudout, with their period clear leaves. Table v5 joins the two keys (`resultados/edicion_v5_cartas.txt`); this reading still uses v4.

## In brief

- **Letter 2** (f. 298r-v) is Philip III's letter to **Carlos Roca**, written at Valladolid on 10 April 1610 and put into cipher. It
  is followed by a note from **Andrés de Prada**, also in cipher. Folio 296r-v holds a clear copy of both. **Read (checked):** table
  v2, sealed before that leaf was copied, reproduces 67% of its letters. The best of 200 shuffled tables reaches 25%.
- **Letter 1** (f. 294r-v) deals with the same matter and has no clear copy. **Read in part:** 18 of its 21 cipher lines give
  connected text. What can be read: Carlos Roca must go to the Count of Fuentes and tell him everything; the king assures him of his
  protection; he and those who come with him will be safe in these kingdoms; he will not be handed over.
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
| Table v4 | v3 + two values given by both clear copies: 60 = po ("poner", "podrá") and yi = persona ("vuestra persona") | likeness to the copy on f. 296: 0.818 (v3: 0.810) | editing |
| Reading of letter 1 | Line-by-line reading with v4, checked letter by letter against its literal output | 89% of the letters read match | editing |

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
  - `g·l` = d· (gol do, gul du);
  - `m·l` = the vowel alone (mel e, mol o).
- **Three-digit numbers and some letter groups**: whole words. Among them: 230 = Su Magestad, 221 = servicio, 255 = vuestra,
  259 = agora, 156 = Francia, 155 = Flandes, `bus` = carta, `pan` = rey, `par` = razón, `pla` = remedio, `per` = rebeldes,
  `dar` = cuidado, `ya` = particular.
- **Single signs**: R and S = que, V = de, B = me, C = mi, A = ma.
- The full table, with the source of each value, is in `resultados/tabla_1610_v3.tsv`. A few groups that occur only once have two
  words run together there (`220`, `xul`, `lo`, `glis`). These are leftovers of the automatic match and should not be taken as
  readings.

## Letter 2 (f. 298r-v): Philip III to Carlos Roca, Valladolid, 10 April 1610

The text is that of the clear copy on f. 296r-v (`resultados/claro_mss775_f296.txt`), translated. The cipher confirms it (checked:
`resultados/edicion_v3_cartas.txt`, letter 2). The notes say where the cipher adds something or differs.

> Copy of His Majesty's letter to Carlos Roca. *[The cipher adds: "The King".]*
>
> Carlos Roca: I have received your letter of 30 January last, and on the strength of your credentials the person you sent here has
> told me all that he was charged with. I am most grateful for the zeal you show in my service, in which you match the zeal your
> forebears showed the Emperor my lord, may he be in glory. And it is my pleasure that you go to the Count of Fuentes and inform him,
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
- "The Emperor my lord": the cipher gives "hizieron al rey mi…", followed by three groups (`220`, `cax`, `C22`) whose value is known
  only from this sentence. Whether the cipher said "king" or "Emperor" is **NOT VERIFIED**.
- Prada's note is addressed to "Your Lordship". That this is the Count of Fuentes is **inferred**, because the letter sends Roca to
  him.
- The line at the foot of f. 298r, below the rule, is the start of the note: "el original desta carta firmada de Su Magestad".

## Letter 1 (f. 294r-v): on how to receive Carlos Roca

It has no clear copy. It carries three phrases in clear, which give the subject:

- "That in His Majesty's kingdoms the Holy Office of the Inquisition is not accustomed to inquire into cases that happened outside
  them, and that not committing them…"
- "His Majesty will have the service he does rewarded according to his greatness…"
- "to deal with what concerns the reward…"

The cipher read with table v4. Brackets mark what cannot be read, and ¿? marks doubt. Lines r12, r18 and v01 give no connected
text and are left unread. The Spanish reading is given first, then a translation.

| Line | Reading | Translation |
|:---:|:---|:---|
| r01 | […] Su Majestad […] responderá a la persona que aquí ha | […] His Majesty […] will answer the person who has |
| r02 | […] venido […] con que […] de Carles Roca, a que | […] come […] with which […] of Carles Roca, to which |
| r03 | se acuda al Conde y le avise […] y | he should go to the Count and inform him […] and |
| r04 | comunique con él todo […] que ha | tell him everything […] that he has |
| r05 | dado, y lo demás que tuviere que decir, que | given, and whatever else he has to say, for |
| r06 | Su Majestad le ha ordenado que le oiga muy grata- | His Majesty has ordered him to hear him very kind- |
| r07 | mente y […] a las ¿otras? cosas que pide, que | ly and […] to the ¿other? things he asks, that |
| r08 | que le asegurará Su Majestad la protección de [su] | that His Majesty will assure him the protection of [his] |
| r09 | persona y de los que con él vinieren, y que | person and of those who come with him, and that |
| r10 | por ¿ningún? caso ni […] que se haga a Su Majestad por | in ¿no? case nor […] that is done to His Majesty by |
| r11 | los de Francia y no será entregado el | those of France, and he will not be handed over |
| r13 | compañía que | company that |
| r14 | a él, dicho Carles Roca, y [a] los que con | to him, the said Carles Roca, and to those who with |
| r15 | él vinieren a estos reinos, que | him come to these kingdoms, that |
| r16 | el […] que estuvieren en […] y le que di- | the […] who are in […] and him that the said |
| r17 | -chos reinos que podrán estar seguros el | kingdoms that they may be safe the |
| v02 | al Conde, que es de tan principal | to the Count, who is of such importance |
| v03 | que en Su Majestad hace tantas prevenciones que | that in His Majesty makes so many preparations that |

- **Letter-by-letter check** (checked, `resultados/cotejo_lectura_carta1_v2.txt`): of the letters this reading claims to read, 484 of
  542 (89%) are in the table's literal output. The rest are vowels or single letters supplied from the sense: "avise", "muy",
  "ningún", "reinos", "estuvieren".
- **What it says (inferred):** these are the instructions for receiving Carlos Roca. He is to go to the Count of Fuentes and tell him
  everything. The king has ordered that he be heard and assures him of his protection. Neither he nor those who come with him to
  these kingdoms will be handed over, and they will be safe; the clear phrases add that the Inquisition does not inquire into what
  happened outside the kingdoms. His service will be rewarded.
- "Carles Roca" in this letter, "Carlos Roca" in the other. Who he was, and why he might fear the Inquisition or being handed over
  to France, is **NOT VERIFIED**. The subject fits the spring of 1610, when Henry IV was preparing for war.

## The letter on images 42-43 of Mss/8695

This is Philip III's letter to the Count of Fuentes from which the table was built. It deals with the King of France's preparations
for the rebels to settle and fortify ("a Isladeras", the copy says), and with the peace with those of the islands. Its clear text is
on images 43-44 of the same volume (`resultados/claro_mss8695_43-44.txt`). It is not a new reading: the period clear text is in the
volume.

## A third letter: Valladolid, 21 February 1610 (Mss/8695, image 16)

An original from Philip III to the Count of Fuentes, signed "Yo el Rey" and "Andrés de Prada". It opens in clear, *"Después que os escriví la carta cuyo duplicado va con esta"* ("Since I wrote you the letter whose duplicate goes with this one"), and goes on in cipher, some 19 lines and 425 groups. **It was not used to build any table.** It was copied on 27 December 2026, with table v4 already published, and read with it unchanged.

**Checked** (`analisis/comprobar_v4_carta16.py`, no sealed prediction):
- Table v4 gives a value to 376 of the 425 groups (0.885).
- The text is closer to the Spanish of the *Quijote* than with any of 200 shuffled tables: score −2.217; the best shuffled, −2.331.

**Inferred:** group `25`, not in the table and found 26 times, is **e** ("se fue ofreciendo", "se entiende", "los bien"). It is not used in the measure.

**Editorial reading** (literal output in `resultados/edicion_v4_carta16.txt`; ‹…› = unread; brackets = supplied):

> ‹…› that he leave Flanders and pass ‹…› to ‹…›; and I charge you ‹…› to receive him, honour him and [ca]ress him, and look after his person ‹…› I have received ‹…› of my protection and [shel]ter ‹…› for the little ‹…› that ‹…› of his promises ‹…› On the one hand, ‹…› wish that he come to terms with him; on the other, you are to procure ‹…› the contrary, with the ‹…› I expect of you; and referring me ‹…› what concerns ‹…› was being offered; and because it is understood that in France ‹…› to ‹…› allow it in no way without having my order for it.

**Commentary** (inferred):
- The king tells Fuentes that someone is leaving Flanders for his government. Fuentes is to receive him, honour and caress him, and look after his person under the king's protection.
- He is to allow nothing, "in no way", without the king's order, because France wants something else.
- **Hypothesis, NOT VERIFIED:** it fits the flight of the Prince of Condé, who in February 1610 left Brussels for Milan to escape Henry IV. If so, the "Carlos Roca" of the April letters might be the same affair. No group read says "Condé". `133`, after "pase el…", has no value.

## Limits

- A single reader, an AI model, for all three letters and the copy. Doubts in the transcription are marked "?". Letter 2 was copied
  after sealing, but the copyist already knew the table.
- The clear copy on f. 296 has words cut at the right edge of the verso, which have not been guessed.
- The reading of letter 1 is editing, with no held-out text. Three of its cipher lines cannot be read.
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
| `resultados/lectura_carta1_v2.tsv`, `resultados/cotejo_lectura_carta1_v2.txt` | Reading of letter 1 and its check (v1 in `..._v1.tsv` and `cotejo_lectura_carta1.txt`) |
| `resultados/transcripcion_v1_mss8695_carta16.txt`, `resultados/edicion_v4_carta16.txt`, `resultados/comprobar_v4_carta16.json` | Letter of 21-II-1610: transcription, literal output and measure |
