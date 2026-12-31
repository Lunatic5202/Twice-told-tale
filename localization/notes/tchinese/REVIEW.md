# 繁體中文 review pass (lead editor)

Scope: every file in `game/tl/tchinese/`, read in story order with the English and the reviewed Simplified Chinese beside it, then a second pass reading only the Traditional Chinese. The two halves (OpenCC s2twp conversion, then Taiwan adaptation by two translators) already agreed on almost everything; 22 lines were changed in this pass (act1 7, act2 1, act3 4, endings 2, screens 2, common 6). The checker reports 0 problems, no `old` string appears twice in the language, no “ ” ‘ ’ or straight `"` is left in any translated line, and every character used is in the NotoSerifTC subsets (Regular and Bold), so no font rebuild is needed.

## Cross-file decisions

- **Pinky promise**: 打勾勾 everywhere (act2 ×4, gallery CG “Hooked Pinkies”). No 拉鉤 remains. The menu choice 伸出小指 sets it up, and the achievement keeps 小指之約 / 兩根小指勾在一起.
- **The Echo**: 回響 in every `new` line and dialogue line; no 迴響 remains.
- **Interface vocabulary**, now the same in screens.rpy and common.rpy:
  - Back (quick menu) 上一句; History 回顧 (empty history: 還沒有可回顧的對話。); Skip / Skip Mode / skip 快轉, Skipping 快轉中; Main Menu 標題畫面 (button and confirm prompt); Quit 離開 (button, confirm prompt, and the error screen’s “Quits the game.” now 離開遊戲。).
  - Save slots: 存檔欄位 throughout (empty slot 空的存檔欄位; self-voicing 儲存至 / 讀取 / 刪除存檔欄位).
  - After Choices 選項後繼續 in both the preferences screen and the preference name; rollback side 上一句點擊區域.
  - 回溯 is kept only on the error screen (“Rollback”), where it returns to an earlier game state rather than one line; that is deliberate.
- **Taiwan wording**, added on top of the translators’ lists: 挺有天分 → 蠻有天分的 (Wanderer, act1); 念 → 唸 when reading aloud (act1 稿子唸, act2 唸不全, matching 唸完 in the same line); 擱 → 放; 好一會兒 → 好一陣子; 這間屋子 → 這個房間; measure word 隻 → 個 for bowl, cups and box (那個碗, 三個杯子, 第二個匣子). 隻 stays for animals, hands and eyes.
- **Conversion checks**: 乾/幹 (ink 沒有乾, 燒得乾淨, 是我幹的), 裡/里, 著, 台 (台階, 工作台, 控制台, 一台裝置: 台 used consistently), 衝/沖 (none left) all verified.
- **Dottore** uses 你 in the scenes and 諸位 for the 4.3 group greeting, as in the Simplified review; Escher keeps 您 to Niwa as his false courtesy. The voice guide allows 您 for Dottore; it was not added, so the two Chinese versions stay parallel.
- **Tatarasuna** 踏韝砂, per the Traditional Chinese glossary row (the Simplified table uses 踏鞴砂).
- **Page-Walk** appears only as the music title 頁間漫步; the story fixes removed the in-story “Page-Walk” notes, so there is nothing to match.
- **Titles and jokes** match the Simplified review (meaning, callbacks, ending and act titles); only wording differs for Taiwan readers.

## Notable rewrites

- act1 (1.2): Echo “...No. Sorry.” after Tighnari’s “Should I?” → 「……不必。抱歉。」 (the bare 不 read as refusing something).
- act1 (1.3 menu): 一聲不響地往回響的杯裡加糖 → 默默往回響的杯裡加糖 (不響 next to 回響 tripped the eye).
- act3 (3.3): Dottore’s “Charming.” → 「真可愛。」 (真是迷人 read as a calque; 可愛 carries his condescension).
- act3 (3.2B): 是你們哪一個寫的嗎 → 是你們其中一個寫的嗎.
- act3: Act III title 第二隻匣子 → 第二個匣子.
- interface: the slot, history, after-choices, rollback-side and quit strings listed above.

## Key terms (final)

| English | 繁體中文 |
|---|---|
| Act I · Two at the Same Table | 第一幕 · 兩人同桌 |
| Act II · The Warm Table | 第二幕 · 餐桌尚溫 |
| Act III · The Second Box | 第三幕 · 第二個匣子 |
| Act IV · The Doctor's Hour | 第四幕 · 博士的時刻 |
| A · Her Name | 她寫下的名字 |
| B · The Lamp-Keeper | 守燈人 |
| C · The Passenger | 同舟人 |
| F · The Gnosis Box | 匣中神之心 |
| G · Burned Pages | 焚毀的書頁 |
| H · Blank Page | 空白的一頁 |
| N · Margins | 頁邊 |
| 1 · The Archivist's Fee | 檔案員的代價 |
| 2 · Burn It Down | 付之一炬 |
| 3 · The Quiet Page | 靜默的一頁 |
| the Echo / the Wanderer | 回響 / 流浪者 |
| Quill / scribbler | 羽筆 / 寫字的 |
| the Pen / the Folio / Folio Zero | 筆 / 書冊 / 零號書冊 |
| Margin Door / margin | 頁邊之門 / 頁邊 |
| Archivist / mender | 檔案員 / 修書人 |
| Hat Guy | 帽子哥 |
| Kabu / Kabukimono | 阿傾 / 傾奇者 |
| The Pavilion | 借景之館 |
| Tatarasuna | 踏韝砂 |
| stayed (her word) | 留下 |
| Sorry (Wanderer) | 對不起 |
| pinky promise / promise | 打勾勾 / 約定、諾言 |
| Rule of Three line | 事不過三——到了第四次，總有什麼會變。 |
| Both can be true / Both are true | 兩樣都可以是真的 / 兩樣都是真的 |
| the case / box | 匣子 (black case 黑色小匣) |
| restore the original configuration | 恢復原廠設定 |
| Page-Walk (music) | 頁間漫步 |
| Futsu / Hyakume / Senju | 經津 / 百目 / 千手 |
| Back / History / Skip / Main Menu / Quit | 上一句 / 回顧 / 快轉 / 標題畫面 / 離開 |
| save slot | 存檔欄位 |
| MONTAGE / INTERLUDE / PROLOGUE · MARGINALIA | 剪影 / 幕間 / 序章 · 頁邊批註 |
| Dottore's address | 你 (group: 諸位); Escher to Niwa: 您 |

## Open questions for the creator

- Tatarasuna: the Traditional Chinese glossary row gives 踏韝砂 and the text follows it. Please confirm it against the official Traditional Chinese client text; the Simplified table uses 踏鞴砂 (鞴, bellows).
- Ending C “The Passenger” → 同舟人, kept from Simplified; 同行者 is the plainer alternative.

## Restored story text (second pass)

185 lines added from the script comments, in the same voice as the rest of the narration. Adapted lines:

- **4.3**: “It was never a pen. It is the quill…” → “它從來就不是什麼筆。它是你修補第十一頁時用的那支羽筆。” — 筆 / 羽筆 payoff.
- **1.7**: “The scribbler has a spine.” → “寫字的還蠻有膽量的。” — Taiwan 蠻…的.
- **1.7**: “So much for one more night.” → “這一晚還真是沒白等。” — said as sarcasm.
- **endings G**: “It is worse: recognition.” → “比憤怒更糟的：早知如此。” — as in Simplified.
