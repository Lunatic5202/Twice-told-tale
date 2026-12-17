# Japanese: interface and menu text

Files: common.rpy, credits.rpy, definitions.rpy, endings_ui.rpy, gallery.rpy, gui_effects.rpy, localization.rpy, logic.rpy, music.rpy, options.rpy, screens.rpy, screens_extra.rpy, variables.rpy.

## Endings (gallery.rpy)

Shown as "title · tone"; the CG titles "Ending · …" use the same titles.

| Code | English title · tone | Japanese title · tone | One-line summary |
|---|---|---|---|
| A | Her Name · Warm | 彼女が記した名 · 温もり | 放浪者の名を記した。インクは、消えずにとどまった。 |
| B | The Lamp-Keeper · Bittersweet | 灯守り · ほろ苦さ | 残響の本当の名を記し、笠は彼の手に託された。 |
| C | The Passenger · Golden | 相乗り · 黄金 | ペンを置いた。続きは、二人が一緒に書く。 |
| F | The Gnosis Box · Horror | 神の心の箱 · 戦慄 | 中に何があるのか、知りたかった。 |
| G | Burned Pages · Tragedy | 焼け落ちたページ · 悲劇 | 扉へ手を伸ばし、ページの結末を二人だけに背負わせた。 |
| H | Blank Page · Existential | 白紙 · 虚無 | 何も書かれなかった。ページだけが、まだそこにある。 |
| N | Margins · Open | 余白 · 未完 | 残響が、自らの手で書き上げた。 |
| 1 | The Archivist's Fee · Cold | 司書の代価 · 冷徹 | 博士が受け取ったのは、ごくささやかな代価――ページ一枚。 |
| 2 | Burn It Down · Violent | すべて灰に · 苛烈 | フォリオを引き裂いた。紙が悲鳴を上げた。 |
| 3 | The Quiet Page · Still | 沈黙のページ · 凪 | 残響は扉の前で待っていた。そこに、あなたはいなかった。 |

Ending card label: "ENDING [code]" → 「エンディング [code]」. Act card word "ACT" → 「幕」 (stands alone over the roman numeral, reads as 第〇幕).

## Achievements (logic.rpy)

| English | Japanese |
|---|---|
| The First Page | 最初のページ |
| A Voice in the Margin | 余白からの声 |
| What the Fire Kept | 炎が遺したもの |
| Tea for Two | 二人分のお茶 |
| A Gentle Interruption | そっと割って入る |
| A Bowl Left Warm | 温かいままの一椀 |
| The Door in the Margin | 余白にある扉 |
| While the World Sleeps | 世界が眠るあいだに |
| Those Who Watch Over | 見守る者たち |
| A Feather Held Close | 胸に抱いた羽根 |
| Steel in Step | 重なる剣筋 |
| Into the Heart of the Furnace | 炉心へ |
| A Promise in Ink | インクの約束 |
| A House by the Sea | 海辺の家 |
| A Little Finger Promise | 指切りげんまん |
| The Shape of Someone Missing | いない人のかたち |
| For the Archivist | 司書さんへ |
| The Violet Answer | 菫色の答え |
| Behind the Glass | 硝子の向こう |
| Two Open Hands | 差し出された二つの手 |
| The Echo Bows | 残響、頭を垂れる |
| A Convenient Offer | 都合のいい申し出 |
| A Name Chosen Freely | 自ら選んだ名 |
| No Longer an Echo | もう残響ではなく |
| A Story, Rewritten | 書き直された物語 |
| The Page We Keep | 私たちが残すページ |
| A Blank That Remains | 残された空白 |
| The Folio Falls Silent | 沈黙するフォリオ |
| A Door Left Closed | 閉ざされたままの扉 |

## Jokes, wordplay and adapted lines
- **gallery.rpy (The Tea)**: EN "The Tea" → 「お茶の途中で」 — the CG is the Wanderer frozen mid-sip in the doorway; "mid-tea" keeps the deadpan gag.
- **gallery.rpy (Hooked Pinkies)** / **logic.rpy (A Little Finger Promise)**: Japanese has the exact ritual: achievement → 「指切りげんまん」; the CG became 「絡めた小指」 so the two don't repeat.
- **logic.rpy (The Echo Bows desc)**: EN "Even an echo can choose what it carries forward." → 「残響でさえ、次に何を響かせるかは選べる。」 — the echo/carry-forward pun moved onto 響かせる (to make something resound), which fits 残響.
- **logic.rpy (A Story, Rewritten desc)**: EN "room for another" → 「もうひとつ分の余白」 — uses the story's own word for margin.
- **logic.rpy (A Gentle Interruption)**: → 「そっと割って入る」 — Nahida stepping between the two like a teacher; a verb phrase reads more naturally than a noun.
- **gallery.rpy (The Passenger)**: → 「相乗り」 (sharing a ride): matches the shared-body ending without the cold sound of 同乗者.
- **gallery.rpy (Her Name)**: → 「彼女が記した名」 ("the name she wrote"): keeps the title from contradicting the summary, where she writes the Wanderer's name. Please check that this is the meaning you intended.
- **gallery.rpy (B summary)**: EN "gave the hat away" → 「帽子は彼の手に託された」 — passive, so it holds whether the hat passes from the heroine or from the Wanderer (in the scene the Wanderer hands it over).
- **gallery.rpy (The Gnosis, Violet)**: → 「菫色の神の心」.
- **music.rpy (Double Trouble)**: → 「厄介ごと、二人分」 — the rhyme can't survive; "trouble, double portion" keeps the joke of two of him.
- **music.rpy (Hat Guy)**: → 「笠っち」 (review: was 帽子のやつ) — Tighnari's nickname for the Wanderer, as in act1.
- **music.rpy (Clean Instruments)**: → 「消毒済みの器具」 ("sterilised instruments"): sounds more chilling than 清潔な器具 for Dottore's theme.
- **music.rpy (Three Pages)**: → 「残り三ページ」 — the cue plays when three pages are left; makes the countdown audible.
- **screens.rpy (preview line)**: EN "The ink remembers what the hand forgets." → 「手が忘れても、インクは覚えている」.
- **screens.rpy (tagline)**: "Thirty days. Thirty pages." → 「三十日。三十ページ。」
- **credits.rpy**: "Thanks for playing." → 「読んでくれて、ありがとう。」 ("thanks for reading"): the game is a book.
- **credits.rpy**: "Produced for a single reader" → 「制作 ―― ただ一人の読者のために」.

## Voice, terms and other choices
- Ending tones are written as nouns (温もり, ほろ苦さ, 黄金, 戦慄, 悲劇, 虚無, 未完, 冷徹, 苛烈, 凪) so that "title · tone" reads like a chapter heading. "Open" → 未完 (the story is left unfinished); "Still" → 凪 (dead calm), so it does not repeat 沈黙 from the title.
- Stat cues are kept as narration, not system text, e.g. 「放浪者は、話を聞く気になったようだ。」「残響が、心を閉ざした。」「ページは、その跡を忘れない。」
- "Quill" default name = 羽ペン. Name boxes follow the glossary (放浪者, スカラマシュ, ナヒーダ, ドットーレ, 余白の書き込み, 新しい一行, 書き置き, ティナリ, セノ, 八重神子, 影, エッシャー, 人形, 少年, 丹羽, 桂木, 作業員, 作業員２, 学生).
- The game title stays "Twice-Told Tale" (config.name, the about text, credits) because the logo font is Latin-only. The rest of the about text is in Japanese.
- Music titles that share a string with other files ("The Boy", "Escher", "The Margin Door") use the glossary renderings (少年, エッシャー, 余白の扉) automatically.
- The save-page tabs "A" and "Q" became オート / クイック, since a single Latin letter is unclear in Japanese.
- common.rpy: kept Ren'Py's official Japanese except for two fixes: "automatic move" (wrongly 自動ムービー) → 自動移動, and a typo in the update-digest message (ありまます). The 58 entries that were still in English are now translated in standard UI Japanese.

## Terms not in the glossary
- ACT (act card) → 幕
- ENDING → エンディング
- Pages Collected → 集めたページ; Gallery → ギャラリー; Music Room → 音楽鑑賞
- Hat Guy (Tighnari's nickname for the Wanderer) → 笠っち; hat → 笠
- Page Walk (music) → ページ渡り (as in act2); Sword Dance (music and CG) → 剣舞 → 帽子のやつ
- the hat → 帽子
- the black case / the Gnosis box → 黒い箱 / 神の心の箱
- The Doctor's Hour (music cue) → 博士の刻
- Warm Table → 温かな食卓; The Table → 食卓
- Three Hundred and Eleven → 三百十一
- Gold feather → 金色の羽根
- Archivist, as Dottore addresses her (achievement "For the Archivist") → 司書さんへ
- fee (the Doctor's "very small fee") → 代価
