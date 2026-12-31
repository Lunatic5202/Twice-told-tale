# Spanish (neutral Latin American): final review

Lead-editor pass over the whole game (prologue → endings, then every interface
file), English beside Spanish, then a second read of the Spanish alone.
41 lines changed in 12 files. `fit_latin.py` reports 0. `check_tl.py` reports
only the 3 intended identical strings listed at the end. No `old` string is
duplicated within the language.

## Cross-file decisions

- **The Doctor's black case → la caja, everywhere.** Act 2 has Niwa's
  “un corazón en una caja”, Act 3 is «La segunda caja», so the case is the
  second box and the title pays off. Act 4's choice («Mira dentro de la caja»),
  ending F (la abriste, mirándola, llevársela, Guárdala… inofensiva) and the
  gallery (ending F «La caja de la Gnosis», CG «La caja negra») now match.
- **“Sorry” / “I'm sorry” → «Lo siento».** The Wanderer's slip in 3.6 is now
  “Lo siento.” (was “Perdón.”), so the Echo's fear in the same scene
  («Que me diga “lo siento”», «No sé qué hacer con un “lo siento”») and the Act 4
  apology (“Lo siento.” / “Siento haberte dejado ahí.”) quote the same words.
  The narration says “esas palabras”. The Echo's own offhand “…No. Perdón.” in
  1.2 stays: it's a different, careless apology.
- **Scene titles in sentence case.** Only proper names keep capitals (el Anexo
  del Archivo, la Puerta del Margen, la Sala de Ciencias, la Akademiya, Sumeru).
  Changed: El Comedor → El comedor, La Azotea → La azotea, Patio de la
  Akademiya → El patio de la Akademiya (article like the other places),
  La puerta del Archivo → La puerta del archivo.
- **Menu choices: tú imperatives everywhere** (Endulza, Usa, Pídele, Pregúntale,
  Cierra, Cruza in Act 1), matching the second-person narration and Acts 2–4.
  Spoken choices stay in « » with no final period (fixed one in 3.3).
- **Seal pun.** Act 3 sets it up (Echo: “Entiendo que quieres que deje de
  contestarte”) and the endings pay it off (Nahida: “Hiciste que el sello solo
  te respondiera a ti… alguien más podría contestarte”). Checked, no change.
- **“Both can be true”** = «Las dos cosas pueden ser ciertas» in 2.7 and 3.6;
  Act 4's “Both are true” = «Las dos cosas son ciertas». Already consistent.
- **Rule of Three.** It occurs once (2.17): «Dicen que a la tercera va la
  vencida, pero los cuentos cambian en la cuarta». No other line repeats it.
- **Nahida's title → «la Diosa de la Sabiduría»**, the wording the official
  Spanish game text uses. The glossary's “Dios de la Sabiduría” is
  masculine; flagged for the creator below.
- **Crystal marrow → «médula cristalizada»**, the official Spanish Genshin item
  name (2.8, 2.9).
- **Hat Guy → «Chico del Sombrero»** kept: I couldn't find an official Spanish
  rendering. Music tracks match (Chico del Sombrero / (reprise)).
- **Music names match the scenes:** “The Old Dawn” → «El alba antigua» (the
  Doctor's note in 3.5); “Warm Table” = Act II title «La mesa tibia»;
  “The Doctor's Hour” uses the Act IV title «La hora del Doctor»; “Marginalia”
  = «Notas al margen» (prologue title).
- **Heroine ↔ Dottore: usted.** Act 4 (“Usted dijo que nos vería aquí”) is the
  only line where she speaks to him. Act 3 and the endings give her no line
  to him, so nothing needed changing. Dottore uses usted with everyone, and
  the Echo and the Wanderer answer him with contemptuous tú.
- **Interface.**
  - Confirm buttons «Sí» / «No»: the prompts are yes/no questions; “Cancelar”
    was a workaround for the checker.
  - Help tab «Mouse», the everyday Latin American word (was «Ratón»).
  - Save-page tabs «A» / «R»: one letter like the English A / Q (the
    page heading spells out «Guardados automáticos / rápidos»). «Auto» /
    «Rápido» widened a row designed for single letters.
  - Ending 1 stays «La Archivista paga»: short, natural, and Dottore's
    “precio módico” is in the summary line.
  - Ending A stays «Su nombre»: “su” covers both her and him.
- **Interruptions** use the em dash (“Yo—”, “Y tú—” in the prologue, as
  everywhere else); hesitations keep “…”.
- **Kettle = hervidor, teapot = tetera** in every act (Act 1 had “tetera” for
  the kettle twice).

## Notable rewrites
- 1.7 “faster than a page a day” → «Entonces se nos acaba el tiempo antes que
  las páginas» (was the ungrammatical «más rápido que a página por día»).
- 2.4 choice «Despertaste por tu cuenta. Eso cuenta». The extra “cuenta”
  echoes the counting, and the change drops the ambiguous “solo”.
- 2.16 «(áspero) Pues yo siento que la rompí» replaces the calque «Se siente
  como si…».
- 3.7 Nahida: «Uno de ellos, ninguno o los dos» (now the subject, answering
  «Quién empuña la pluma»; was «A uno de ellos…»).
- 2.15 word order «todas las hierbas que en la aldea tenían nombre».
- 2.7 stage direction punctuation «(Se ríe, y luego ya no).», like the rest.

## Key terms (final)

| English | Español |
|---|---|
| Act I: Two at the Same Table | Dos en la misma mesa |
| Act II: The Warm Table | La mesa tibia |
| Act III: The Second Box | La segunda caja |
| Act IV: The Doctor's Hour | La hora del Doctor |
| A Her Name · Warm | Su nombre · Cálido |
| B The Lamp-Keeper · Bittersweet | El farolero · Agridulce |
| C The Passenger · Golden | El pasajero · Dorado |
| F The Gnosis Box · Horror | La caja de la Gnosis · Terror |
| G Burned Pages · Tragedy | Páginas quemadas · Tragedia |
| H Blank Page · Existential | La página en blanco · Existencial |
| N Margins · Open | Márgenes · Abierto |
| 1 The Archivist's Fee · Cold | La Archivista paga · Frío |
| 2 Burn It Down · Violent | Que arda todo · Violento |
| 3 The Quiet Page · Still | La página callada · Quietud |
| ENDING [code] / ACT | FINAL [code] / ACTO |
| ending A cover line: A Tale Told Once, and Well. | Un cuento contado una vez, y bien contado. |
| the case / the black case | la caja / la caja negra |
| “stayed.” (the word she writes) | «Se quedó». |
| Thirty pages. One name will remain. | «Treinta páginas. Quedará un solo nombre». |
| I know. (Wanderer's refrain) | Lo sé. |
| Sorry / I'm sorry (Wanderer) | Lo siento. |
| Both (of those) can be true. | Las dos cosas pueden ser ciertas. |
| The Rule of Three… | a la tercera va la vencida, pero los cuentos cambian en la cuarta |
| answer only to you / answer back | responder / contestar |
| Hat Guy | Chico del Sombrero |
| Quill / scribbler / the Pen | Plumilla / garabateadora / la Pluma |
| Kabu | Kabu |
| God of Wisdom (Nahida) | la Diosa de la Sabiduría |
| crystal marrow | médula cristalizada |
| the old dawn / The Old Dawn (track) | el alba antigua / El alba antigua |
| the seal / the record / fee | el sello / el registro / precio (módico) |
| kettle / teapot / cup / bowl | hervidor / tetera / taza / tazón |
| The Archive Annex / The Annex | El Anexo del Archivo / El Anexo |
| The Akademiya Rooftop | La azotea de la Akademiya |
| The Archive Door | La puerta del archivo |
| Akademiya Courtyard / The Dining Hall | El patio de la Akademiya / El comedor |
| Evening / Dusk / Afternoon / Late Afternoon | Atardecer / Crepúsculo / Tarde / Tarde avanzada |

## Strings intentionally identical to the English (need a checker exception)
- `screens.rpy` `"No"` → `"No"` (confirm prompts).
- `screens.rpy` `"Mouse"` → `"Mouse"` (Help tab).
- `screens.rpy` `"{#auto_page}A"` → `"{#auto_page}A"` (save-page tab).

## Open questions for the creator
- The glossary lists “Dios de la Sabiduría”. The official Spanish game text
  calls Nahida “la Diosa de la Sabiduría”, so the game now uses that. Should
  the glossary change?
- I couldn't confirm an official Spanish form of “Hat Guy”. «Chico del
  Sombrero» is kept.
- Ending 1 «La Archivista paga» reads as “the Archivist pays”. If the card has
  room, «El precio de la Archivista» is closer to the English.

## Restored story text (second pass)

185 lines added from the script comments, in the same voice as the rest of the narration. Adapted lines:

- **4.3**: “It was never a pen. It is the quill…” → “Nunca fue una pluma cualquiera. Es la plumilla con la que remendaste la página once.” — Pluma / plumilla payoff; "never a pen" would contradict itself in Spanish, so "never just any pen".
- **1.7**: “The scribbler has a spine.” → “La garabateadora tiene agallas.” — agallas for "spine".
- **1.7**: “So much for one more night.” → “Y para eso esperamos una noche más.” — dry, not a calque.
- **endings G**: “It is worse: recognition.” → “Es peor: ya lo esperaba.” — "reconocimiento" would read as gratitude.
