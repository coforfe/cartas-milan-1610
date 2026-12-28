# Two cipher letters of Philip III about Carlos Roca (1610): an annotated reading

Biblioteca Nacional de España, Mss/775, ff. 294r-v and 298r-v (cipher) and f. 296r-v (clear copy). Used with them: the letter on
images 42-43 of Mss/8695, from the same year and in the same cipher. Images: BNE, public domain, CC BY 4.0.

Version 4, 28 December 2026 (v1 read 17 lines of letter 1; v2, with table v4, reads 18; v3 uses table v5, which adds the published key; v4 takes in the checks Cyphersolver proposed and reads 19). The transcription, table and reading were made by an AI model (Claude, by Anthropic) under the
direction of the project's author. **No expert has reviewed them yet.**

> **Version 4 (28 December 2026).** Cyphersolver (Daniel Bourdeau, [notice 4479](https://github.com/dbourdeau/cyphersolver/issues/4479)) proposed checking on the images a line that might be missing in letter 2, the underlines in its r07, six values of the table and some signs of letter 1. We have checked them: the line was missing, and all six values enter the edition. Two improve the match with the clear copy; four cannot be measured that way, or lower it slightly (`xul`), and enter only because they fit letter 1. Details under "How it was read" and in the notes to each letter.

> **Correction (27 December 2026).** The cipher had already been published: Alberto Garvía García rebuilt it (Zenodo, 2026, doi 10.5281/zenodo.24174363) and Cyphersolver holds it (`anover1610`), with additions by Damien Bauchau and Brice Dudout. Our table was made without knowing it. The letters of Mss/8695 on images 16 and 42-43 had already been transcribed by Brice Dudout, with their period clear leaves. Table v5 joins the two keys (`resultados/edicion_v5_cartas.txt`), and from version 3 this reading uses it.

## In brief

- **Letter 2** (f. 298r-v) is Philip III's letter to **Carlos Roca**, written at Valladolid on 10 April 1610 and put into cipher. It
  is followed by a note from **Andrés de Prada**, also in cipher. Folio 296r-v holds a clear copy of both. **Read (checked):** table
  v2, sealed before that leaf was copied, reproduces 67% of its letters. The best of 200 shuffled tables reaches 25%.
- **Letter 1** (f. 294r-v) deals with the same matter and has no clear copy. **Read in part:** 19 of its 21 cipher lines give
  connected text, one of them only in part. What can be read: Carlos Roca must go to the Count of Fuentes and tell him everything; the king assures him of his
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
| Reading of letter 1 (v2) | Line-by-line reading with v4, checked letter by letter against its literal output | 89% of the letters read match | editing |
| Table v5 | v4 + the published key (Garvía García 2026; Cyphersolver `anover1610`): 131 new groups and 24 values that improve the match with both copies | copy on f. 296: 0.844; clear of images 43-44: 0.899 | editing |
| Reading of letter 1 (v3) | The same reading, revised on the literal output of v5 | 92% of the letters read match | editing |
| Transcription v2 of letter 2 | Line r06b added, which v1 had skipped (seen on image 301 at Cyphersolver's suggestion) | copy on f. 296 with v5: 0.848 → 0.867 | checked |
| Table v6 | v5 + the values Cyphersolver proposes that pass the v5 rule: 17 = d and 85 = agora | copy on f. 296: 0.874 | editing |
| Table v6b | v6 + G = s, gol = ministro, i = cho and xul = gu, which cannot be measured on the clear copies and fit letter 1 | — | editing, inferred |
| Reading of letter 1 (v4) | Reading revised on v6b and on transcription v2 of letter 1 (three signs copied again) | 95% of the letters read match | editing |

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
- **Underlining** seems to cancel a sign (inferred): in letter 2 "mi señor" is underlined just before "emperador mi señor".
- The full table, with the source of each value, is in `resultados/tabla_1610_v6b.tsv` (the earlier ones stay in their files). A few groups that occur only once have two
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
- "Answering in this to the zeal your forebears showed": this passage is on a cipher line (r06b) that transcription v1 skipped. Seen
  on image 301 on 28 December (checked), it gives "esto al que de […] vuestro[s] predece[s]ores".
- "The Emperor my lord": the cipher gives "hizieron al rey **mi señor** emperador mi señor". The groups for "mi señor" (`C`, `220`)
  are underlined; `pan` (king) is not: the stroke below it is the tail of the p, as in the "rey" of the heading (checked on the image).
  If underlining cancels, the secretary wrote "al rey mi señor", struck out "mi señor" and went on with "emperador mi señor", without
  striking out "rey" (inferred). The last group is cut by the edge and looks like "C 220" (NOT VERIFIED).
- Prada's note is addressed to "Your Lordship". That this is the Count of Fuentes is **inferred**, because the letter sends Roca to
  him.
- The line at the foot of f. 298r, below the rule, is the start of the note: "el original desta carta firmada de Su Magestad".

## Letter 1 (f. 294r-v): on how to receive Carlos Roca

It has no clear copy. It carries three phrases in clear, which give the subject:

- "That in His Majesty's kingdoms the Holy Office of the Inquisition is not accustomed to inquire into cases that happened outside
  them, and that not committing them…"
- "His Majesty will have the service he does rewarded according to his greatness…"
- "to deal with what concerns the reward…"

The cipher read with table v6b. Brackets mark what cannot be read, and ¿? marks doubt. Lines r18 and v01 give no connected text
and are left unread; r12 only in part. The Spanish reading is given first, then a translation.

| Line | Reading | Translation |
|:---:|:---|:---|
| r01 | […] Su Majestad […] responderá a la persona que aquí ha | […] His Majesty […] will answer the person who has |
| r02 | venido en ¿nombre? de Carles Roca, a s[…] | come in the ¿name? of Carles Roca, to [his…] |
| r03 | […] que acuda al Conde y le advierta y | […] that he go to the Count and warn him and |
| r04 | comunique con él todos […] avisos que ha | tell him all […] notices that he has |
| r05 | dado, y lo demás que tuviere que decir, que | given, and whatever else he has to say, for |
| r06 | Su Majestad le ha ordenado que le oiga muy grata- | His Majesty has ordered him to hear him very kind- |
| r07 | mente y […] a las tres cosas que pide, que | ly and […] to the three things he asks, that |
| r08 | que le asegurará Su Majestad la protección de s[u] | that His Majesty will assure him the protection of [his] |
| r09 | persona y de los que con él vinieren, y que | person and of those who come with him, and that |
| r10 | por ¿ningún? caso ni instancia que se haga a Su Majestad por | in ¿no? case nor request made to His Majesty by |
| r11 | los de Francia y […] no será entregado el | those of France and […] he will not be handed over |
| r12 | ninguno de los que […] | none of those who […] |
| r13 | compañía s[…] | company […] |
| r14 | a él, dicho Carles Roca, y [a] los que con | to him, the said Carles Roca, and to those who with |
| r15 | él vinieren a estos reinos | him come to these kingdoms |
| r16 | el tiempo que estuvieren en […] di- | the time they are in […] the said |
| r17 | -chos reinos podrán estar seguros el | kingdoms they may be safe the |
| v02 | al Conde, que es ministro tan principal | to the Count, who is so important a minister |
| v03 | que en Su Majestad hace tantas prevenciones que | that in His Majesty makes so many preparations that |

- **Letter-by-letter check** (checked, `resultados/cotejo_lectura_carta1_v4.txt`): of the letters this reading claims to read, 544 of
  575 (95%) are in the literal output of table v6b. The rest are vowels or single letters supplied from the sense, mainly in "ningún",
  "nombre" and "asegurará". With v5, 523 of 567 matched (92%); with v4, 484 of 542 (89%).
- **What v6b changes** (checked in the literal output; the values were proposed by Cyphersolver):
  - `17` = d gives "advierta", which is no longer doubtful;
  - `G` = s gives "avisos", "demás", "tres cosas" (before, "otras cosas") and "reinos";
  - `i` = cho gives "el dicho Carles Roca" and "dichos reinos"; `gol` = ministro, "al Conde, que es ministro tan principal";
  - `xul` = gu gives "ninguno de los que…" in r12, which could not be read before.
- **Signs copied again** (`resultados/transcripcion_v2_carta1.txt`): the "11" in r10 is a 15, like the one at the end of r04, and gives
  "se haga" (checked by comparing the shapes). In r02 the "51" looks like a 55; with `11` = b, as in the published key, it would read
  "en nombre de Carles Roca", but that value lowers the match with the clear of letter 42-43 and does not enter the table (hence
  ¿nombre?). v01 is "G.? 30 bu 35 33 11?"; whether the first sign is cipher or a "q." of the clear text cannot be told. "pa" (r07)
  and "con" (r11) read so on the image and still have no value.
- **What v5 changes** (checked in the literal output): "muy", "vinieren", "reinos", "estuvieren" and "decir", which were supplied from
  the sense, now come out of the table. Three groups that had no value are read with values from the published key: `101` = aviso
  (r04), `205` = instancia (r10) and `238` = tiempo (r16). In r03 v5 gives "a o u i er ta", which fits "advierta" better than
  "avise"; it stays doubtful, because letter 2 says "le aviséis" at the same point (settled in v6b: `17` = d gives "advierta").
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

- A single reader, an AI model, for all three letters and the copy. Doubts in the transcription are marked "?". Letter 2 was copied
  after sealing, but the copyist already knew the table.
- The clear copy on f. 296 has words cut at the right edge of the verso, which have not been guessed.
- The reading of letter 1 is editing, with no held-out text. Two of its cipher lines cannot be read and another only in part. Four
  values of table v6b (G, gol, i, xul) are accepted only because they fit it.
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
| `resultados/tabla_1610_v6b.tsv`, `resultados/edicion_v6b_cartas.txt` | Table v6b and the literal output this reading uses |
| `resultados/lectura_carta1_v4.tsv`, `resultados/cotejo_lectura_carta1_v4.txt` | Reading v4 of letter 1 and its check (earlier ones in `..._v1.tsv` to `..._v3.tsv` and their checks) |
| `resultados/transcripcion_v1_mss8695_carta16.txt`, `resultados/edicion_v4_carta16.txt`, `resultados/comprobar_v4_carta16.json` | Letter of 21-II-1610: transcription, literal output with v4 and measure |
