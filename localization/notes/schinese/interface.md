# Simplified Chinese: interface and menu text

Files: common.rpy, credits.rpy, definitions.rpy, endings_ui.rpy, gallery.rpy, gui_effects.rpy, localization.rpy, logic.rpy, music.rpy, options.rpy, screens.rpy, screens_extra.rpy, variables.rpy (fonts.rpy has no strings).

## Endings (gallery.rpy; the ending card and the "Ending ·" CG titles use the same titles)

| Code | English title · tone | 简体中文 title · tone | One-line summary |
|---|---|---|---|
| A | Her Name · Warm | 她写下的名字 · 温暖 | 你写下了流浪者的名字，墨迹未散。 |
| B | The Lamp-Keeper · Bittersweet | 守灯人 · 苦甜参半 | 你写下了回响的真名，那顶帽子也换了主人。 |
| C | The Passenger · Golden | 同舟人 · 金色 | 你放下笔，让他们一起写完。 |
| F | The Gnosis Box · Horror | 匣中神之心 · 恐怖 | 你只是想知道，里面装着什么。 |
| G | Burned Pages · Tragedy | 焚毁的书页 · 悲剧 | 你推开了那扇门，留他们独自写完这一页。 |
| H | Blank Page · Existential | 空白的一页 · 虚无 | 什么也没有写下。那一页仍在。 |
| N | Margins · Open | 页边 · 未完 | 回响亲笔写完了它。 |
| 1 | The Archivist's Fee · Cold | 档案员的代价 · 冰冷 | 博士只收了一笔小小的费用：一页纸。 |
| 2 | Burn It Down · Violent | 付之一炬 · 暴烈 | 你撕开了书册。纸页在尖叫。 |
| 3 | The Quiet Page · Still | 静默的一页 · 寂静 | 回响在门口等着。你没有来。 |

Ending card header "ENDING [code]" → 结局 [code]. Act card word "ACT" → 幕 (one character standing above the roman numeral, read as "幕 / II").

## Jokes, wordplay and adapted lines
- **gallery.rpy (ending C)**: EN “The Passenger” → TL “同舟人”: a literal 乘客 reads like a bus ticket; 同舟 (“in the same boat”, from 同舟共济) carries the two of them sharing one body, one vessel.
- **gallery.rpy (ending 1)**: EN “The Archivist's Fee” → TL “档案员的代价”: 代价 is both the fee and the price paid; the summary keeps Dottore’s clinical “fee” as 费用.
- **gallery.rpy (ending 2)**: EN “Burn It Down” → TL “付之一炬” (idiom: put to the torch).
- **gallery.rpy (ending N)**: tone “Open” → 未完 (“unfinished”), to match “The page stays open”.
- **gallery.rpy (ending B line)**: “and gave the hat away” → 那顶帽子也换了主人 (“the hat changed owners”); in the scene the Wanderer hands it over, so the line avoids saying who gave it.
- **gallery.rpy (CG)**: “The Folio Goes Black” → 书册尽墨: “all ink”, which also echoes the idiom 全军尽墨 (total defeat).
- **gallery.rpy (CG)**: “Hooked Pinkies” → 拉钩 (the Chinese pinky-promise word); the matching achievement “A Little Finger Promise” → 小指之约, so the two don’t repeat.
- **gallery.rpy (CG)**: “Two Palms” → 掌心相贴 (palms pressed together, as in the scene); “The Bow” → 垂首 (the Echo’s bowed head), matching the achievement “The Echo Bows” → 回响垂首.
- **gallery.rpy (CG)**: “The Blank Dot” → 一点空白 (“a dot of blank” / “a little blankness”).
- **logic.rpy (achievement)**: “A Blank That Remains” → 留白: the painting term for deliberate empty space, which is exactly the Blank Page ending.
- **logic.rpy (achievement)**: “A Convenient Offer” → 划算的买卖 (“a good bargain”), ironic for Dottore’s deal.
- **logic.rpy (achievement)**: “Steel in Step” → 刀光合拍 (the blades keep time together).
- **logic.rpy (achievement)**: “A Gentle Interruption” → 温柔的打岔 (Nahida cutting in).
- **logic.rpy (achievement)**: “Tea for Two” → 两人份的茶 (the song title doesn’t carry; kept the cosy image).
- **logic.rpy (achievement)**: “Even an echo can choose…” → 即便只是回响…: the common noun and the name are the same word in Chinese, so the double meaning survives.
- **logic.rpy (stat cue)**: “The page keeps the mark.” → 书页记下了这一笔: 这一笔 is both “this pen stroke” and “this entry in the ledger”, which fits a Pen-reliance counter.
- **music.rpy**: “Double Trouble” → 麻烦成双, a twist on 好事成双 (“good things come in pairs”).
- **music.rpy**: “What We Can't Take Back” → 覆水难收 (spilled water can’t be gathered back).
- **music.rpy**: “Clean Instruments” → 无菌器械 (sterile lab instruments), to keep Dottore’s clinical chill; “Reprise” tracks use （再现）.
- **music.rpy**: “Mechanical Ears” → 机关之耳 (机关 = puppet mechanism, the Echo’s ears in Act 1).
- **music.rpy**: “A Smaller Promise” → 小小的约定 (the “smaller promise” the heroine offers in Scene 2.16).
- **screens.rpy**: preview text “The ink remembers what the hand forgets.” → 手会忘的，墨都记得。
- **screens.rpy**: tagline “Thirty days. Thirty pages.” → 三十天，三十页。

## Voice, terms and other choices
- Name boxes follow the glossary exactly: 流浪者, 散兵 (Scaramouche name box), 纳西妲, 多托雷, 页边批注, 新的一行, 字条, 提纳里, 赛诺, 八重神子, 影, 埃舍尔, 人偶, 少年, 丹羽, 桂木, 工人, 工人乙, 学生. Default heroine name “Quill” → 羽笔.
- Ending A “Her Name” → 她写下的名字 (review): in the ending the heroine writes the Wanderer’s name in full on the last line, so the title names the name she wrote.
- Stat cues are written as narration, not system text: 流浪者愿意听你说下去 / 流浪者退开了一步 / 回响让你靠近了些 / 回响把你关在了门外 / 书页在你掌下渐渐平复 / 书页的一道缝线松开了 / 书页记下了这一笔.
- Page counter “[pages_left] PAGES LEFT” → 还剩 [pages_left] 页 (余…页 could be misread as “more than N pages”).
- config.name and the credits logotype stay “Twice-Told Tale” / “TWICE-TOLD TALE” (Latin-only logo font). gui.about is fully translated with the English title on its first line.
- Menu: Pages Collected → 书页收藏, Gallery → 画廊, Music Room → 音乐鉴赏, Credits → 制作名单, Main Menu → 标题界面 (matches Ren'Py's own confirm prompt), quick menu Q.Save/Q.Load → 快存/快读.
- Help keys: Ctrl/Tab/Esc get 键 (Ctrl 键 …), Page Up/Down → PgUp 键 / PgDn 键.
- Save timestamp format → %Y年%B%d日 %A %H:%M (month and weekday names come from Ren'Py's Chinese tables).
- common.rpy: kept the existing official Ren'Py translations; translated the 112 entries still in English; fixed “Image [index] of [count] locked.” (the official text had the numbers swapped) and one 你/您 mix in the Sync text.

## Terms not in the glossary
- Hat Guy (Tighnari's nickname for the Wanderer; music track) → 帽子哥 (the usual fan nickname). Scene translators may want to match it in act1.
- The Doctor's Hour (music; also the Act IV title) → 博士的时刻 (adopted for the act title in review).
- Warm Table (music; Act II title is “The Warm Table”) → 餐桌尚温 (review: matches the Act II title).
- Marginalia (music) → 页边批注, per TITLES.md.
- Reprise → （再现）
- ending / ENDING → 结局; ACT → 幕
- the Gnosis Box → 匣中神之心; the black case → 黑色小匣
- Raiden & Yae (CG) → 雷电与八重
- tones: Warm 温暖, Bittersweet 苦甜参半, Golden 金色, Horror 恐怖, Tragedy 悲剧, Existential 虚无, Open 未完, Cold 冰冷, Violent 暴烈, Still 寂静
