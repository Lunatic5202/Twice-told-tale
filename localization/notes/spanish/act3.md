# Act 3 (spanish): translator notes

File: `game/tl/spanish/scenes/act3.rpy`: 198 dialogue entries + 35 strings (act title, scene titles, menu choices). All translated; `check_tl.py` and `fit_latin.py` report 0.

## Act title (for the shared table)

| Act | English | Español |
|---|---|---|
| III | The Second Box | La segunda caja |

The Doctor's black case is **la caja** everywhere in this act (narration, menus, “Nos dejó la caja”), so it ties to the act title. The act2 translator's “a heart in a box” and the endings translator's “The Gnosis Box” should also use **caja** so “la segunda caja” pays off.

## Jokes, wordplay and adapted lines
- **act3.rpy:14**: EN “That narrows it down in the Akademiya.” → TL “¿En la Akademiya? O sea, con nadie.” — a calque of “narrows it down” reads as sincere; the punchline (everyone there wears a white coat) is said outright.
- **act3.rpy:15**: EN “Try to keep up.” → TL “Trata de seguir el hilo.” — the idiom for following a conversation keeps the Echo's condescension.
- **act3.rpy:23**: EN “Don’t.” → TL “Ni se te ocurra.” — a bare “No” would be flat; the Wanderer's dry veto against the Echo's “Ábrela”.
- **act3.rpy:46/56/69**: EN “…and left me the ledger.” → TL “…y me dejó el libro de cuentas.” — kept the object; “cuentas” also hints at settling accounts. Dottore uses usted throughout; “Solo quiero conversar” is picked up again in 3.4 (“Dije que quería conversar”).
- **act3.rpy:63–64**: EN “That’s ours.” / “Don’t. Don’t make it ours now.” → TL “Es nuestro.” / “No. No me vengas ahora con «nuestro».” — quoting the word makes the bitterness land.
- **act3.rpy:76**: EN “The cleanest, most transparent trap in Sumeru.” → TL “La trampa más limpia y transparente de todo Sumeru.” — “transparente” keeps both senses (obvious / glass), which sets up the glass cell.
- **act3.rpy:77**: EN “That’s not a request.” → TL “No es una sugerencia.” — Cyno's deadpan; no pun in the English, none added.
- **act3.rpy:87**: EN “I’m not asking you.” → TL “No te pedí permiso.” — sharper and unambiguous.
- **act3.rpy:134**: EN “mailed me a piece of myself like a party invitation” → TL “me mandó por correo un pedazo de mí mismo, como quien manda una invitación a una fiesta” — image and venom kept.
- **act3.rpy:142–143**: EN “I didn't bury you because I thought you were a lie.” / “No. You buried me because I was true.” → TL “Si te enterré, no fue porque creyera que eras una mentira.” / “No. Me enterraste porque era verdad.” — recast to remove the ambiguity of the English negation, so the Echo's correction is clear.
- **act3.rpy:157**: EN “Begin. Such a hopeful word…” → TL “«Empezar». Qué palabra tan esperanzada…” — quotes the heroine's “empezar” from the line before.
- **act3.rpy:163**: EN “Keep saying that until we believe it.” → TL “Repítanlo hasta que nos lo creamos.” — ustedes, aimed at both of them.
- **act3.rpy:192–194**: EN “No.” / “You haven’t heard the offer.” / “I’ve met you.” / “That does tend to shorten negotiations.” → TL “Ni lo sueñes.” / “Ni siquiera ha oído la oferta.” / “Te conozco.” / “Sí, eso suele acortar las negociaciones.” — “Te conozco” has the same bite as “I've met you”; the Wanderer's tú against Dottore's usted underlines the contempt.
- **act3.rpy:197**: EN “Long enough to tell you to go to hell.” → TL “Lo suficiente para mandarte al infierno.” — answers Dottore's “¿Cuánto…?” directly; elegant, not crude.
- **act3.rpy:200**: EN “Integrated. Quiet.” → TL “Integrado. Callado.” — “callado” (silenced) foreshadows the Echo's “deje de contestarte”.
- **act3.rpy:201–205**: EN “You mean…” / “I mean…” / “He means to erase you.” / “I mean to restore…” → TL “Quieres decir…” / “Quiero decir…” / “Quiere borrarte.” / “Quiero restaurar la configuración original.” — the English plays on “mean”; Spanish keeps the chain with querer (quieres decir / quiero decir / quiere / quiero).
- **act3.rpy:207–208**: EN “Then you understand the offer.” / “I understand you want me to stop answering back.” → TL “Entonces entiende la oferta.” / “Entiendo que quieres que deje de contestarte.” — “entender” repeated so the comeback turns his word.
- **act3.rpy:234**: EN “I’d already printed the second page of the proposal.” → TL “Ya había impreso la segunda página de la propuesta.” — the bureaucratic joke works as written.
- **act3.rpy:240**: EN “keep my seat at the table. Small as it is.” → TL “conservar mi lugar en la mesa. Por pequeño que sea.” — keeps “mesa” for the callback to Act II's table.
- **act3.rpy:248**: EN “You’ve tried to smooth a hurt away before.” → TL “Ya intentaste borrar un dolor de un plumazo.” — callback to Act 1's Pen choice (“smooth the sound away”); “de un plumazo” (with one stroke of the pen) ties it to the Pluma.
- **act3.rpy:267–269**: EN “You said you wouldn't speak for me unless I asked.” / “I know. I'm asking you to stay back.” → TL “Dijiste que no hablarías por mí a menos que te lo pidiera.” / “Lo sé. Por eso ahora te lo pido yo: quédate atrás.” — “te lo pido yo” turns her condition back on her.
- **act3.rpy:281–282**: EN “He’ll hurt you if I don’t.” / “He’ll hurt all of us if you do.” → TL “Si no se lo doy, te hará daño.” / “Si se lo das, nos hará daño a todos.” — rebuilt as a mirrored pair.
- **act3.rpy:309**: EN “...Clever. Not enough. But clever.” → TL “…Ingenioso. Insuficiente. Pero ingenioso.” — three-beat rhythm kept.
- **act3.rpy:339**: EN “Oh. You can do that. You can do that.” → TL “Oh. Pueden hacer eso. Pueden hacer eso.” — kept the obsessive repetition.
- **act3.rpy:371–379**: EN running “I know.” / “You keep saying that.” / “I said don’t.” / “Sorry.” → TL “Lo sé.” (fixed for the Wanderer all act) / “No dejas de decir eso.” / “Te dije que no lo dijeras.” / “Lo siento.” — the Wanderer's first apology is the same «lo siento» the Echo dreads in the D branch and the one he repeats in Act 4 (changed from “Perdón” in review); the narration says “esas palabras”.
- **act3.rpy:403–404**: EN “That he’ll say “I’m sorry.”” / “I don’t know what to do with sorry. I’ve never been given one.” → TL “Que me diga «lo siento».” / “No sé qué hacer con un «lo siento». Nunca nadie me dio uno.”
- **act3.rpy:415**: EN “the broken glass has become a report, the report has become a rumor, and the rumor has become three different stories” → TL “el cristal roto ya es un informe; el informe, un rumor, y el rumor, tres historias distintas” — elided chain instead of three “se ha convertido”, which also keeps the line inside three lines.
- **act3.rpy:418–420**: EN “That is technically true.” / “It is also a lie.” / “Those are not mutually exclusive.” → TL “Técnicamente, es cierto.” / “También es mentira.” / “Una cosa no quita la otra.” — the everyday idiom is funnier deadpan than a calque of “mutuamente excluyentes”.
- **act3.rpy:424**: EN “suddenly remembered appointments elsewhere” → TL “recordaron de pronto que tenían compromisos en otra parte” — natural euphemism.
- **act3.rpy:444–445**: EN “I reserve the right to complain about the wording.” / “Granted.” → TL “Me reservo el derecho de quejarme de la redacción.” / “Concedido.” — mock-legal register.
- **act3.rpy:449–451**: EN “I know that.” … “...I am trying to know it.” → TL “Ya lo sé.” … “…Estoy tratando de saberlo de verdad.” — repeats “saber” so the turn lands.
- **act3.rpy:457–458**: EN “Bossy.” / “You noticed.” → TL “Mandona.” / “¿Hasta ahora lo notas?” — a teasing comeback that sounds natural in Spanish.
- **act3.rpy:480**: EN “Who gets to hold the pen.” → TL “Quién empuña la pluma.” — “pluma” is the same word as la Pluma, and “empuñar la pluma” also means being the author.
- **act3.rpy:482**: EN “I’m the God of Wisdom; I know that’s a lie that people mostly want to be told.” → TL “Soy la Diosa de la Sabiduría: sé que «esta es la correcta» es la mentira que la gente casi siempre quiere oír.” — names the lie, because a bare “eso” was unclear; “la Diosa de la Sabiduría” is Nahida's official Spanish title (review). The line before now reads “Uno de ellos, ninguno o los dos.” (subject, answering “Quién empuña la pluma”).
- **act3.rpy:166**: EN margin line ‘A door is not a home.’ → TL «Una puerta no es un hogar». — answers Nahida's “En una puerta” from 3.2.

## Voice, terms and other choices
- Dottore uses usted with everyone (the heroine, the Echo, the Wanderer, “ustedes” for the group); everyone answers him with tú, out of contempt.
- The Echo and the Wanderer use tú with each other and with her; the heroine uses ustedes for the two of them together.
- Cyno shouts “¡Plumilla!” where the English has “Quill!”.
- Menu choices use tú imperatives (Ábrela, Ve sola, Pregúntale…), matching the second-person narration. Spoken-line choices keep «».
- The Wanderer's bare “No.” lines are varied (Ni hablar / Yo no / Ni lo sueñes), because Spanish “No.” is identical to the English and reads flatter; each fits its moment.
- Stage directions in parentheses are translated: (en voz baja), (para sí), (con un hilo de voz)…
- “Day 30” → “Día 30” in the note, “el día 30” mid-sentence in menus.
- **Source issues for the creator:** the comment at act3.rpy:59 is cut off (“…four seconds. It is”); not player-facing. The scene 3.7 comment (act3.rpy:469) says “The Rooftop of the Annex” but the title card says “The Akademiya Rooftop”; I translated the title card.

## Terms not in the glossary
- the case / box (Dottore's black case, act title) → la caja (“La segunda caja”)
- courier → (narration only, not in player text)
- vial → el frasco; draught → la dosis (“Una sola dosis”, “la Gnosis y la dosis”)
- the slot (glass cell) → la ranura
- the release → “cómo abrir esto” (Cyno's line)
- containment field → campo de contención; power fluctuation → fluctuación de energía
- ledger → libro de cuentas
- Folio-mender → la remendadora del Folio
- the old dawn → el alba antigua (the music track “The Old Dawn” now matches)
- parapet → parapeto
- white coat → bata blanca
- Afternoon → Tarde; Late Afternoon → Tarde avanzada; Dusk → Crepúsculo (not in the addendum's list)
- The Annex (short form in titles) → El Anexo; the Akademiya Steps → escalinata de la Akademiya; the Akademiya Rooftop → la azotea de la Akademiya
- The Locked Room → El cuarto cerrado; The Echo Breaks the Glass → El Eco rompe el cristal
