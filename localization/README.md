# Localization

Twice Told Tale ships in English, Simplified Chinese (`schinese`),
Traditional Chinese (`tchinese`, written for Taiwan and Hong Kong readers),
Japanese (`japanese`), Korean (`korean`), Latin American Spanish (`spanish`)
and Brazilian Portuguese (`portuguese`). Players pick a language under
**Preferences → Language**; on first launch the game picks one from the
system locale (Chinese for Taiwan, Hong Kong and Macau gets Traditional).

The goal is localization, not literal translation: jokes, puns, tone,
honorifics and speech levels are rewritten so they land for a native reader.
Every adapted joke and pun is listed in `notes/<language>/`.

## Where things are

| Path | What it is |
| --- | --- |
| `game/tl/<language>/` | Ren'Py translation files (dialogue, menus, interface strings) |
| `game/tl/<language>/fonts.rpy` | Font and line-breaking setup for the Chinese, Japanese and Korean languages (Spanish and Portuguese use the game's own fonts) |
| `game/localization.rpy` | Language picker screen, CJK font mapping, locale autodetect, choice text sizing |
| `game/gui/fonts/cjk/` | Noto Serif CJK subsets (SIL Open Font License, see `OFL.txt`) |
| `tools/subset_cjk_fonts.py` | Rebuilds those subsets |
| `localization/GLOSSARY.md` | Names and recurring terms, per language |
| `localization/notes/<language>/` | Per-act notes on every adapted joke, pun and cultural reference, plus a final review (`REVIEW.md`) |

## Changing English text

1. Mark new player-visible strings for translation: `_("...")` in Python and
   screens, `[var!t]` when a translated value is interpolated.
2. In the Ren'Py launcher, run **Generate Translations** for each language.
   New and changed lines appear in `game/tl/<language>/` with the English
   text; translate them there.
3. If a translation adds characters that are not in the fonts yet, rebuild
   the subsets (they are cut down to keep the download small):

   ```
   python3 tools/subset_cjk_fonts.py \
     NotoSerifCJK-Regular.ttc NotoSerifCJK-Bold.ttc
   ```

   The two `.ttc` files come from
   https://github.com/notofonts/noto-cjk (Serif, OTC). Each subset keeps
   every character the translations use plus the common national sets
   (GB2312, common Big5, JIS X 0208, all modern Hangul), so small edits rarely need a
   rebuild.

## Text fit

- Dialogue: every line fits the three-line textbox in all six languages.
- Menu choices: the choice text size now counts Chinese, Japanese and Korean
  characters as double width (`choice_text_size` in
  `game/localization.rpy`), so long CJK choices shrink like long English
  ones. English sizes are unchanged.
- Choice buttons are now exactly as tall as their art, with the text centred,
  so a choice that wraps to two lines (one in English, one in Japanese) and
  the taller CJK lines stay inside the button instead of spilling past it.
- 26 menu choices (mostly Japanese and Korean) were reworded shorter so none
  wraps more than its English original.
- Spanish and Portuguese choices are sized by the same rule as English, and
  none wraps past two lines.
- The Japanese "Accessibility Options" label is shortened to アクセシビリティ
  so it fits on one line in Preferences.

## Story fixes

An audit of the English found these inconsistencies. Each one is fixed in the
English and in every translation.

- **1.2:** the Echo's "You look well." and Tighnari's "Should we have?" did
  not answer each other. Now "You don't remember me." / "Should I?".
- **1.4 and 2.11:** the Pen option said a page burns a day early, but the
  counter did not change. It now drops by one.
- **1.5:** two options both opened with "He's right." about different
  people. The Echo's side now reads "It's his story too. He should read it."
- **1.5b:** the first line assumed one particular choice in 1.5. It now
  works after any choice.
- **2.11:** the Wanderer's "I did that." speech played only after option C.
  It now plays after every choice.
- **Act 2 interlude:** a repeated smell line and a scene title written as
  narration. The title now shows as a title card.
- **Leaked notes:** "Act 2, Page-Walk Three...", "Act 3: The Second Box...",
  the "Act 4: The Fourth Page" teaser (Act 4 is "The Doctor's Hour"),
  "Neutral and Bad Endings, and the Epilogue", the "END CARD:" prefixes and
  the menu choice's "Always available." were shown to players. All removed.
- **Act 3:** the Doctor's note asked for "tomorrow night", but the visit is two
  days later. Several lines in 3.2, 3.2B, 3.3 and 3.4 assumed a choice the
  player may not have made. Tighnari said the Doctor removed the case, though
  the Wanderer brings the empty case home; he now took the Gnosis out of it.
- **Scene titles:** 3.7 and 4.2 named the rooftop differently from the rest of
  the game. Both now say "The Akademiya Rooftop".
- **Neutral ending:** "You know I don't like it sweet" contradicted the
  Echo's sugar in Act 1. It now says "bitter".
- **Gallery:** ending B said "you gave the hat away", but the Wanderer hands
  it over. It now says the hat changed hands.
- **Music room:** track names like "The Doctor S Hour" lost their
  apostrophes. They now read correctly in every language.
- **Page counter:** "1 PAGES LEFT" now reads "LAST PAGE".

## Restored story text

A second pass put 185 lines back into the story. Most of them were already
written, but only as `#` comments, so players never saw them. All are
translated. Only light edits were made to the English:

- "MC", "she" and "her" (the heroine) became "you", as in the other narration.
- Cut-off comments end at their last whole thought (2.16 B, 3.1 C, 3.3 D), and
  4.1 A ends "...you could have done."
- 3.1 C leaves out "a glass lens the size of a coin", because the CG shows the
  Gnosis itself.
- 4.3 says "the white pages", not "the three white pages": the counter reads
  LAST PAGE by then.
- 3.6 keeps "The two of them laugh, once, at the same time." The rest repeated
  the line before it.
- Ending notes about "the characters' hands" and "CUT TO:" are worded as
  narration.

New lines, written because no comment held a reaction: the three choices in
1.7, and choices A and B in 3.6. In 4.2 the midnight exchange now follows every
choice instead of only the last one.

Notes on music, sound, CG framing and gates stay comments.

## Checked

- Ren'Py lint: no errors; all 1,060 dialogue blocks translated in each language.
- Regenerating translations finds no missing entries.
- Screenshots of the main menu, preferences, scene titles, act cards, choices
  and the ending card in each language.

These checks ran on Ren'Py 8.1. The game targets 8.5, so run
**Generate Translations** and **Lint** once in the 8.5 launcher to confirm.
