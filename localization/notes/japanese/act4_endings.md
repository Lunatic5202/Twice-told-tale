# Japanese notes: Act 4 and Endings

Files: `game/tl/japanese/scenes/act4.rpy`, `game/tl/japanese/scenes/endings.rpy`

## Act and ending titles (Japanese)

| English | 日本語 |
|---|---|
| Act IV: The Doctor's Hour | 博士の刻 |
| SCENE 4.4 · The Last Page · The Choice | シーン4.4 · 最後のページ · 選択 |
| The Gnosis Box (end card) | 神の心の箱 |
| Burned Pages (end card) | 焼け落ちたページ |
| Blank Page (end card) | 白紙 |

The other ending names (Her Name, The Lamp-Keeper, The Passenger, Margins, The Archivist's Fee, Burn It Down, The Quiet Page) live in `gallery.rpy`, not in my files. Review: gallery.rpy is the source of truth: 彼女が記した名 / 灯守り / 相乗り / 余白 / 司書の代価 / すべて灰に / 沈黙のページ; the end cards now match it.

## Review changes (lead editor)
- Wanderer's “I’m sorry.” / “I’m sorry I left you there.” (act4) → 「……すまない。」 / 「あそこに君を置き去りにした。……すまない。」, so it is the word the Echo feared in act3 (『すまない』).
- Wanderer's “I know.” is わかってる everywhere (act3 running gag).
- Dottore's first line in the shared beat → 「ありえません。」 (keeps his ですます even when he stops smiling).
- The Wanderer ending's cover line is in 『』: 『ただ一度、見事に語られた物語』.

## Jokes, wordplay and adapted lines
- **endings.rpy:13,25**: EN “You made the seal answer only to you… never thought anyone else might answer back.” → TL 「封印があなたの声にしか応えないようにした」/「ほかの誰かが口答えするかもしれないとは」 — answer to / answer back pun rebuilt as 応える / 口答え.
- **endings.rpy:61**: EN “You’re not leaving me here. I’ll keep the book.” → TL 「置いていかれるんじゃない。僕が本を預かるんだ」 — keeps the turn from being left behind to choosing to stay.
- **endings.rpy:103**: EN “…It’s not sugary.” → TL 「……砂糖は入れてないぞ」 — callback to Act 1, where the Echo wants sugar; phrased as heading off his complaint.
- **endings.rpy:109**: EN “A Tale Told Once, and Well.” → TL 「ただ一度、見事に語られた物語」 — counterpoint to the game title, which stays in English.
- **endings.rpy:121**: EN “I was making up for your terrible conversation.” → TL 「君の壊滅的な会話力を補ってやってたんだよ」 — sharpened so the jab lands.
- **endings.rpy:169**: EN “That’s worse.” → TL 「余計にひどい」 — about a hat on a shelf being more sentimental than wearing it.
- **endings.rpy:307,313**: EN “I was breathing.” / “Loudly.” → TL 「息をしてただけだ」/「やかましい息でね」.
- **endings.rpy:229**: EN “You’ve been explaining. I’ve been shouting. You keep calling that a conversation.” → TL 「…それを会話と呼びたがるのは君だけだ」 — made the punchline land on the Wanderer.
- **endings.rpy:235,661**: EN “There was once a boy…” → TL 「昔、ひとりの少年がいた。」 — fairy-tale opening, the same in both endings so they echo each other.
- **endings.rpy:433**: EN “Which version?” → TL 「どの本当を？」 — plays off 「本当のことを」.
- **endings.rpy:547**: EN “who corrects the corrector?” → TL 「校正する者が誤っていたら、その校正者は誰が正すのです？」 — the “who watches the watchmen” idea, said in editing terms.
- **endings.rpy:787**: EN “mend it gently. It’s been through a lot.” → TL 「そっと繕ってあげて。いろいろあった本だから」 — uses the glossary verb 繕う.
- **act4.rpy:115**: EN “I turned up the wind…” → TL 「だから風を強くした」 — literal; the Anemo image works in Japanese.
- **act4.rpy:25,31**: EN “I owe you an explanation.” / “You owe me more than that.” → TL 「君には、説明の借りがある」/「借りがそれだけで済むとでも？」 — rebuilt around 借り so the retort lands.
- **act4.rpy:43**: EN “Don’t start.” → TL 「しおらしくするな」 — i.e. don’t start acting contrite.
- **act4.rpy:157**: EN “You already made tea. You’re a menace.” → TL 「もう淹れてあるのか。たちが悪いな、君は」.
- **act4.rpy:331**: EN “Idiot.” → TL 「……馬鹿」 — affectionate; the next line notes he doesn’t take it back.
- **act4.rpy:391**: EN “You mean erased.” → TL 「消す、の言い換えだろう」.
- **act4.rpy:409**: EN “(at the same time) For once, I agree with him.” → TL 「珍しく、こいつと同意見だ」 — the two speak at once; kept short so the timing works.

## Voice, terms and other choices
- Possible script problems, translated as they are; please check:
  - Choice “Hand the pen to the Doctor. Always available.” (act4.rpy:507) looks like a design note. I kept it as 「博士にペンを渡す（いつでも選べる）」. If it is a note, drop the bracketed part.
  - The narration lines starting “END CARD:” look like production labels. I kept the structure and rendered the label as 「終幕：」 so it reads as a closing title card (no 。 after a title). If the label shouldn’t show, remove it in every language.
  - The narration line “Neutral and Bad Endings, and the Epilogue” at the end of the Blank Page ending looks like a leaked document heading. I rendered it as 「ノーマルエンドとバッドエンド、そしてエピローグ」. It probably shouldn’t be shown at all.
- The Quill payoff (“It was never a pen. It is the quill you mended page eleven with.”) is only a `#` comment in act4.rpy, so players never see it in any language. The Pen stays ペン in the choices, following the glossary, and 羽ペン is only used as her nickname.
- “TWICE-TOLD TALE” on the epilogue card is kept in English as the logo (the checker allows this).
- In Burned Pages I left the subject out of the Wanderer’s “She promised.” (「……約束したのにな」). Review: the Echo's “I believed her.” is now 「……信じてたんだ。羽ペンのことを。」 (her nickname, as in act2's 「羽ペンもわかってきたじゃないか」), instead of あいつ.
- The Margin Note line “Tea’s getting cold. Come to bed.” is in a softer hand, so it is written gentle and gender-neutral: 「お茶が冷めるよ。もう休もう」.
- The heroine uses です・ます with Dottore and Nahida (「閉じられますか？」「はい」) and casual speech with the two boys. Dottore calls her 司書さん.
- I used 雷電将軍 for “the Shogun’s palace” (「雷電将軍のもとを去ったとき」), following the glossary.
- The Neutral ending’s “You know I don’t like it sweet” contradicts Act 1, where the Echo wants sugar. I translated it as written: 「甘いのは嫌いだって知ってるだろ」.

## Terms not in the glossary
- the schools (Raiden Gokaden) → 流派; Futsu → 経津伝; Hyakume → 百目伝; Senju → 千手伝 (review: official JP names of the 雷電五箇伝 lineages)
- teapot → ティーポット; cup (of tea) → カップ (review: was 急須/湯呑み; act1-3 use カップ); tea → 茶 (Wanderer/Echo) / お茶 (heroine, narration, softer voices)
- the seal (the Echo’s seal) → 封印
- the record (“returned to the record”) → 記録
- the last line / the last page → 最後の行 / 最後のページ
- END CARD → 終幕：
- fee (Dottore’s) → 代価 (review: was 手数料; matches 司書の代価)
- the case (Gnosis box) → 箱
- corrector → 校正者
