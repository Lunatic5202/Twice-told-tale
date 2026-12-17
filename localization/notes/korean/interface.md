# Korean interface notes (UI, menus, gallery, achievements, credits, music)

Files: common.rpy, credits.rpy, definitions.rpy, endings_ui.rpy, gallery.rpy,
gui_effects.rpy, localization.rpy, logic.rpy, music.rpy, options.rpy,
screens.rpy, screens_extra.rpy, variables.rpy.

## Endings (gallery.rpy; the CG titles "Ending · …" match)

| Code | English title | 한국어 title | Tone | One-line summary |
|---|---|---|---|---|
| A | Her Name | 그녀가 쓴 이름 | 온기 | 방랑자의 이름을 적었다. 잉크는 끝내 지워지지 않았다. |
| B | The Lamp-Keeper | 등불지기 | 달콤씁쓸 | 잔향의 진짜 이름을 적었다. 모자는 새 주인을 찾았다. |
| C | The Passenger | 길동무 | 금빛 | 펜을 내려놓았다. 마지막 페이지는 두 사람이 함께 썼다. |
| F | The Gnosis Box | 신의 마음이 든 상자 | 공포 | 그저 안에 무엇이 들었는지 알고 싶었을 뿐이다. |
| G | Burned Pages | 불탄 페이지 | 비극 | 문으로 손을 뻗었다. 남은 페이지는 두 사람에게 맡겨 둔 채. |
| H | Blank Page | 빈 페이지 | 실존적 불안 | 아무것도 쓰이지 않았다. 페이지만이 남았다. |
| N | Margins | 여백 | 열린 결말 | 잔향이 제 필체로 끝을 맺었다. |
| 1 | The Archivist's Fee | 기록관의 대가 | 냉기 | 박사는 아주 작은 대가를 챙겼다. 페이지 한 장. |
| 2 | Burn It Down | 전부 태워 버려 | 격렬 | 폴리오를 찢어발겼다. 종이가 비명을 질렀다. |
| 3 | The Quiet Page | 고요한 페이지 | 정적 | 잔향은 문 앞에서 기다렸다. 끝내 오지 않을 사람을. |

Scene translators: the END CARD lines in endings.rpy ("THE GNOSIS BOX",
"BURNED PAGES", "BLANK PAGE") should match these titles.

## Jokes, wordplay and adapted lines
(Line numbers are in game/tl/korean/.)
- **gallery.rpy:7**: EN “Her Name” → “그녀가 쓴 이름” — read as “the name she wrote” (the summary line confirms it); a bare 그녀의 이름 would read as the heroine’s own name.
- **gallery.rpy:31**: EN “The Passenger” → “길동무” — 동승자 sounds like a car form; 길동무 (fellow traveller) suits two selves sharing one body, and echoes 방랑자.
- **gallery.rpy:19**: EN “The Lamp-Keeper” → “등불지기” — coined on the model of 등대지기 (lighthouse keeper), a warm, old-fashioned title.
- **gallery.rpy:27**: EN “…and gave the hat away.” → “모자는 새 주인을 찾았다.” — the Wanderer hands the hat over in the scene, so “you gave” is reworded so it doesn’t contradict the scene.
- **gallery.rpy:123**: EN “You were not there.” → “끝내 오지 않을 사람을.” (“for someone who would never come”) — avoids a stiff 당신/너 and keeps the blow.
- **gallery.rpy:91**: EN “The Archivist’s Fee” → “기록관의 대가” — 수수료 sounds like a bank charge; 대가 (price paid) keeps the same ambiguity over who pays.
- **logic.rpy:267**: EN “ACT” → “― 막 ―” — a bare 막 above a roman numeral could be read as the adverb “just”; the dashes make it a caption (it reads as ‘막 / II’, like 제2막).
- **logic.rpy:59**: EN “Tea for Two” → “찻잔 둘” — the song-title nod doesn’t carry, so it’s a plain, still image instead; desc “침묵에도 말동무가 생긴다” keeps the “company” idea.
- **logic.rpy:163**: EN “For the Archivist” → “기록관에게” — written like the address on a parcel, since the black case is delivered to her.
- **logic.rpy:195**: EN “The Echo Bows” / “Even an echo can choose…” → “고개 숙인 잔향” / “잔향조차도…” — 잔향 is both his name and the common word for a lingering sound, so the echo pun survives.
- **logic.rpy:79**: EN “Care can arrive without asking to be named.” → “보살핌은 생색내지 않고도 찾아온다.” — “asking to be named” = asking for credit, so 생색 (showing off a kindness).
- **logic.rpy:27**: EN “A seam in the page comes loose.” → “페이지의 꿰맨 자리가 한 땀 풀린다.” — sewing words (꿰매다, 한 땀) to tie in with 기우다/mend.
- **music.rpy:13**: EN “Double Trouble” → “골칫거리 곱하기 둘” — “trouble times two”, keeps the playful rhyme feel.
- **music.rpy:16**: EN “Hat Guy” → “모자 양반” — Tighnari’s nickname for him, matched to act1 in review.
- **music.rpy:94**: EN “Three Hundred And Eleven” → “삼백열하나” — the native-number reading, as someone counting ceiling cracks would say it.
- **music.rpy:49**: EN “Six Days” → “엿새”; “What He Built From Nothing” → “빈손으로 일궈 낸 것” (avoids 그/無 calque).
- **music.rpy:31**: EN “Clean Instruments” → “소독된 도구들” — “sterilised instruments”, for Dottore’s clinical theme.
- **screens.rpy:235**: EN “The ink remembers what the hand forgets.” → “손이 잊은 것을 잉크는 기억한다.” — the order is swapped so the line ends on 기억한다.
- **screens.rpy:87**: EN “Thirty days. Thirty pages.” → “서른 날, 서른 장의 페이지.” — native numbers for rhythm.
- **credits.rpy:23**: EN “Produced for a single reader” → “단 한 사람의 독자를 위해 만든 이” — written as a role heading so the name under it (Lunatic) reads as the maker, not the dedicatee.

## Voice, terms and other choices
- Stat cues (logic.rpy) are in the present-tense 해라체 of the narration: 방랑자가 귀를 기울여 준다 / 한 걸음 물러선다; 잔향이 곁을 조금 내어 준다 / 마음의 문을 걸어 잠근다; 손끝 아래에서 페이지가 잠잠해진다; 페이지가 그 자국을 새겨 둔다.
- Ending lines, achievements and CG titles use 해라체 and drop the subject (second-person narration).
- Ordinary UI uses standard 합니다체 / noun labels (저장, 불러오기, 환경 설정, 대사록, 스킵, 자동, 빠른 저장/빠른 불러오기, 제작진, 정보, 도움말, 종료).
- Name box for the Echo (definitions.rpy “Scaramouche”) is 스카라무슈 per the glossary; all other names follow the glossary exactly.
- “Quill” default name → 깃펜.
- config.name, the logo and the credits logotype stay “Twice-Told Tale” / “TWICE-TOLD TALE”; gui.about is fully translated with “Twice-Told Tale” kept as the first line.
- Genshin Impact → 원신 (official Korean title).
- Save time format: “%Y년 %B %d일 %A, %H:%M” (%B/%A use the Korean month/weekday entries in common.rpy). common.rpy “%b %d, %H:%M” → “%b %d일 %H:%M”.
- Save page buttons “A”/“Q” → 자동/빠른 (the checker doesn’t allow the bare letters).
- Key names: Enter 키, 스페이스 바, 방향키, Esc 키, Ctrl 키, Tab 키, Page Up 키, Page Down 키 (Korean keyboards print the English labels).
- common.rpy: kept Ren’Py’s official Korean except these fixes: “mute music” (was 배경음악 크기, now 배경음악 끄기), “Self-Voicing Volume Drop” (was 음소거, now 대사 읽기 시 음량 낮추기), “An error is being simulated.”, the update “digest” message (체크섬), “Image [index] of [count] locked.”, and a missing full stop on “This program is up to date.”
- Music titles that are also act titles: “Warm Table” → 따뜻한 식탁, “The Doctor’s Hour” → 박사의 시간. Scene translators should use the same wording for the Act II / Act IV cards if they can.

## Terms not in the glossary
- Pages Collected → 모은 페이지; Gallery → 갤러리; Music Room → 음악 감상실
- [pages_left] PAGES LEFT → 남은 페이지 [pages_left]장
- ENDING [code] → 엔딩 [code]
- Marginalia (track) → 여백의 메모 (matches TITLES.md)
- the Gold Feather → 금빛 깃털; the Black Case → 검은 상자; the Glass Cell → 유리 감옥; Sword Dance → 검무
- Hat Guy → 모자 양반
- Page Walk (track) → 페이지 걷기 (matches act2); The Old Dawn → 옛 새벽 (matches Dottore’s note in act3); A Smaller Promise → 더 작은 약속 (matches “더 작은 약속을 할게” in act2) — review pass
- Lamp-Keeper → 등불지기; Passenger → 길동무
- reprise → (리프라이즈)
