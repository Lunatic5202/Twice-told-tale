# Japanese: lead editor's review

594 translated lines changed across 8 files (act2 210, act3 182, endings 110, act4 57, act1 24, gallery 4, music 4, prologue 3). Most of these are mechanical punctuation and spelling fixes; about 60 are wording rewrites. `check_tl.py` reports 0 problems, and no `old` string is duplicated in the language.

## Cross-file decisions

- **Punctuation (act1 convention, now in every act):** spoken lines and narration have no 「」 and end with 。/？/！/……/――. Acts 2 and 3 had dropped the final 。 on about 540 lines; it has been added. Exceptions without 。: title cards (終幕：…, the cover line, the leaked heading). Menu choices that are speech go in 「」 with no closing 。. Action choices have no final 。 (four act1 choices lost theirs). Menu captions (act1 only) keep 。, because they read as narration. Quotes inside a line use 『』: this fixed the rule quote in the prologue, “僕たちの” and “以前” in act3, and the act titles in closing narration. After ！/？ inside a line, a full-width space follows.
- **Spelling of common words:** わかる in kana everywhere. The 五分/十分 counters are untouched. ふたり／ひとり are in kana for people (二人分, 二人目, お一人, ただ一人 kept). あいだ in kana.
- **Act 3 title:** 二つ目の箱. Act2's closing narration now reads 第三幕『二つ目の箱』. In act3, “the case” is now 箱 (was ケース), so the object visibly is “the second box” (Niwa's heart in a box being the first). This matches ending F 「箱の中を覗く」 and the CG 黒い箱.
- **Hat Guy:** 笠っち everywhere (music: 笠っち / 笠っち（リプライズ）). Hat is 笠 everywhere (gallery B summary fixed).
- **Ending names:** gallery.rpy is unchanged as the source of truth. End cards now read 終幕：神の心の箱 / 終幕：焼け落ちたページ / 終幕：白紙. “Her Name” (ending A): you write the Wanderer's name, so 彼女が記した名 (“the name she wrote”) is the right reading and stays.
- **Fee:** 代価 (Dottore: 「代価はほんのわずか――ページ一枚で結構です。」, matching the gallery summary).
- **Rule of Three:** act3's closing narration now repeats Nahida's act2 twist: 『三度目の正直』なんて言うけれど、物語が変わるのは四つ目だ。 (The act2 line ends …四つ目なのよ.)
- **Tea words:** acts 1–3 use カップ and やかん. Act4/endings used 湯呑み and 急須; they now use カップ and ティーポット. 茶 is used by the Wanderer and the Echo; お茶 by the heroine, narration, the Margin Note and the UI. The act1 caption became お茶.
- **Wanderer's “I know.”** = わかってる in every act. Act1's three 知ってる were changed. **“Sorry.”** = ……すまない. Act4's apology now uses it too (「……すまない。」 / 「あそこに君を置き去りにした。……すまない。」), so he finally says the exact word the Echo said he feared (『すまない』).
- **Pronouns and address:** checked across all acts. The heroine uses 私, and あなた with both men (never 君). Echo and Wanderer use 僕/君; お前 only in anger or contempt (the prologue, at Dottore). Each calls the other こいつ/あいつ. Dottore uses ですます and calls the heroine 司書さん; his ending-shared-beat line became ありえません. In Burned Pages, the Echo's “I believed her.” → 「……信じてたんだ。羽ペンのことを。」 (was あいつ).
- **Yae Miko:** appears only in act2. Her voice there (no first person, 〜わ/〜よ/〜ね) is consistent; nothing to change.
- **“stayed” = 『とどまった』:** quoted once (act1). The gallery A summary now uses the same word in kana: インクは、消えずにとどまった。
- **Forge schools:** official JP names of the 雷電五箇伝 lineages: 経津伝, 百目伝, 千手伝 (sources: Pixiv encyclopedia 雷電五箇伝; closedalpha.com Inazuma history article).
- **Music room:** Page Walk → ページ渡り (act2 term). Sword Dance → 剣舞, same as the CG.

## Notable rewrites
- act1 1.5 “not meeting her eyes” → （こちらと目を合わせずに）, matching the act's other stage directions.
- act1 1.5B choice → 放浪者に、一ページだけ開いてと頼む（一番つらいページでなくていい）.
- act2 2.4 “I’m trying not to make this about me.” → 私の気持ちの話にしたくないだけ。
- act2 interlude “No. I want to see it…” → ……見たいさ。ただ、…『じゃあひとりで行ってこい』のお墨付きにされたくないだけだ。
- act2 2.6 “That sounds like praise.” → それ、褒め言葉に聞こえるけど。 (so 「褒めてたんだ。……たぶん。」 answers it)
- act2 2.7 Niwa's shout → おい、傾奇者！ (the かぶきもの reading is given once, the first time the word appears).
- act2 2.16 “That’s a child’s thing.” → 子どものすることだ。; 2.17 “You drank all of it.” → 全部飲んだな。
- act4 the schools line, the apology lines, the teapot choice.
- endings: the A cover line in 『』; Dottore's ありえません; the fee line; the Echo's 羽ペンのことを.

## Key terms (final)

| English | 日本語 |
|---|---|
| Prologue · Marginalia | 序章 · 余白の書き込み |
| Act 1: Two at the Same Table | 同じ卓のふたり |
| Act 2: The Warm Table | 温かな食卓 |
| Act 3: The Second Box | 二つ目の箱 |
| Act 4: The Doctor's Hour (act3 narration: “The Fourth Page”) | 博士の刻 (narration: 第四幕『四ページ目』) |
| A Her Name · Warm | 彼女が記した名 · 温もり |
| B The Lamp-Keeper · Bittersweet | 灯守り · ほろ苦さ |
| C The Passenger · Golden | 相乗り · 黄金 |
| F The Gnosis Box · Horror | 神の心の箱 · 戦慄 |
| G Burned Pages · Tragedy | 焼け落ちたページ · 悲劇 |
| H Blank Page · Existential | 白紙 · 虚無 |
| N Margins · Open | 余白 · 未完 |
| 1 The Archivist's Fee · Cold | 司書の代価 · 冷徹 |
| 2 Burn It Down · Violent | すべて灰に · 苛烈 |
| 3 The Quiet Page · Still | 沈黙のページ · 凪 |
| END CARD: | 終幕： |
| Quill | 羽ペン |
| Hat Guy / hat | 笠っち / 笠 |
| stayed (the written word) | 『とどまった』 |
| I know (Wanderer) / Sorry | わかってる / ……すまない |
| The Rule of Three … fourth | 『三度目の正直』なんて言うけれど、物語が変わるのは四つ目 |
| fee | 代価 |
| the case / box | 箱 |
| Page-Walk | ページ渡り |
| Kabu / Kabukimono | かぶ / 傾奇者（かぶきもの） |
| tea / cup / teapot / kettle | 茶・お茶 / カップ / ティーポット / やかん |
| Futsu / Hyakume / Senju | 経津伝 / 百目伝 / 千手伝 |
| Archivist (Dottore) | 司書さん |
| the old dawn | 古き夜明け |
| A door is not a home. | 『扉は、家ではない』 |

## Issues in the English source

The English inconsistencies once listed here were fixed in the English and in every language. See "Story fixes" in `localization/README.md`.

## Open questions for the creator
- 笠っち is the official Japanese nickname, so it is used for the music title too. Say if you'd prefer a plainer title for the track.
- Ending A 「彼女が記した名」: confirm that “Her Name” means the name she writes (not the heroine's own name).
- Tea vessels: カップ/ティーポット follow acts 1–3. If you picture the Wanderer's tea as Inazuman green tea, 湯呑み/急須 would need to change in every act.

## Restored story text (second pass)

185 lines added from the script comments, in the same voice as the rest of the narration. Adapted lines:

- **4.3**: “It was never a pen. It is the quill you mended page eleven with.” → “それは最初から、ペンなどではなかった。十一ページを繕った、あの羽ペンだ。” — the ペン / 羽ペン payoff is now shown to players.
- **1.7**: “The scribbler has a spine.” → “物書きにも度胸があったとはね。” — 度胸 for "spine".
- **1.7**: “So much for one more night.” → “一晩待った甲斐があったな。” — said as sarcasm: "worth the wait".
- **4.3**: “The street is empty. Then it isn’t.” → “通りには誰もいない。と思った次の瞬間、いた。” — the beat falls on the last word.
