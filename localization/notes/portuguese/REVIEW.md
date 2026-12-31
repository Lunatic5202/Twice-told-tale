# Português (Brasil): final review

Lead-editor pass over every file in `game/tl/portuguese/`, read twice in story order (prologue → endings → interface), the first time beside the English. `check_tl.py` reports only the two intended exceptions below; `fit_latin.py` reports 0 lines too long; no `old` string is duplicated across the language.

## Cross-file decisions

| Point | Decision | Why |
|---|---|---|
| The Doctor's black case | **a caixa** everywhere (act3, act4 menu “Olhar dentro da caixa.”, ending F “Guarde a caixa, Peninha…”, CG “A Caixa Preta”, ending “A Caixa da Gnosis”). “estojo” removed. | Act 2 gives the first box: “Me deixou um coração numa caixa”. The Gnosis case is the second, so the act title “A Segunda Caixa” only pays off with one word. |
| “Sorry” | **desculpa** for the Wanderer in Act 3 (“Desculpa.”) and Act 4 (“Desculpa.” / “Desculpa por ter te deixado lá.”), and for the heroine's apologies in Burned Pages and the Quiet Page. | The Echo's fear in 3.6 (“Que ele diga “desculpa”.” / “Não sei o que fazer com um “desculpa”.”) now quotes the word the Wanderer actually says on Day 28. Nahida's “Sinto muito por isso” (2.13) and the Echo's “Desculpe” to Tighnari (1.2) are other people's politeness and stay. |
| Ending titles | Interface titles stand: O Guardião do Lume, Que Tudo Queime, A Página em Silêncio (full table below). | None is wrong, and they were measured against the ending card. No scene line names an ending; the act4/endings notes table now matches. |
| Menu choices | **Infinitive** for every action choice in every act (“Sentar ao lado dele…”, “Abrir às claras…”, “Ir sozinha…”). Spoken choices keep “ ”. 37 choices in act2 and act3 changed from você imperatives. | Prologue/Act 1/Act 4 already used it, it is the usual Brazilian game convention, and it avoids an imperative reading as an order to another character. |
| Nahida's title | “Sou a **Deusa** da Sabedoria” kept. | PT-BR Genshin pages on Nahida (Lorde Menor Kusanali / Buer) use “Deusa da Sabedoria”; the glossary's “Deus da Sabedoria” does not fit her. The term appears once in the game. |
| Gold feather / Pen / Quill | pluma dourada (Ei's feather) / a Pena (the Pen, always capitalised) / Peninha (the heroine). Act 3 “Quem vai empunhar a pena.” → “a Pena”; Dottore's “Pity.” “Pena.” → “Que lástima.” so “pena” never stands alone as a word that could be the Pen. Lowercase “ter pena” (to pity) is left in the Echo's idioms, where it cannot be misread. | Keeps the Act 4 payoff clear. |
| Rule of Three | Only appears in 2.17; tightened to “Reza a regra das três vezes: na quarta, alguma coisa muda.” | No other file repeats it. |
| Heroine ↔ Dottore | He says “a senhora” (act3, endings); she says “você” to him (act4 “Foi aqui que você disse…”). Checked consistent. | |
| Quotation marks | Top-level quotes inside dialogue are “ ”, never ‘ ’ (fixed 3 lines in act2). ‘ ’ only inside “ ” or around key names in Ren'Py's own messages. | Voice guide. |
| Dashes | Interruptions attach (“Eu—”); dashes mid-sentence are spaced (“ — ”). One menu choice fixed. | |
| Proper names | No article before character names in dialogue (“para Nahida”, “gente como Niwa”); 3 lines fixed. | Matches the rest of the text. |
| Interface | Save page buttons “A” / “R” (were “Aut” / “Ráp”, chosen only to please the checker); help tabs “Teclado / Mouse / Controle” (were “No teclado / No mouse / No controle”). | Correct word over checker-friendly word, per the review brief. |

## Glossary check against official PT-BR Genshin terms
- **Andarilho** (Wanderer): matches PT-BR usage.
- **Mensageiro** (Harbinger): matches PT-BR usage (“Mensageiros Fatui”). Does not appear in the game text.
- **Medula de Cristal** (crystal marrow): matches the official item name; used in act2.
- **Peninha**, **Fólio**: the story's own terms, not Genshin terms; nothing to verify.
- **Chapeludo** (Tighnari's “Hat Guy”): no official PT-BR form found; kept (act1, music room).
- **Deus da Sabedoria** in the glossary: the game uses “Deusa da Sabedoria” (see above).

## Notable rewrites
- act1 1.5B: “Não sei qual nome é meu para dar a você.” → “Não sei qual nome eu teria o direito de te dar.” (calque).
- act2 2.14: “Porque ele não conseguia falar.” → “…pronunciar.” (the boy could talk, he couldn't say the word).
- act2 interlude: “Um lampião” → “Uma lamparina” (the game's lamp everywhere else).
- act3 3.1: “Ótimo. Isso só exclui a Akademiya inteira.” → “Ah, claro. Só a Akademiya inteira.” (sarcasm lands faster).
- act3 3.3: Dottore's “Pena.” → “Que lástima.”; Nahida's “a pena” → “a Pena”.
- act3 3.2B menu: “além de desculpas” → “além de um pedido de desculpas”.
- act4 4.1: the Wanderer's two apologies → “Desculpa.”
- endings F/G/3: “estojo” → “caixa”; heroine's “Sinto muito.” → “Desculpa.”

## Key terms

| English | Português (Brasil) |
|---|---|
| Act I · Two at the Same Table | Dois à Mesma Mesa |
| Act II · The Warm Table | A Mesa Aquecida |
| Act III · The Second Box | A Segunda Caixa |
| Act IV · The Doctor's Hour | A Hora do Doutor |
| ACT / ENDING [code] | ATO / FINAL [code] |
| A · Her Name · Warm | O Nome Dela · Caloroso |
| B · The Lamp-Keeper · Bittersweet | O Guardião do Lume · Agridoce |
| C · The Passenger · Golden | O Passageiro · Dourado |
| F · The Gnosis Box · Horror | A Caixa da Gnosis · Terror |
| G · Burned Pages · Tragedy | Páginas Queimadas · Tragédia |
| H · Blank Page · Existential | Página em Branco · Existencial |
| N · Margins · Open | Margens · Em aberto |
| 1 · The Archivist's Fee · Cold | O Preço da Arquivista · Frio |
| 2 · Burn It Down · Violent | Que Tudo Queime · Violento |
| 3 · The Quiet Page · Still | A Página em Silêncio · Imóvel |
| Quill / the Pen / gold feather | Peninha / a Pena / pluma dourada |
| scribbler / Archivist | rabiscadora / Arquivista |
| the Doctor's case | a caixa (CG: A Caixa Preta) |
| “Stayed.” / One name will remain | “Ficou.” / Só um nome ficará |
| draft / original | rascunho / original |
| Sorry (Wanderer, Act 3–4) | Desculpa |
| I know. (Wanderer) / I'm aware. (Echo) | Eu sei. / Estou ciente. |
| Both are true / Both can be true | As duas coisas são verdade / podem ser verdade |
| Rule of Three | a regra das três vezes |
| Hat Guy | Chapeludo |
| Kabu | Kabu |
| Three hundred and eleven | Trezentas e onze |
| the archive door (the promise) | a porta do arquivo |
| the record (Dottore) | o acervo |
| God of Wisdom | Deusa da Sabedoria |

## Checker exceptions (correct word identical to English)
- `screens.rpy` `{#auto_page}A` → `A` (automático).
- `screens.rpy` `Mouse` → `Mouse`.

## Open questions for the creator
- Tighnari's “Hat Guy” → “Chapeludo”: no official PT-BR form found. Swap it if HoYoverse has one.
- The glossary lists “Deus da Sabedoria”; the game says “Deusa da Sabedoria”. Consider updating the glossary.
- Cyno's 1.2 pun (“Dois chapéus… e quem levou o chapéu fomos nós”) uses the football sense of “levar um chapéu”. It is groan-worthy as intended, but players who don't follow football may only get the hat half.

## Restored story text (second pass)

185 lines added from the script comments, in the same voice as the rest of the narration. Adapted lines:

- **4.3**: “It was never a pen. It is the quill…” → “Ela nunca foi uma pena qualquer. É a peninha com que você remendou a página onze.” — Pena / peninha payoff, "never just any pen".
- **1.7**: “The scribbler has a spine.” → “A rabiscadora tem coragem.” — plain "coragem".
- **1.7**: “So much for one more night.” → “Valeu muito a pena esperar mais uma noite.” — sarcasm, with a small pun on pena.
- **endings G**: “It is worse: recognition.” → “É pior: ele já esperava por isso.” — "reconhecimento" would read as gratitude.
