# Korean review pass (lead editor)

The whole game was read in story order with the English beside the Korean (prologue → act1–4 → endings), then every interface file, then a second time in Korean only. `check_tl.py` reports 0 problems, and no `old` string appears twice within `game/tl/korean/`.

## Cross-file decisions
- **Hat Guy** = 모자 양반 everywhere. Tighnari coins it in act1. The music titles changed from 모자 쓴 녀석.
- **Ending names**: gallery.rpy is the source of truth. The END CARD in endings.rpy now reads 신의 마음이 든 상자 (it was 신의 마음 상자). 불탄 페이지 and 빈 페이지 already matched.
- **Ending A "Her Name"** = 그녀가 쓴 이름. In ending A the heroine writes the Wanderer's name, and nothing else in the scene names anyone, so "her" is the heroine and the title means the name she wrote. The gallery line (방랑자의 이름을 적었다) supports this.
- **Tone word H** "Existential" → 실존적 불안 (it was 실존). The label shows as "title · tone", and a bare 실존 ("existence") does not read as a mood. The source calls this ending's tone existential horror; 공포 alone is already ending F.
- **"That's how it starts."** = 그렇게 시작되는 거야, in both act1 (tea, 1.3) and the Gnosis Box ending.
- **Rule of Three**: Nahida (act2, 2.17) says “삼세번의 법칙이라는 게 있어. 세 번 되풀이된 일은 네 번째에 바뀐다.” Act 3's closing narration says “삼세번의 법칙에 따르면, 세 번 되풀이된 일은 네 번째에 바뀐다.” The rule clause is identical in both.
- **Act titles**: act2's closing line uses 3막: 두 번째 상자, which matches. The act3 teaser is 네 번째 페이지 and the Act IV card is 박사의 시간; this follows the English inconsistency, which is listed below.
- **Pavilion** = 정자 in act1 and act2. The game text never says "Shakkei", and I could not confirm the official Korean name, so it stays 정자.
- **Crystal marrow** = 수정 골수, the official Korean item name (it was 결정 골수).
- **Forging schools** 후츠 / 햐쿠메 / 센주: the official Korean names could not be confirmed, so these are kept and flagged below.
- **"If this is her doing"** (prologue): the English leaves "her" unnamed. It now reads “이게 그 여자 짓이라면 전해 둬. 조금도 감탄스럽지 않다고.” instead of naming Nahida (그 꼬마 신).
- **Menu style** (checked in every act): narrated actions use the plain -는다 form. Spoken choices are in quotes, at the heroine's level for the person addressed. Menu prompts are narration (해라체).
- **Heroine speech levels** (checked in every act): 해요체 with Nahida, Tighnari, Cyno and Dottore (당신 only in confrontation, act4); 반말 with the Echo and the Wanderer.
- **Dottore**: cold 하십시오체 with some 해요체, calls her 기록관, signs notes “―D.”, and calls the Echo 그쪽. The Blank Page lines were brought in line with this.
- **Narration** avoids 당신 where 이쪽 works (two lines changed). Ellipses are “……” everywhere (three stray “…” fixed).
- **Music titles** matched to scene wording: Page Walk 페이지 걷기, The Old Dawn 옛 새벽, A Smaller Promise 더 작은 약속.

## Notable rewrites
- prologue: “이게 그 여자 짓이라면 전해 둬. 조금도 감탄스럽지 않다고.”
- act1 1.1: “더 옛날 거지.” → “먼저 나왔을 뿐이지.” This sets up “그걸 원본이라고 하는 거다.” more cleanly.
- act1 1.3: “다들 그렇게 시작하지.” → “그렇게 시작되는 거야.”
- act1 montage: “둘 다 아니다.” → “실은 둘 다 아니다.”
- act3 3.6: the Wanderer's “We also saved her.” → “그래도 이 애는 구해 냈잖아.” (it was 이 녀석). The boys say 그 애/이 애 for her throughout.
- act3 3.6 menu C/D shortened to “…에게 30일째에 가장 듣기 두려운 말을 묻는다.”
- act4 4.1: “바람을 키웠을 뿐이야” → “네 목소리가 들리지 않을 때까지 바람 소리를 키웠어.” The “merely” softened a confession.
- act1 and act4 menus: three long choices trimmed.
- Blank Page: Dottore now says “참 흥미롭군요. … 말해 보십시오, 기록관.” and “그럼 그쪽 것입니까?”
- Quiet Page: “녀석은” → “그 녀석은”.

## Key terms (final)
| English | 한국어 |
|---|---|
| Act I: Two at the Same Table | 한 식탁의 두 사람 |
| Act II: The Warm Table | 따뜻한 식탁 |
| Act III: The Second Box | 두 번째 상자 |
| Act IV: The Doctor's Hour (teaser in act3: The Fourth Page) | 박사의 시간 (teaser: 네 번째 페이지) |
| A Her Name / B The Lamp-Keeper / C The Passenger | 그녀가 쓴 이름 / 등불지기 / 길동무 |
| F The Gnosis Box / G Burned Pages / H Blank Page / N Margins | 신의 마음이 든 상자 / 불탄 페이지 / 빈 페이지 / 여백 |
| 1 The Archivist's Fee / 2 Burn It Down / 3 The Quiet Page | 기록관의 대가 / 전부 태워 버려 / 고요한 페이지 |
| Tones: Warm, Bittersweet, Golden, Horror, Tragedy, Existential, Open, Cold, Violent, Still | 온기, 달콤씁쓸, 금빛, 공포, 비극, 실존적 불안, 열린 결말, 냉기, 격렬, 정적 |
| Quill / scribbler / Archivist | 깃펜 / 글쟁이 / 기록관 |
| Hat Guy | 모자 양반 |
| the draft / original | 초고 / 원본 |
| “stayed.” | 머물렀다 |
| That's how it starts. | 그렇게 시작되는 거야. |
| The Rule of Three says a thing changes on the fourth. | 삼세번의 법칙: 세 번 되풀이된 일은 네 번째에 바뀐다. |
| Page-Walk | 페이지 걷기 |
| the archive door | 기록 보관소 문 (앞) |
| The Pavilion / Tatarasuna / The Boy | 정자 / 타타라스나 / 소년 |
| crystal marrow | 수정 골수 |
| Futsu / Hyakume / Senju | 후츠 / 햐쿠메 / 센주 |
| version (of the story) | 판본 |
| the case / the seal | 상자 / 인장 |
| The Old Dawn | 옛 새벽 |
| forty paces | 마흔 걸음 |
| END CARD: | 엔딩 카드: |
| A Tale Told Once, and Well. | 단 한 번, 제대로 들려준 이야기. |

## Issues in the English source

The English inconsistencies once listed here were fixed in the English and in every language. See "Story fixes" in `localization/README.md`.

## Open questions for the creator
- Official Korean names of the Futsu / Hyakume / Senju schools could not be verified. The last may be 센쥬 in HoYoverse's Korean text.
- The official Korean name of the Shakkei Pavilion was not found. The game only says "The Pavilion", so 정자 is used.
- Prologue "her": is it meant to be Nahida, Ei, or left open? The Korean leaves it open (그 여자).

## Restored story text (second pass)

185 lines added from the script comments, in the same voice as the rest of the narration. Adapted lines:

- **4.3**: “It was never a pen. It is the quill…” → “그것은 애초에 펜이 아니었다. 11페이지를 기웠던, 그 깃펜이다.” — 펜 / 깃펜 payoff.
- **1.7**: “The scribbler has a spine.” → “글쟁이한테도 배짱이란 게 있었군.” — 배짱 for "spine".
- **1.7**: “So much for one more night.” → “하룻밤 더 기다린 보람이 있군.” — said as sarcasm.
- **endings G**: “It is worse: recognition.” → “더 나쁜 것이다. 이럴 줄 알았다는 얼굴.” — the literal noun (인식) says nothing here.
