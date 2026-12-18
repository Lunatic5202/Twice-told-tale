# Português (Brasil): interface and menu text

Files: common.rpy, credits.rpy, definitions.rpy, endings_ui.rpy, gallery.rpy, gui_effects.rpy, localization.rpy, logic.rpy, music.rpy, options.rpy, screens.rpy, screens_extra.rpy, variables.rpy. 582 entries: 569 translated, 13 kept as they are (character names that stay the same in Portuguese, the “Twice-Told Tale” / “TWICE-TOLD TALE” logotype as in every other language, “Ren'Py (renpy.org)”).

## Endings (gallery.rpy; the ending card and the “Final ·” CG titles use the same titles)

| Code | English title · tone | Português title · tone | One-line summary |
|---|---|---|---|
| A | Her Name · Warm | O Nome Dela · Caloroso | Você escreveu o nome do Andarilho, e a tinta resistiu. |
| B | The Lamp-Keeper · Bittersweet | O Guardião do Lume · Agridoce | Você escreveu o verdadeiro nome do Eco, e o chapéu trocou de mãos. |
| C | The Passenger · Golden | O Passageiro · Dourado | Você pousou a Pena e deixou que os dois escrevessem juntos. |
| F | The Gnosis Box · Horror | A Caixa da Gnosis · Terror | Você queria saber o que havia lá dentro. |
| G | Burned Pages · Tragedy | Páginas Queimadas · Tragédia | Você escolheu a porta e deixou os dois terminarem a página sem você. |
| H | Blank Page · Existential | Página em Branco · Existencial | Nada foi escrito. A página permanece. |
| N | Margins · Open | Margens · Em aberto | O Eco escreveu o final, com a própria letra. |
| 1 | The Archivist's Fee · Cold | O Preço da Arquivista · Frio | O Doutor cobrou uma taxa bem pequena: uma página. |
| 2 | Burn It Down · Violent | Que Tudo Queime · Violento | Você despedaçou o Fólio. O papel gritou. |
| 3 | The Quiet Page · Still | A Página em Silêncio · Imóvel | O Eco esperou à porta. Você não estava lá. |

Ending card header “ENDING [code]” → FINAL [code]. Act card word “ACT” → ATO.

## Jokes, wordplay and adapted lines
- **gallery.rpy (ending B)**: EN “The Lamp-Keeper” → TL “O Guardião do Lume”: lume (flame, lamplight) keeps the lamplighting image; “O Acendedor de Lampiões” (the Little Prince echo) and “O Guardião das Lâmpadas” both measure wider than the 920 px ending card at 62 px Cinzel and would wrap; “da Lâmpada” suggests Aladdin.
- **gallery.rpy (ending F tone)**: “Horror” → “Terror”, the genre word Brazilian players use (filme de terror).
- **gallery.rpy (ending G line)**: “You reached for the door and left them to finish the page” → “Você escolheu a porta e deixou os dois terminarem a página sem você”: the scene frames it as a choice and says “without you”; a literal “estendeu a mão para a porta” reads as a gesture, not a betrayal.
- **gallery.rpy (ending 1)**: “The Archivist's Fee” → “O Preço da Arquivista” (the price she pays); the summary keeps Dottore’s clinical “taxa”.
- **gallery.rpy (ending 2)**: “Burn It Down” → “Que Tudo Queime” (let it all burn), stronger than an imperative.
- **gallery.rpy (ending N)**: “The Echo finished it, in his own hand” → “O Eco escreveu o final, com a própria letra” (letra = handwriting).
- **gallery.rpy (CG)**: “Two Palms” → “Palma com Palma”: “Duas Palmas” reads as two claps in Portuguese.
- **gallery.rpy (CG)**: “Hooked Pinkies” → “Dedinhos Entrelaçados”; achievement “A Little Finger Promise” → “Promessa de Dedinho” (the Brazilian pinky-promise phrase), so the two don’t repeat.
- **gallery.rpy (CG)**: “The Black Case” → “A Caixa Preta”: matches act3’s “caixa” (act title “A Segunda Caixa”) and gets the black-box (flight recorder) overtone for free.
- **gallery.rpy (CG)**: “The Bow” → “A Reverência”; achievement “The Echo Bows” → “O Eco se Curva” (curvar-se = to bow and to yield).
- **logic.rpy (achievement)**: “Those Who Watch Over” → “Em Vigília” (Ei and Yae keeping vigil; avoids a gendered “Aquelas que…” headline).
- **logic.rpy (achievement)**: “Tea for Two” → “Chá para Dois”, the title the song is known by in Brazil.
- **logic.rpy (achievement)**: “Steel in Step” → “Aço em Compasso” (compasso = musical time, fits the sword dance).
- **logic.rpy (achievement)**: “A Blank That Remains” → “Um Branco que Fica”: “dar um branco” is when your mind goes blank, which is the Blank Page ending.
- **logic.rpy (achievement)**: “A familiar hand leaves words meant to be believed” → “Uma letra conhecida deixa palavras em que se pode acreditar” (Niwa’s note is true; “feitas para serem acreditadas” is translationese).
- **logic.rpy (achievement)**: “Even an echo can choose…” → “Até um eco pode escolher…”: name and common noun are the same word, so the double meaning survives.
- **logic.rpy (stat cue)**: “The Echo shuts you out” → “O Eco fecha a porta para você” (idiom).
- **music.rpy**: “Double Trouble” → “Encrenca em Dobro” (the usual Brazilian title formula).
- **music.rpy**: “Clean Instruments” → “Instrumentos Esterilizados”: lab instruments and musical instruments at once, colder than “limpos”.
- **music.rpy**: “What We Can't Take Back” → “O Que Não Tem Volta” (idiom: what can’t be undone).
- **music.rpy**: “What Was Written” → “O Que Estava Escrito”: also “what was fated” in Portuguese, fitting the Truth Page.
- **music.rpy**: “Three Hundred and Eleven” → “Trezentas e Onze”, feminine like the cracks (rachaduras) and as act2 has the Echo say it.
- **music.rpy**: “Page-Walk” → “Entre Páginas”; “Slumber” → “Sono Profundo”; “Quiet” → “Quietude”; “Marginalia” → “Notas de Margem” (TITLES); “Reprise” kept as “(Reprise)”, a normal word in Portuguese.
- **screens.rpy**: preview text “The ink remembers what the hand forgets.” → “A tinta lembra o que a mão esquece.”; tagline “Thirty days. Thirty pages.” → “Trinta dias. Trinta páginas.”
- **credits.rpy**: “Produced for a single reader” → “Escrito para uma única pessoa” (gender-free; “um único leitor” would assume the reader is male).
- **credits.rpy**: “Thanks for playing.” → “Agradecemos por jogar.” (“Obrigado/Obrigada” would give the author a gender).

## Voice, terms and other choices
- Name boxes follow the glossary: Andarilho, Scaramouche, Nahida, Dottore, Nota de margem, Linha nova, Bilhete, Tighnari, Cyno, Yae Miko, Ei, Escher, A Marionete, O Menino, Niwa, Katsuragi, Operário, Operário 2, Estudante. Default heroine name “Quill” → Peninha.
- Stat cues are narration in second person (você): O Andarilho se dispõe a ouvir você / se retrai; O Eco deixa você chegar mais perto / fecha a porta para você; A página se acalma sob a sua mão; Uma costura da página se solta; A página guarda a marca.
- Page counter: “RESTAM [pages_left] PÁGINAS” / “ÚLTIMA PÁGINA”.
- Menus: Começar, Páginas Reunidas (matches the gallery’s “páginas reunidas”), Galeria, Sala de Música, Carregar, Opções (also for the quick menu’s Prefs), Créditos, Encerrar Replay, Menu Principal, Sobre, Ajuda, Sair. Quick menu: Voltar, Histórico, Pular, Auto, Salvar, Salvar Rápido, Carregar Rápido, Opções (measured: fits easily at 14 px). Main-menu buttons use title case; settings labels use sentence case, as Brazilian software does.
- Save page buttons: auto “A” (automático), quick “R” (rápido): one letter, like the page numbers beside them (review; the checker gets an exception for “A”).
- Save timestamp: “%A, %d de %B de %Y, %H:%M” → “Sexta-feira, 18 de dezembro de 2026, 14:30”; weekdays capitalised (they open the line), months lower case as in Portuguese; short forms Seg/Ter/Qua/Qui/Sex/Sáb/Dom, jan…dez.
- Help tabs: “Teclado / Mouse / Controle”: Brazilian Portuguese says “mouse” (review; the checker gets an exception for “Mouse”).
- common.rpy: Ren'Py’s bundled Portuguese file is machine-translated and wrong in places (Thu → “Assim”, Sun → “Sol”, Mon → “Mês”, mixed European forms like “seguinte”), so I wrote all 273 entries anew in standard Brazilian UI wording (Salvar/Carregar, Tem certeza de que quer…, salvamento, área de transferência, captura de tela, controle for gamepad). Self-voicing → “narração automática” throughout; straight quotes in the self-voicing message became “ ” and ‘ ’.
- gui.about and the credits disclaimer are fully translated; the title stays “Twice-Told Tale”.
- Achievement titles were measured against the 385 px banner (20 px Cinzel): all fit on one line (“Um Nome Escolhido Livremente” is the longest at 379 px). Ending titles were measured against the 920 px card.

## Terms not in the glossary
- Hat Guy (music track) → Chapeludo (matches act1’s rendering of Tighnari’s nickname)
- Warm Table (music) → Mesa Aquecida (matches act2’s title “A Mesa Aquecida”); Reprise → (Reprise)
- The Old Dawn (music; Dottore’s “Day 30. The old dawn.”) → O Velho Amanhecer (matches act3)
- gold feather → pluma dourada (CG “A Pluma Dourada”, achievement “Uma Pluma Junto ao Peito”), never “pena”, to keep it apart from a Pena and Peninha (matches act2)
- the black case → a caixa preta (settled in review: “caixa” in every file)
- ending / ENDING → final / FINAL; ACT → ATO
- Marginalia (music) → Notas de Margem
- tones: Warm Caloroso, Bittersweet Agridoce, Golden Dourado, Horror Terror, Tragedy Tragédia, Existential Existencial, Open Em aberto, Cold Frio, Violent Violento, Still Imóvel
- self-voicing → narração automática; gamepad → controle; save slot → espaço; quick save → salvamento rápido
