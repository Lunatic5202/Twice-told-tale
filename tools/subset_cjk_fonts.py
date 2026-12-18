#!/usr/bin/env python3
"""Build the small CJK fonts in game/gui/fonts/cjk/ from Noto Serif CJK.

Each font keeps every character the game's translation for that language
uses, plus a standard character set so names typed by the player still show:
GB2312 for Simplified Chinese, common Big5 for Traditional Chinese, JIS X 0208
for Japanese, and every Hangul syllable for Korean.

Usage (needs fontTools: pip install fonttools):
    python3 tools/subset_cjk_fonts.py /path/to/NotoSerifCJK-Regular.ttc /path/to/NotoSerifCJK-Bold.ttc

Get the .ttc files from https://github.com/notofonts/noto-cjk (Serif, OTC).
Run it again whenever a translation changes, so new characters are included.
"""
import pathlib
import sys

from fontTools import subset
from fontTools.ttLib import TTCollection

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "game" / "gui" / "fonts" / "cjk"

# Index of each region inside the Noto Serif CJK collection.
LANGS = {
    "schinese": ("SC", 2),
    "tchinese": ("TC", 3),
    "japanese": ("JP", 0),
    "korean": ("KR", 1),
}


def double_byte_charset(codec, leads, trails):
    chars = set()
    for a in leads:
        for b in trails:
            try:
                chars.update(bytes([a, b]).decode(codec))
            except UnicodeDecodeError:
                pass
    return chars


def standard_charset(lang):
    if lang == "schinese":
        return double_byte_charset("gb2312", range(0xA1, 0xF8), range(0xA1, 0xFF))
    if lang == "tchinese":
        return double_byte_charset("big5", range(0xA4, 0xC7), list(range(0x40, 0x7F)) + list(range(0xA1, 0xFF)))
    if lang == "japanese":
        return double_byte_charset("euc_jp", range(0xA1, 0xF5), range(0xA1, 0xFF))
    chars = {chr(c) for c in range(0xAC00, 0xD7A4)}  # Hangul syllables
    chars |= {chr(c) for c in range(0x3131, 0x318F)}  # compatibility jamo
    return chars


def used_chars(lang):
    chars = set()
    for path in (ROOT / "game" / "tl" / lang).rglob("*.rpy"):
        chars.update(path.read_text(encoding="utf-8-sig"))
    return chars


def main(regular, bold):
    OUT.mkdir(parents=True, exist_ok=True)
    base = {chr(c) for c in range(0x20, 0x7F)} | {chr(c) for c in range(0xA0, 0x180)}
    base |= set("‘’“”…–—―·•※←→↑↓")
    for lang, (tag, index) in LANGS.items():
        chars = base | standard_charset(lang) | used_chars(lang)
        chars = {c for c in chars if ord(c) >= 0x20}
        for weight, src in (("Regular", regular), ("Bold", bold)):
            font = TTCollection(src).fonts[index]
            options = subset.Options()
            options.layout_features = ["*"]
            options.name_IDs = ["*"]
            options.name_languages = ["*"]
            options.notdef_outline = True
            options.hinting = False
            sub = subset.Subsetter(options)
            sub.populate(text="".join(sorted(chars)))
            sub.subset(font)
            dest = OUT / f"NotoSerif{tag}-{weight}.otf"
            font.save(dest)
            print(f"{dest.relative_to(ROOT)}: {dest.stat().st_size // 1024} KB")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
