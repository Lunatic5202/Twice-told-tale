# Korean notes: Act 4 and Endings

Files: `game/tl/korean/scenes/act4.rpy`, `game/tl/korean/scenes/endings.rpy`

## Act title and endings (Korean)

| English | 한국어 |
|---|---|
| Act IV: The Doctor's Hour | 박사의 시간 |
| A · Her Name | 그녀가 쓴 이름 (final, gallery.rpy) |
| B · The Lamp-Keeper | 등불지기 |
| C · The Passenger | 길동무 (final, gallery.rpy) |
| F · The Gnosis Box | 신의 마음이 든 상자 (end card changed to match gallery.rpy) |
| G · Burned Pages | 불탄 페이지 (used on the end card) |
| H · Blank Page | 빈 페이지 (used on the end card) |
| N · Margins | 여백 |
| 1 · The Archivist's Fee | 기록관의 대가 (Dottore's "fee" line uses 대가 to match) |
| 2 · Burn It Down | 전부 태워 버려 (final, gallery.rpy) |
| 3 · The Quiet Page | 고요한 페이지 |
| Folio cover "A Tale Told Once, and Well." | 단 한 번, 제대로 들려준 이야기. |

## Jokes, wordplay and adapted lines
- **act4.rpy (4.1, “I owe you an explanation” / “You owe me more than that”)**: EN owe/owe → TL “너한테 해명할 빚이 있어.” / “빚이 그것뿐인 줄 알아?” — kept the debt echo by making the explanation a 빚.
- **act4.rpy (4.1, “Don’t start.”)**: → “그렇게 순순히 굴지 마.” — the Echo is snapping at the Wanderer’s meek “I know”; a literal “시작하지 마” makes no sense in Korean.
- **act4.rpy (4.1, “I turned up the wind…”)**: → “네 목소리가 안 들릴 때까지 바람을 키웠을 뿐이야.” — kept the Anemo image.
- **act4.rpy (4.1, “You’re a menace.”)**: → “정말 지독하다니까.” — affectionate exasperation in the Echo’s theatrical register.
- **act4.rpy (4.2, “I don’t want a kinder version of the story” / “true version”)**: → “듣기 좋게 고친 판본” / “진짜 판본” — 판본 (edition) keeps the archive/book metaphor; reused in the Gnosis Box ending “Which version?” → “어느 판본으로?”.
- **act4.rpy (4.2, “Idiot.”)**: → “멍청이.” — affectionate insult; it echoes the Archivist’s Fee ending’s “넌 멍청하지 않아.”
- **act4.rpy (4.4 menu, “Let him write himself.”)**: → “스스로를 써 내려가게 하자.” — keeps the writing pun (써 내려가다 = write on / live out his own story).
- **endings.rpy (shared beat, “answer only to you” / “answer back”)**: → “응답하도록” / “말대답을 할 줄은” — 응답 vs 말대답 (talking back) keeps the double meaning.
- **endings.rpy (Wanderer ending, “…It’s not sugary.”)**: → “……안 달아.” — short, dry; plays off the sugar-in-the-tea running gag from Act 1.
- **endings.rpy (Wanderer ending, “A Tale Told Once, and Well.”)**: → “단 한 번, 제대로 들려준 이야기.” — contrasts with the title “Twice-Told Tale” (두 번 들려준 이야기).
- **endings.rpy (Scaramouche ending, “your terrible conversation”)**: → “네 형편없는 말주변” — teasing about his poor talking skills.
- **endings.rpy (True ending, the boy’s story)**: the lines read from the page are written in fairy-tale 해라체 (“옛날에 한 소년이 있었다…”), and the Neutral ending’s first sentence uses the same pattern so the two endings mirror each other.
- **endings.rpy (Gnosis Box, “That’s how it starts.”)**: → “그렇게 시작되는 거야.” — a callback to the Wanderer’s “That’s how it starts.” over the tea in Act 1 (scene 1.3). Act 1 now uses the same wording (review pass).
- **endings.rpy (Blank Page, “who corrects the corrector?”)**: → “교정자가 틀렸다면, 그 교정자는 누가 교정합니까?” — the Korean version of “who watches the watchmen”, using proofreading words.
- **endings.rpy (Blank Page, Echo’s “He asks questions…”)**: “저자는 답이 제 것인 양…” — 저자 means “that man” and also “author”, a small pun that fits Dottore writing in the book.
- **endings.rpy (Neutral, “complain tomorrow” / “improve it tomorrow”)**: → “불평은 내일 해.” / “고치는 건 내일 해.” — kept the parallel lines.

## Voice, terms and other choices
- Echo: theatrical 반말 (…군, …라, …다니까). Wanderer: plain, terse 반말. Heroine: 반말 with both, 해요체 with Nahida (4.3 and the True ending) and Dottore. Nahida: 반말 to everyone, including Dottore (with “당신”, as a god). Dottore: polite 하십시오체/해요체 mixed, coldly courteous.
- The Wanderer and the Echo call the heroine “그 애” in the third person (Burned Pages) and never “그녀”.
- Narration: 해라체 present tense, with “당신” only where needed (e.g. “당신의 글씨가 아니다”, the Gnosis Box end card).
- Stage directions in parentheses are translated as short adverbial phrases: (낮게), (조용히), (목이 메어), etc.
- “END CARD:” lines are on-screen narration, rendered as “엔딩 카드: …”. They look like leftover script notes; the creator may want to drop the prefix in every language.
- act4 menu “Hand the pen to the Doctor. Always available.” → “박사에게 펜을 넘긴다. 언제든 고를 수 있다.” — “Always available” looks like a design note shown to players; translated faithfully, but probably should be removed from the source.
- endings.rpy `n "Neutral and Bad Endings, and the Epilogue"` also looks like a leftover document heading shown at the end of Blank Page; translated as “중립 엔딩과 배드 엔딩, 그리고 에필로그”, but flagged.
- `n "TWICE-TOLD TALE"` (epilogue title card) is left in English as the game’s logo title (it is on the checker’s allow list, and credits.rpy/options.rpy keep it too).
- 4.3 title “The Archive Door” → “기록 보관소 문 앞”; 4.2 “The Roof of the Archive” → “기록 보관소 옥상”.

## Terms not in the glossary
- the schools (Raiden Gokaden) → 유파 ; Futsu → 후츠, Hyakume → 햐쿠메, Senju → 센주 (transliterated; the official Korean names could not be confirmed in review — HoYoverse’s Korean text may spell the last one 센쥬)
- the seal (the Echo’s seal / Dottore’s seal) → 인장
- the record (“returned to the record”) → 기록
- version (of the story) → 판본
- the case (holding the Gnosis) → 상자
- fee (Dottore’s “very small fee”) → 대가
- END CARD → 엔딩 카드
- the Shogun’s palace → 쇼군의 궁
- the margin line (the ghost note, speaker `margin`) and New Line (`newline_char`): glossary names are used by the name boxes; only their text is translated here
