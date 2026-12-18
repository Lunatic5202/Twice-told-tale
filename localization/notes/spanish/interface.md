# Español notes: interface and menu text

Files: common.rpy, credits.rpy, definitions.rpy, endings_ui.rpy, gallery.rpy, gui_effects.rpy, localization.rpy, logic.rpy, music.rpy, options.rpy, screens.rpy, screens_extra.rpy, variables.rpy (582 entries, all translated).

## Endings (gallery.rpy; the ending card and the "Final ·" CG titles use the same titles)

| Code | English title · tone | Español title · tone | Summary line |
|---|---|---|---|
| A | Her Name · Warm | Su nombre · Cálido | Escribiste el nombre del Trotamundos, y la tinta no se borró. |
| B | The Lamp-Keeper · Bittersweet | El farolero · Agridulce | Escribiste el verdadero nombre del Eco, y el sombrero cambió de manos. |
| C | The Passenger · Golden | El pasajero · Dorado | Soltaste la pluma y dejaste que lo escribieran juntos. |
| F | The Gnosis Box · Horror | La caja de la Gnosis · Terror | Querías saber qué había dentro. |
| G | Burned Pages · Tragedy | Páginas quemadas · Tragedia | Elegiste la puerta y los dejaste terminar la página sin ti. |
| H | Blank Page · Existential | La página en blanco · Existencial | No se escribió nada. La página sigue ahí. |
| N | Margins · Open | Márgenes · Abierto | El Eco lo terminó de su puño y letra. |
| 1 | The Archivist's Fee · Cold | La Archivista paga · Frío | El Doctor se cobró un precio módico: una página. |
| 2 | Burn It Down · Violent | Que arda todo · Violento | Desgarraste el Folio. El papel gritó. |
| 3 | The Quiet Page · Still | La página callada · Quietud | El Eco esperó en la puerta. Tú no estabas. |

Ending card "ENDING [code]" → FINAL [code]. Act card kicker "ACT" → ACTO.

## Jokes, wordplay and adapted lines
- **gallery.rpy (ending A)**: EN “Her Name” → “Su nombre” — Spanish *su* means both “her” and “his”, so the title covers the heroine and the Wanderer whose name she writes, without the awkward “the name she wrote”.
- **gallery.rpy (ending B)**: EN “The Lamp-Keeper” → “El farolero” (the lamplighter): in the ending he lights the archive lamps; one warm, old-fashioned word instead of “guardián de las lámparas”.
- **gallery.rpy (ending 1)**: EN “The Archivist's Fee” → “La Archivista paga” (“the Archivist pays”; *la paga* is also “the pay”) — “El precio de la Archivista” wraps to two lines at the card size; the summary keeps Dottore’s own words from endings.rpy, “un precio módico”.
- **gallery.rpy (ending 2)**: EN “Burn It Down” → “Que arda todo” (let it all burn).
- **gallery.rpy (ending 3)**: “The Quiet Page” → “La página callada” (a page that keeps quiet, personified); tone “Still” → “Quietud”.
- **gallery.rpy (ending N line)**: “in his own hand” → “de su puño y letra”, the exact Spanish idiom.
- **gallery.rpy (ending A line)**: “and the ink held” → “y la tinta no se borró”.
- **gallery.rpy (CG “The Tea”)**: → “A medio sorbo” (“mid-sip”): the CG is the Wanderer frozen in the doorway with the cup halfway; keeps the deadpan gag.
- **gallery.rpy (CG “Two Palms”)**: → “Palma con palma”; plain “Dos palmas” reads as clapping or palm trees.
- **gallery.rpy (CG “The Bow”)**: → “La cabeza gacha” (head bowed in shame, not a courtly bow); achievement “The Echo Bows” → “El Eco baja la cabeza”, so the two don’t repeat.
- **gallery.rpy (CG “The Folio Goes Black”)**: → “El Folio, fundido a negro” — the film term “fade to black”, which is also the ending.
- **gallery.rpy (CG “Hooked Pinkies”)** / **logic.rpy (“A Little Finger Promise”)**: → “Meñiques entrelazados” / “Promesa de meñique” (the Spanish name for a pinky promise), so CG and achievement differ.
- **gallery.rpy (CG “The Blank Dot”)**: → “Un punto en blanco”.
- **logic.rpy (“Tea for Two”)**: → “Té para dos”, which is also the song’s known Spanish title.
- **logic.rpy (“The Echo Bows” desc)**: EN “Even an echo can choose what it carries forward.” → “Hasta un eco puede elegir qué repite.” — an echo is repetition, so choosing what to repeat carries the meaning (not repeating the old cruelty).
- **logic.rpy (“A Story, Rewritten” desc)**: EN “and room for another” → “y margen para otra” — *margen* is both “room/leeway” and the book’s margin.
- **logic.rpy (“A Name Chosen Freely” desc)**: EN “The road ahead belongs to the one who walks it.” → “El camino es de quien lo anda.” — echoes Machado’s “se hace camino al andar”, fitting the Wanderer.
- **logic.rpy (“A Convenient Offer”)**: → “Una oferta muy conveniente” — the “muy” adds the irony for Dottore’s deal.
- **logic.rpy (“Steel in Step”)**: → “Aceros al compás” (blades keeping time); the description says “espadas”, not “hojas”, since *hojas* would also read as “pages”.
- **logic.rpy (stat cue “The page keeps the mark.”)**: → “La página guarda el trazo.” — *trazo* is a pen stroke, fitting the Pen counter.
- **logic.rpy (stat cue “The Echo shuts you out.”)**: → “El Eco te cierra la puerta.” (idiom; also fits the door motif).
- **music.rpy (“Double Trouble”)**: → “Lío por partida doble” (*por partida doble* = twice over; two of him).
- **music.rpy (“Clean Instruments”)**: → “Instrumental estéril” — *instrumental* is both a piece of instrumental music and the set of surgical instruments (*instrumental quirúrgico*); sterile for Dottore’s theme.
- **music.rpy (“Three Pages”)**: → “Quedan tres páginas” (“three pages left”): the cue plays on the countdown.
- **music.rpy (“What We Can't Take Back”)**: → “Lo que no tiene vuelta atrás” (idiom).
- **music.rpy (“What Was Written”)**: → “Lo que estaba escrito” — also the fate idiom “estaba escrito”.
- **music.rpy (“Three Hundred and Eleven”)**: → “Trescientas once” (feminine, as in act2: the Echo counts *grietas*, cracks).
- **music.rpy (“Slumber”)**: → “Duermevela” (half-sleep), for the sleeping puppet.
- **music.rpy (“Marginalia Dawn”)**: → “Notas al margen, al alba” (TITLES.md’s “Notas al margen” plus a rhyme-like echo).
- **music.rpy (“The Old Dawn”)**: → “El alba antigua”, the Doctor’s own words in his act3 note (review).
- **screens.rpy (preview line)**: “The ink remembers what the hand forgets.” → «La tinta recuerda lo que la mano olvida».
- **screens.rpy (tagline)**: “Thirty days. Thirty pages.” → “Treinta días. Treinta páginas.”
- **credits.rpy**: “Produced for a single reader” → “Hecho para un único par de ojos” (“made for one pair of eyes”): keeps the dedication without guessing the reader’s gender.
- **credits.rpy**: “Thanks for playing.” → “Gracias por leer.” — the game is a book.

## Voice, terms and other choices
- Name boxes follow the glossary: Trotamundos, Scaramouche, Nahida, Dottore, Nota al margen, Línea nueva, Nota, Tighnari, Cyno, Yae Miko, Ei, Escher, La Marioneta, El Niño, Niwa, Katsuragi, Obrero, Obrero 2, Estudiante. Default heroine name “Quill” → Plumilla.
- Matched the scene translators: Hat Guy → Chico del Sombrero (act1), Warm Table → La mesa tibia (Act II title), furnace → horno (act2: “al corazón del horno”), so the CG is “La Marioneta en el horno” and the achievement “Al corazón del horno”; the case → caja (review decision, matching act2’s “un corazón en una caja” and the Act III title «La segunda caja»), so “La caja negra” and ending F “La caja de la Gnosis”; Dottore’s fee → precio módico (endings).
- Ending tones mirror the English mix of adjectives and genre nouns (Cálido, Agridulce, Dorado, Terror, Tragedia, Existencial, Abierto, Frío, Violento, Quietud). Adjectives are masculine, agreeing with an implied *final*.
- Stat cues read as narration in tú: “El Trotamundos está dispuesto a escucharte”, “El Eco te deja acercarte”, “La página se asienta bajo tu mano”, “Se suelta una costura de la página”.
- Page counter: “[pages_left] PAGES LEFT” → “QUEDAN [pages_left] PÁGINAS”; “LAST PAGE” → “ÚLTIMA PÁGINA”.
- config.name and the credits logotype stay “Twice-Told Tale” / “TWICE-TOLD TALE” (the logo is hard-coded in English on the main menu and splash). The about text (options.rpy) is fully translated with the English title on its first line.
- Menus: Comenzar, Páginas reunidas, Galería, Sala de música, Cargar, Opciones, Créditos, Acerca de, Ayuda, Salir, Menú principal, Terminar repetición. Quick menu: Atrás, Historial, Saltar, Auto, Guardar, Guardar R., Cargar R., Opciones (the abbreviations Ren'Py’s own Spanish uses).
- Save-page tabs “A” / “Q” → “A” / “R” (review: one letter like the English tabs, R for rápido; the page heading spells them out).
- Save timestamps: “%A, %d de %B de %Y, %H:%M”. Month names are lowercase (enero…), as Spanish spells them mid-date; weekdays are capitalised because they open the line.
- Preferences: “Accessibility Options” → “Menú de accesibilidad” (it opens Ren'Py’s accessibility menu; “Opciones de accesibilidad” overflows the 225 px column). The other check-box labels were measured to fit.
- Help screen: keyboard keys use Latin American keycap names (Re Pág, Av Pág, Esc, Espacio, Flechas); gamepad → Control, D-pad → Cruceta. “Mouse” → “Mouse” (review: the everyday Latin American word; the checker gets an exception).
- The confirm prompt’s buttons → “Sí” / “No” (review: the questions are yes/no questions; the checker gets an exception).
- common.rpy (Ren'Py’s own text): written fresh in neutral Latin American UI Spanish, using the terms players know from Ren'Py games (Guardado rápido, Voz automática, Saltar, Retroceder). Ren'Py’s bundled Spanish was used only as a reference: it mixes Spain forms (ordenador, pulsa, mando, añadir) and has typos and dropped {#weekday}/{#month} tags, so those are not carried over. Always tú, computadora, presiona, control, agregar, video.
- Quotes inside UI text use « » (e.g. Self-voicing’s «[renpy.display.tts.last]»).

## Terms not in the glossary
- ending / ENDING → final / FINAL; ACT → ACTO
- Pages Collected → Páginas reunidas; Gallery → Galería; Music Room → Sala de música
- Hat Guy → Chico del Sombrero (from act1 notes); Reprise → (reprise)
- Warm Table → La mesa tibia; The Table → La mesa
- Page-Walk (music) → Paseo entre páginas
- Clean Instruments → Instrumental estéril
- The Doctor's Hour → La hora del Doctor (act4’s title; the music track takes it from that file)
- gold feather → pluma dorada (lowercase; la Pluma stays the Pen)
- the black case / the Gnosis box → la caja negra / la caja de la Gnosis
- furnace → horno
- fee (Dottore’s) → precio (módico)
- the hat → el sombrero
- Raiden & Yae (CG) → Raiden y Yae
- Achievements: La primera página · Una voz en el margen · Lo que el fuego guardó · Té para dos · Una interrupción amable · Un tazón aún tibio · La puerta en el margen · Mientras el mundo duerme · Quienes velan · Una pluma junto al pecho · Aceros al compás · Al corazón del horno · Una promesa en tinta · Una casa junto al mar · Promesa de meñique · La forma de una ausencia · Para la Archivista · La respuesta violeta · Tras el cristal · Dos manos abiertas · El Eco baja la cabeza · Una oferta muy conveniente · Un nombre elegido en libertad · Ya no es un eco · Una historia, reescrita · La página que guardamos · Lo que queda en blanco · El Folio enmudece · Una puerta que sigue cerrada
