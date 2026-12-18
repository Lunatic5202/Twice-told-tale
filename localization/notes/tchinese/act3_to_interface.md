# 繁體中文 notes: Act 3, Act 4, Endings and interface

Files: `game/tl/tchinese/scenes/act3.rpy`, `scenes/act4.rpy`, `scenes/endings.rpy`, `common.rpy`, `credits.rpy`, `definitions.rpy`, `endings_ui.rpy`, `gallery.rpy`, `gui_effects.rpy`, `localization.rpy`, `logic.rpy`, `music.rpy`, `options.rpy`, `screens.rpy`, `screens_extra.rpy`, `variables.rpy`, `fonts.rpy` (no strings).

Starting point: OpenCC s2twp conversion of the reviewed Simplified Chinese. About 196 lines changed (act3 48, act4 19, endings 12, common 77, screens 26, gallery 7, logic 6, music 1). Titles, voices and jokes from the Simplified review (REVIEW.md) are kept unless listed below. checker: 0 problems; no “ ” ‘ ’ left in translated lines.

## Jokes, wordplay and adapted lines
- **act3.rpy:220**: EN “mailed me a piece of myself like a party invitation” → TL “當成派對邀請函寄上門來了” (SC 宴會請柬) — 請柬 reads Mainland/formal; 派對邀請函 is what a Taiwanese reader says, and keeps the venom.
- **act3.rpy:468**: EN “I mean to restore the original configuration.” → TL “我是要恢復原廠設定。” (SC 恢复初始配置) — 配置 is Mainland tech jargon; 原廠設定 (factory settings) is everyday Taiwanese tech talk and makes Dottore's euphemism colder.
- **act3.rpy:111**: EN “That’s not a request.” → TL “這可不是在跟你商量。” — Cyno's deadpan said the way a Taiwanese speaker would.
- **act3.rpy:171**: EN “Neither of you decides alone.” → TL “你們誰都不能一個人說了算。” (SC 拍板) — more conversational in Taiwan.
- **act3.rpy:79**: EN “I’m not taking it from you.” → TL “我不會跟你搶。” — shorter and drier, fits the Wanderer.
- **act3.rpy:12**: EN “That narrows it down in the Akademiya.” → TL “在教令院？那我基本上誰都不能理了。” — SC joke kept; 基本→基本上, 搭理→理.
- **act3.rpy:6**: “white coat” → 白袍 (SC 白大褂 is Mainland).
- **act3.rpy:540**: “over a speaker” → 從擴音器裡傳來 (SC 扬声器).
- **act4.rpy:366**: EN “Good morning.” → TL “早安。” (SC 早上好 is Mainland).
- **endings.rpy:120**: EN “I was making up for your terrible conversation.” → TL “…我只好替你補上。” (SC 找补 is northern colloquial).
- **endings.rpy:536**: EN “For once, I agree.” → TL “這回我倒是同意。” — smoother than the converted 難得我同意.
- **endings.rpy:694**: EN “What have you done?” → TL “你到底做了什麼？” — 幹了什麼 read crude; 到底 keeps it distinct from 682 “你都做了什麼？”.
- **gallery.rpy (CG)**: “Hooked Pinkies” → 打勾勾 (SC 拉钩) — the Taiwanese pinky-promise word. The achievement “A Little Finger Promise” stays 小指之約.
- **screens.rpy**: preview “The ink remembers what the hand forgets.” → 「手會忘的，墨都記得。」 (kept, corner quotes).

## Voice, terms and other choices
- 回響 everywhere (glossary). OpenCC produced 迴響 in most places; all fixed (act3/4, endings, gallery, logic).
- 打開 for opening the case/book (OpenCC turned 打开 into 開啟, which reads like a software button). 開啟 kept only in UI help text (開啟遊戲選單 etc.).
- Conversion fixes: 一齣口→一出口, 別人乾的/是我乾的→幹的, 撥出一口氣→呼出, 知道里面→裡面, 焚燬→焚毀, 賬簿→帳簿, 咔噠/咔嗒→喀噠, 念道→唸道, 這兒→這裡, 揣→攏/塞, 疼→痛, 哦→噢 (Dottore), 臺階→台階.
- 踏鞴砂 (music track) → 踏韝砂 per the Traditional Chinese glossary.
- Quotes: “ ” → 「 」 and ‘ ’ → 『 』 in all translated lines, menu choices included (e.g. 「不。」把藥瓶推回玻璃桌對面。).
- Dottore's 您 is not used in the scenes (only 諸位 for the group, as in SC). The Ren'Py system prompts in common.rpy keep 您, which is the normal Taiwanese software register.
- Interface vocabulary moved to Taiwan software usage: 快進→快轉, 手柄→手把, 全屏→全螢幕, 文本→文字, 計算機→電腦 (計算機 means calculator in Taiwan), 許可權→權限, 型別→類型, 指令碼→腳本, 移動裝置→行動裝置, 解壓→解壓縮, 超時→逾時, 生成→產生, 幀率→畫面更新率, 驅動→驅動程式, 異常→例外狀況, 列表→清單, 滑塊→滑桿, 滾動→捲動, 重置→重設, 字號→文字大小, 高對比度→高對比, 丟失→遺失, 幻燈片→自動播放, 許可證→授權條款, 請稍後→請稍候 (typo), 空格鍵→空白鍵, 回車鍵→Enter 鍵, 左鍵單擊→滑鼠左鍵.
- Menu labels: Back → 上一句, History → 回顧, Skip → 快轉 / Skipping → 快轉中, Main Menu → 標題畫面 (matches the Ren'Py confirm prompt 「您確定要返回標題畫面嗎？」), Help → 說明, Quit → 離開, empty slot → 空的存檔欄位, Save/Load/Delete slot → 儲存至/讀取/刪除存檔欄位, rollback side → 上一句點擊區域, Rollback (error screen only) → 回溯. (Settled in REVIEW.md.)
- Scene titles follow TITLES.md in Traditional characters (第22天 · 場景3.1 …). Act and ending titles unchanged from SC (measure word adapted): 第二個匣子, 博士的時刻, 她寫下的名字, 守燈人, 同舟人, 匣中神之心, 焚毀的書頁, 空白的一頁, 頁邊, 檔案員的代價, 付之一炬, 靜默的一頁.
- `n "TWICE-TOLD TALE"` and the credits logotype stay in English, as in SC.

## Terms not in the glossary
- the case / box → 匣子 (black case 黑色小匣); The Second Box → 第二個匣子
- the slot → 遞物口; the release → 開關; containment field → 收容力場; ledger → 帳簿
- Rule of Three → 事不過三 (not in my files; for act2's translator)
- Hooked Pinkies / pinky promise → 打勾勾 (act2 matches)
- Hat Guy → 帽子哥 (kept from SC; act1 uses the same)
- restore the original configuration → 恢復原廠設定
- Skip / Back / History / Main Menu → 快轉 / 上一句 / 回顧 / 標題畫面
- Gamepad → 手把; Fullscreen → 全螢幕; slot → 存檔欄位

## Open questions
- Both settled in REVIEW.md: 打勾勾 everywhere; Page-Walk appears only as the music title 頁間漫步 (no in-story term remains in the act files).
