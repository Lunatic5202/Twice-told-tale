################################################################################
## Twice-Told Tale - Localization
################################################################################
##
## The game ships in English, Simplified Chinese, Japanese and Korean. The
## translations themselves live in game/tl/<language>/ and use Ren'Py's own
## translation system; each language's tl/<language>/fonts.rpy swaps the
## gui fonts for a Noto Serif CJK face when that language is picked.
##
## The CJK fonts are subsets of Noto Serif CJK (SIL Open Font License 1.1, see
## gui/fonts/cjk/OFL.txt). They keep every character the translations use plus
## each language's standard character set, so names typed at the prompt
## display too. tools/subset_cjk_fonts.py rebuilds them after the text changes.

define cjk_font = {
    "schinese": ("gui/fonts/cjk/NotoSerifSC-Regular.otf", "gui/fonts/cjk/NotoSerifSC-Bold.otf"),
    "tchinese": ("gui/fonts/cjk/NotoSerifTC-Regular.otf", "gui/fonts/cjk/NotoSerifTC-Bold.otf"),
    "japanese": ("gui/fonts/cjk/NotoSerifJP-Regular.otf", "gui/fonts/cjk/NotoSerifJP-Bold.otf"),
    "korean": ("gui/fonts/cjk/NotoSerifKR-Regular.otf", "gui/fonts/cjk/NotoSerifKR-Bold.otf"),
    }

## The language picker on the Preferences screen. Each language's name is
## written in that language and drawn in a font that has its characters, so
## the picker reads correctly whichever language is active.
define language_choices = [
    (None, "English", gui.interface_text_font),
    ("schinese", "简体中文", cjk_font["schinese"][0]),
    ("tchinese", "繁體中文", cjk_font["tchinese"][0]),
    ("japanese", "日本語", cjk_font["japanese"][0]),
    ("korean", "한국어", cjk_font["korean"][0]),
    ("spanish", "Español", gui.interface_text_font),
    ("portuguese", "Português (Brasil)", gui.interface_text_font),
    ]

init python:

    ## CJK faces have no italic or bold-italic cut. Rather than let Ren'Py
    ## slant the characters (which reads as a rendering fault in these
    ## scripts), draw {i} text upright, and send {b} to the real bold face.
    for _regular, _bold in cjk_font.values():
        config.font_replacement_map[_regular, False, True] = (_regular, False, False)
        config.font_replacement_map[_regular, True, False] = (_bold, False, False)
        config.font_replacement_map[_regular, True, True] = (_bold, False, False)
        config.font_replacement_map[_bold, False, True] = (_bold, False, False)
        config.font_replacement_map[_bold, True, False] = (_bold, False, False)
        config.font_replacement_map[_bold, True, True] = (_bold, False, False)

    def set_cjk_fonts(language):
        """Point every gui font at the CJK face for `language`. Called from
        the `translate <language> python` block in tl/<language>/fonts.rpy,
        which Ren'Py runs each time that language is selected."""

        regular, bold = cjk_font[language]

        gui.text_font = regular
        gui.interface_text_font = regular
        gui.button_text_font = regular
        gui.choice_button_text_font = regular
        gui.name_text_font = bold
        gui.title_font = bold
        gui.display_font = regular

        ## The logo face stays: it only ever sets the Latin logotype and the
        ## roman act numerals.

screen language_picker():

    vbox:
        style_prefix "radio"
        label _("Language")

        for lang, name, font in language_choices:
            textbutton name:
                action Language(lang)
                text_font font

## On the very first launch, open the game in the player's system language when
## we have it (Chinese from Taiwan, Hong Kong or Macau gets Traditional Chinese,
## any other Chinese gets Simplified; any Spanish or Portuguese region gets the
## Latin American Spanish or Brazilian Portuguese translation). Later launches
## keep whatever the player last picked in Preferences.
define config.enable_language_autodetect = True

init python:

    def _locale_to_language(locale, region):
        locale = (locale or "").lower()
        if locale == "zh" and (region or "").lower() in ("tw", "hk", "mo", "hant"):
            return "tchinese"
        return {
            "zh": "schinese",
            "ja": "japanese",
            "ko": "korean",
            "es": "spanish",
            "pt": "portuguese",
            }.get(locale)

    config.locale_to_language_function = _locale_to_language

init python:
    import unicodedata

    def choice_text_size(caption):
        """Text size for a menu choice, smaller for longer captions.

        Chinese, Japanese and Korean characters are about twice as wide as
        Latin letters, so each counts double. English sizes are unchanged."""
        n = sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in caption)
        if n <= 25:
            return 26
        elif n <= 35:
            return 20
        elif n <= 45:
            return 18
        elif n <= 60:
            return 16
        return 14
