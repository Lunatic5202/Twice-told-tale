# Localization

Twice Told Tale ships in English, Simplified Chinese (`schinese`), Japanese
(`japanese`) and Korean (`korean`). Players pick a language under
**Preferences → Language**; on first launch the game picks one from the
system locale.

The goal is localization, not literal translation: jokes, puns, tone,
honorifics and speech levels are rewritten so they land for a native reader.
Every adapted joke and pun is listed in `notes/<language>/`.

## Where things are

| Path | What it is |
| --- | --- |
| `game/tl/<language>/` | Ren'Py translation files (dialogue, menus, interface strings) |
| `game/tl/<language>/fonts.rpy` | Font and line-breaking setup for that language |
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
   (GB2312, JIS X 0208, all modern Hangul), so small edits rarely need a
   rebuild.

## Text fit

- Dialogue: every line fits the three-line textbox in all three languages.
- Menu choices: the choice text size now counts Chinese, Japanese and Korean
  characters as double width (`choice_text_size` in
  `game/localization.rpy`), so long CJK choices shrink like long English
  ones. English sizes are unchanged.
- 26 menu choices (mostly Japanese and Korean) were reworded shorter so none
  wraps more than its English original.
- The Japanese "Accessibility Options" label is shortened to アクセシビリティ
  so it fits on one line in Preferences.

## Checked

- Ren'Py lint: no errors; all 881 dialogue blocks translated in each language.
- Regenerating translations finds no missing entries.
- Screenshots of the main menu, preferences, scene titles, act cards, choices
  and the ending card in each language.

These checks ran on Ren'Py 8.1. The game targets 8.5, so run
**Generate Translations** and **Lint** once in the 8.5 launcher to confirm.
