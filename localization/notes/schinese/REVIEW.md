# 简体中文 review pass (lead editor)

Scope: every file in `game/tl/schinese/`, read in story order with the English beside it, then a second pass reading only the Chinese. 39 lines were changed in total (prologue 2, act1 7, act2 8, act3 10, act4 3, endings 4, gallery 3, music 2). The checker reports 0 problems, and no `old` string appears twice in the language.

## Cross-file decisions

- **Act III title**: 第二只匣子. Act 2's closing narration now reads “第三幕：第二只匣子。…”. 匣子 is used for the box/case everywhere, including the Echo's “a heart in a box” (act2, 装在匣子里), which sets up “the *second* box”.
- **Act IV title**: 博士的时刻, used for both the act4.rpy title and the Music Room track. 博士的时辰 is dropped: 时辰 reads as an old two-hour unit, and 时刻 also carries “his moment”.
- **Narration that names the next act** uses one format, “第N幕：标题。…”: act2 “第三幕：第二只匣子。” and act3 “第四幕：第四页。” (act3 no longer uses the《》brackets).
- **Ending titles**: the gallery is the source of truth. The END CARD lines in endings.rpy now match it: 匣中神之心, 焚毁的书页, 空白的一页. Blank Page was changed from 空白之页 to 空白的一页 in both files, so it parallels 静默的一页 (The Quiet Page).
- **Ending A “Her Name”** → 她写下的名字 (gallery title and the “结局 · …” CG title). In the ending the heroine writes the Wanderer's name in full on the last line, and the ink holds. The name is the one *she* wrote, so a bare 她的名字 would wrongly suggest the heroine's own name.
- **Rule of Three**: Nahida's act2 line and the act3 closing narration now use the identical line “事不过三——到了第四次，总有什么会变。”
- **Both can be true**: one phrase family. Act2 (mc) and act3 (Echo) both say “两样都可以是真的。”; the act4 choice says “两样都是真的。”, and the Echo echoes it with “两样都是。”
- **Answer back**: Dottore's act3 line now says “你想让我别再回嘴”, so Nahida's shared-beat line “却从没想过，别人也会开口回嘴” pays it off.
- **Sorry**: the Wanderer's apology is 对不起 everywhere (act3, act4 ×2), and so is the heroine's in the bad endings. One exception: the Echo's reflexive social “...No. Sorry.” to Tighnari in act1 stays 抱歉. It is not the loaded apology, and act3's “从来没有人对我说过（对不起）” is about receiving one, not giving one.
- **stayed / 留下**: “留下” in act1 matches the prologue's “只会留下一个名字”. Act4's “Stay, though.” → “……但你留下。” and the Quiet Page's “留下来陪着我们” keep the motif.
- **Dottore** uses 你 everywhere, and 诸位 only for the 4.3 group greeting. Escher (his alias in Tatarasuna) keeps 您 to Niwa. That is his false-courtesy mask, as the voice guide allows, and it is deliberate.
- **Echo's “Hm.”** → 呵 everywhere (prologue, act1, act2).
- **Hat Guy** 帽子哥 appears only in act1 (Tighnari) and in the music titles. **Kabu** 阿倾 appears only in act2. **The Pavilion** 借景之馆 (act1). Miko's “a pavilion no one visits” (act2) is now “一座无人问津的馆”, which echoes it without forcing the proper name into her mouth.
- **Forging schools** 经津 / 百目 / 千手 are verified against the official 雷电五传 names (天目、一心、经津、千手、百目, per the Bilibili Genshin wiki) and kept.
- **Warm Table** music track → 餐桌尚温 / 餐桌尚温（再现）, matching the Act II title.

## Notable rewrites

- act1: the Echo's “Stay with me. As if I were a stray.” → “‘陪着’我？说得好像我是只没人要的流浪猫。” It now visibly quotes her choice “我会陪着他”.
- act1: the beak joke is tightened to “在某些教授眼里，学生个个都是鸭子——死鸭子嘴硬。”
- act1: Cyno's “‘复杂’是个好开头” now quotes her choice. Nahida's “它本来就不是用来装下…” replaces a book that “didn't intend” anything. Montage: the Echo is now named outright, because the old 他 was ambiguous between the two.
- act2: Miko “不毁掉他——这不过是整个决定里最容易的一半。然后呢？”. The Echo's “‘抱’……是啊。” quotes the choice word. Pinky: “拉钩？那是小孩子才玩的。”
- act3: the “unless you ask” set-up and payoff are aligned (“你不发话，我绝不替你开口” / “我不发话，你就不替我开口” / “所以我现在是在请你：退后”). Also changed: “一个只属于我的日子”, “回到我体内”, “我不后悔”, Dottore's “在我们谈完之前，我会替你好好保管”, and the parcel line “像寄宴会请柬似的寄上门来了”.
- act4: the Echo's “Well.” is no longer a stock 哼 (the voice guide asks for 哼 sparingly): “……也罢。那一段，是记载写错了。”
- endings: “（浅浅一笑）向来是你话多。”

## Key terms (final)

| English | 简体中文 |
|---|---|
| Act I · Two at the Same Table | 第一幕 · 两人同桌 |
| Act II · The Warm Table | 第二幕 · 餐桌尚温 |
| Act III · The Second Box | 第三幕 · 第二只匣子 |
| Act IV · The Doctor's Hour | 第四幕 · 博士的时刻 |
| (act3 narration) The Fourth Page | 第四页 |
| A · Her Name | 她写下的名字 |
| B · The Lamp-Keeper | 守灯人 |
| C · The Passenger | 同舟人 |
| F · The Gnosis Box | 匣中神之心 |
| G · Burned Pages | 焚毁的书页 |
| H · Blank Page | 空白的一页 |
| N · Margins | 页边 |
| 1 · The Archivist's Fee | 档案员的代价 |
| 2 · Burn It Down | 付之一炬 |
| 3 · The Quiet Page | 静默的一页 |
| END CARD: | 结局： |
| Quill / scribbler | 羽笔 / 写字的 |
| Hat Guy | 帽子哥 |
| Kabu / Kabukimono | 阿倾 / 倾奇者 |
| The Pavilion | 借景之馆 |
| stayed (her word) | 留下 |
| Sorry (Wanderer) | 对不起 |
| Rule of Three line | 事不过三——到了第四次，总有什么会变。 |
| Both can be true / Both are true | 两样都可以是真的 / 两样都是真的 |
| the case / box | 匣子 (black case 黑色小匣) |
| Page-Walk | 入页 |
| pinky promise / promise | 拉钩 / 约定、诺言 |
| Futsu / Hyakume / Senju | 经津 / 百目 / 千手 |
| draft / original | 草稿 / 原版 |
| Dottore's address | 你 (group: 诸位); Escher to Niwa: 您 |

## Issues in the English source

The English inconsistencies once listed here were fixed in the English and in every language. See "Story fixes" in `localization/README.md`.

## Open questions for the creator

- Music “Page Walk” is kept as the poetic 页间漫步. The in-story term is 入页. Should it be 入页 for strict consistency?
- Ending C “The Passenger” → 同舟人 (the two share one body). 同行者 is the plainer alternative.

## Restored story text (second pass)

185 lines added from the script comments, in the same voice as the rest of the narration. Adapted lines:

- **4.3**: “It was never a pen. It is the quill…” → “它从来就不是什么笔。它是你修补第十一页时用的那支羽笔。” — 笔 / 羽笔 payoff.
- **1.7**: “The scribbler has a spine.” → “写字的还挺有胆量。” — 胆量 for "spine".
- **1.7**: “So much for one more night.” → “这一晚等得可真值。” — said as sarcasm.
- **endings G**: “It is worse: recognition.” → “比愤怒更糟的：早知如此。” — "should have known" instead of 认出.
