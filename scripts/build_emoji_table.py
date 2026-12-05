#!/usr/bin/env python3
"""Write the tables of emoji that follow a word on Cassotis IME's candidate page.

With the input method's emoji option on, a word of the page that has emoji is followed by them. The tables say which:
each word of the lexicon (dict_clean_{sc,tc}.txt, and single characters of dict_unihan_{sc,tc}.txt) with the emoji
CLDR's Chinese annotations give it, the best first, three at most. They are kept apart from the pinyin dictionaries:
nothing of the pinyin build reads them.

Sources (Unicode License v3, attribution/UNICODE-LICENSE.txt): the annotations of CLDR (common/annotations and
common/annotationsDerived, zh for the simplified table and zh_Hant for the traditional one) and the list of emoji with
their versions (emoji-test.txt of Emoji 18.0, as CLDR's tools carry it), at a fixed release. They are downloaded
into data/cache/emoji and checked against their SHA-256; a source that changed makes the build stop.

Which emoji a word gets:
- The emoji are those of emoji-test.txt that are fully qualified, up to Emoji 15.1, without a skin tone, without the
  components and without the flags of countries and regions (Windows draws those as two letters). The engine shows
  only those the running Windows can draw: the table keeps each emoji's version.
- manifests/emoji_words.tsv, reviewed by hand, gives the emoji of the words typed most (a list, or - for none), in
  simplified script. The keywords alone are right too seldom for them (中国 🐉, 服务 🐕‍🦺, 女性 🧑‍🦯), and the list
  adds what chat writes (加油 💪).
- Every other word gets an emoji whose name (CLDR's tts annotation) it is, and, of two characters or more, one that
  has it among its keywords and in its name (咖啡 of 热咖啡 ☕). A single character gets names only: as a keyword it
  is no more than a part of a description (脸, 手, 人). Symbols that stand for a word only in Japanese or in a
  diagram (the subgroups of LEFT_OUT_SUBGROUPS) come by their names alone.
- A traditional word goes by its simplified form (OpenCC tw2s), as the simplified table would give that form: the
  line of the manifest, else the matches of the zh annotations. A word that gets nothing so (Taiwan's own words:
  捷運, 計程車) takes the emoji the zh_Hant annotations name by it; their keywords and longer names, read as the zh
  ones are, gave a man with a white cane to 男子 and a temple to 印度.
- Of the forms of a person told apart by gender, a keyword both have gives the form without one (学生: 🧑‍🎓, not 👨‍🎓
  and 👩‍🎓); a keyword of one of them, and a name, its own emoji (妈妈: 👩‍🍼).
- Order: names first, then keywords, each in Unicode's order of the emoji.

Lines of a table (tab-separated, after the # header): a word, an emoji, the emoji's version; a word's emoji in their
order, one line each.

usage: build_emoji_table.py --words-sc data/generated/dict_clean_sc.txt --words-tc data/generated/dict_clean_tc.txt
           --chars-sc data/generated/dict_unihan_sc.txt --chars-tc data/generated/dict_unihan_tc.txt
           --review manifests/emoji_words.tsv --output-dir data/generated [--cache data/cache/emoji]
           [--review-out out.tsv --review-frequency-sc data/generated/dict_word_frequency_sc.txt ...]
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import pathlib
import re
import time
import urllib.request
import xml.etree.ElementTree as ET

import opencc

CLDR_RELEASE = "release-49"
CLDR_URL = f"https://raw.githubusercontent.com/unicode-org/cldr/{CLDR_RELEASE}/"
SOURCES = {
    "annotations_zh.xml": (CLDR_URL + "common/annotations/zh.xml",
                           "820de5034133077d2baa31464de0c91e748ae3c659880c2918bf6a55e560a282"),
    "annotations_zh_Hant.xml": (CLDR_URL + "common/annotations/zh_Hant.xml",
                                "af3512dfbb82e71d2d4dc2ca2fa42c62d689cc5457639fabca84b4f555e7cda7"),
    "annotationsDerived_zh.xml": (CLDR_URL + "common/annotationsDerived/zh.xml",
                                  "4fff4592df54051e4b8ebe49f17e3b6bd9c951303f99abeb989446b80ef64a1f"),
    "annotationsDerived_zh_Hant.xml": (CLDR_URL + "common/annotationsDerived/zh_Hant.xml",
                                       "b8864433bc633715239a8bd93834f322b10fb97561746148ebe74ce548b0d3e5"),
    "emoji-test.txt": (CLDR_URL + "tools/cldr-code/src/main/resources/org/unicode/cldr/util/data/emoji/emoji-test.txt",
                       "795882e52a15dfb97e2cbc42037b7ebf58fc58d4bf17af28db6a3bd84c4ad79b"),
    "LICENSE": (CLDR_URL + "LICENSE", "65eb33419e22a297550a811b5b535f5e532f9a7e0114b516c0ea18afd53c3804"),
}
USER_AGENT = "cassotis-lexicon-build/1.0 (emoji tables)"

MAX_VERSION = (15, 1)
MAX_KEYWORD_EMOJI = 6
MAX_EMOJI = 3
# Symbols that stand for a word only in Japanese (🈶 有, 🉑 可, 🈴 合) or in a diagram (arrows, shapes, the buttons of
# a player, keycaps), and the signs of religions and of the zodiac, which a keyword gives everyday words (道, 南, 大).
LEFT_OUT_SUBGROUPS = {"alphanum", "keycap", "geometric", "arrow", "av-symbol", "religion", "zodiac", "math",
                      "gender", "transport-sign", "warning"}
ZWJ, VS16 = "‍", "️"
MALE, FEMALE = "♂", "♀"
MAN, WOMAN, PERSON = "\U0001f468", "\U0001f469", "\U0001f9d1"

LINE_RE = re.compile(r"^([0-9A-F ]+?)\s*; fully-qualified\s*# (\S+) E(\d+)\.(\d+) (.*)$")


def fetch(cache: pathlib.Path) -> None:
    cache.mkdir(parents=True, exist_ok=True)
    for name, (url, digest) in SOURCES.items():
        path = cache / name
        if path.exists() and (not digest or hashlib.sha256(path.read_bytes()).hexdigest() == digest):
            continue
        for attempt in range(5):
            try:
                request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(request, timeout=120) as response:
                    data = response.read()
                if not digest or hashlib.sha256(data).hexdigest() == digest:
                    path.write_bytes(data)
                    break
            except OSError:
                pass
            time.sleep(2 + 3 * attempt)
        if not path.exists() or (digest and hashlib.sha256(path.read_bytes()).hexdigest() != digest):
            raise SystemExit(f"{name}: not downloaded, or its SHA-256 is no longer {digest} ({url})")


class Emoji:
    def __init__(self, text: str, version: tuple[int, int], group: str, subgroup: str, order: int):
        self.text, self.version, self.group, self.subgroup, self.order = text, version, group, subgroup, order


def read_emoji(cache: pathlib.Path) -> dict[str, Emoji]:
    """The emoji a word may get, by their text without variation selectors."""
    found: dict[str, Emoji] = {}
    group = subgroup = ""
    for line in (cache / "emoji-test.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("# group:"):
            group = line.split(":", 1)[1].strip()
        elif line.startswith("# subgroup:"):
            subgroup = line.split(":", 1)[1].strip()
        match = LINE_RE.match(line)
        if not match:
            continue
        cps = [int(x, 16) for x in match.group(1).split()]
        version = (int(match.group(3)), int(match.group(4)))
        if (group == "Component" or subgroup in ("country-flag", "subdivision-flag") or version > MAX_VERSION
                or any(0x1F3FB <= cp <= 0x1F3FF for cp in cps)):
            continue
        text = "".join(map(chr, cps))
        found[bare(text)] = Emoji(text, version, group, subgroup, len(found))
    return found


def bare(text: str) -> str:
    return text.replace(VS16, "")


def read_annotations(cache: pathlib.Path, locale: str) -> dict[str, tuple[str | None, list[str]]]:
    """Each emoji's name and keywords, by its text without variation selectors."""
    names: dict[str, str] = {}
    keywords: dict[str, list[str]] = {}
    for name in (f"annotations_{locale}.xml", f"annotationsDerived_{locale}.xml"):
        for node in ET.parse(cache / name).iter("annotation"):
            cp = bare(node.get("cp"))
            if node.get("type") == "tts":
                names[cp] = node.text.strip()
            else:
                keywords[cp] = [k.strip() for k in node.text.split("|") if k.strip()]
    return {cp: (names.get(cp), keywords.get(cp, [])) for cp in set(names) | set(keywords)}


def without_gender(emoji: Emoji, found: dict[str, Emoji]) -> Emoji:
    """The form of a person without a gender, where Unicode has one (👨‍🎓 and 👩‍🎓: 🧑‍🎓; 🙆‍♂️: 🙆)."""
    text = bare(emoji.text)
    for sign in (ZWJ + MALE, ZWJ + FEMALE):
        if text.endswith(sign) and text[: -len(sign)] in found:
            return found[text[: -len(sign)]]
    for who in (MAN, WOMAN):
        if text.startswith(who + ZWJ) and PERSON + text[1:] in found:
            return found[PERSON + text[1:]]
    return emoji


def read_words(path: pathlib.Path, single: bool) -> set[str]:
    words = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        if len(fields) >= 3 and (len(fields[1]) == 1) == single:
            words.add(fields[1])
    return words


def read_review(path: pathlib.Path) -> dict[str, list[str]]:
    """manifests/emoji_words.tsv: a word and its emoji (a space between them), or - for none."""
    review: dict[str, list[str]] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) < 2 or fields[0] in review:
            raise SystemExit(f"{path}:{number}: a word and its emoji, once a word")
        review[fields[0]] = [] if fields[1].strip() == "-" else fields[1].split()
    return review


def matches(found: dict[str, Emoji], notes: dict[str, tuple[str | None, list[str]]], loose: bool
            ) -> tuple[dict[str, list[Emoji]], dict[str, list[Emoji]]]:
    """The emoji named by each word, and those that have it among their keywords (in their names too unless loose)."""
    by_name: dict[str, list[Emoji]] = collections.defaultdict(list)
    listing: dict[str, list[Emoji]] = collections.defaultdict(list)
    for cp, (name, keywords) in notes.items():
        emoji = found.get(cp)
        if emoji is None:
            continue
        if name:
            by_name[name].append(emoji)
        if emoji.subgroup in LEFT_OUT_SUBGROUPS:
            continue
        for keyword in keywords:
            if keyword != name and (loose or (name and keyword in name)):
                listing[keyword].append(emoji)
    by_keyword: dict[str, list[Emoji]] = {}
    for keyword, listed in listing.items():
        shown: list[Emoji] = []
        for emoji in listed:
            neutral = without_gender(emoji, found)
            # Both genders list the keyword: the form without one; one of them alone: its own form.
            both = neutral is not emoji and sum(without_gender(e, found) is neutral for e in listed) > 1
            chosen = neutral if both else emoji
            if chosen not in shown:
                shown.append(chosen)
        by_keyword[keyword] = shown
    return by_name, by_keyword


def build(words: set[str], chars: set[str], found: dict[str, Emoji],
          notes: dict[str, tuple[str | None, list[str]]], review: dict[str, list[str]],
          to_simplified, own_notes: dict[str, tuple[str | None, list[str]]] | None = None,
          loose: bool = False) -> tuple[dict[str, list[Emoji]], collections.Counter]:
    """Each word's emoji; notes are the zh annotations, and a traditional table (to_simplified) looks a word up by its
    simplified form there and falls back to the names of its own annotations (own_notes)."""
    stats: collections.Counter = collections.Counter()
    by_name, by_keyword = matches(found, notes, loose)
    own_names = matches(found, own_notes, False)[0] if own_notes else {}
    table: dict[str, list[Emoji]] = {}
    for word in sorted(words | chars):
        key = to_simplified(word) if to_simplified else word
        if key in review and not loose:
            listed = []
            for text in review[key]:
                if bare(text) not in found:
                    raise SystemExit(f"emoji_words.tsv: {text} of {key} is no emoji of the table")
                listed.append(found[bare(text)])
            stats["reviewed"] += 1
            if listed:
                table[word] = listed[:MAX_EMOJI]
            continue
        chosen = sorted(by_name.get(key, []), key=lambda e: e.order)
        if len(key) > 1:
            keyword_emoji = by_keyword.get(key, [])
            if len(keyword_emoji) > MAX_KEYWORD_EMOJI:
                stats["keyword too broad"] += 1
            else:
                chosen += sorted((e for e in keyword_emoji if e not in chosen), key=lambda e: e.order)
        if not chosen and own_names.get(word):
            chosen = sorted(own_names[word], key=lambda e: e.order)
            stats["own names"] += 1
        if chosen:
            table[word] = chosen[:MAX_EMOJI]
            stats["words"] += 1
    return table, stats


def write_review(path: pathlib.Path, table: dict[str, list[Emoji]], loose: dict[str, list[Emoji]],
                 review: dict[str, list[str]], to_simplified, frequency: list[pathlib.Path], limit: int) -> None:
    """For drafting manifests/emoji_words.tsv: the words typed most, what the table gives them, and the emoji any of
    their keywords would (an asterisk marks a word the manifest lists)."""
    score: dict[str, int] = collections.defaultdict(int)
    for name in frequency:
        for line in name.read_text(encoding="utf-8").splitlines():
            if not line.startswith("#"):
                word, value = line.split("\t")[:2]
                score[word] = max(score[word], int(value))
    rows = sorted(set(table) | set(loose), key=lambda w: (-score.get(w, 0), w))[:limit]
    with path.open("w", encoding="utf-8", newline="\n") as out:
        for word in rows:
            listed = "*" if (to_simplified(word) if to_simplified else word) in review else ""
            out.write(f"{listed}{word}\t{score.get(word, 0)}\t" + " ".join(e.text for e in table.get(word, []))
                      + "\t" + " ".join(e.text for e in loose.get(word, [])) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for variant in ("sc", "tc"):
        parser.add_argument(f"--words-{variant}", required=True, type=pathlib.Path)
        parser.add_argument(f"--chars-{variant}", required=True, type=pathlib.Path)
        parser.add_argument(f"--review-frequency-{variant}", type=pathlib.Path, nargs="*", default=[])
    parser.add_argument("--review", required=True, type=pathlib.Path)
    parser.add_argument("--output-dir", required=True, type=pathlib.Path)
    parser.add_argument("--cache", type=pathlib.Path,
                        default=pathlib.Path(__file__).resolve().parent.parent / "data/cache/emoji")
    parser.add_argument("--review-out", type=pathlib.Path, help="also list the commonest words with their emoji")
    parser.add_argument("--review-limit", type=int, default=1500)
    args = parser.parse_args()
    fetch(args.cache)
    found = read_emoji(args.cache)
    review = read_review(args.review)
    unknown = set(review)
    for variant, locale in (("sc", "zh"), ("tc", "zh_Hant")):
        to_simplified = opencc.OpenCC("tw2s").convert if variant == "tc" else None
        words = read_words(getattr(args, f"words_{variant}"), False)
        chars = read_words(getattr(args, f"chars_{variant}"), True)
        unknown -= {to_simplified(w) if to_simplified else w for w in words | chars}
        notes = read_annotations(args.cache, "zh")
        own_notes = read_annotations(args.cache, locale) if variant == "tc" else None
        table, stats = build(words, chars, found, notes, review, to_simplified, own_notes)
        header = [
            f"# Emoji that follow a word of the {'simplified' if variant == 'sc' else 'traditional'} lexicon on "
            "the candidate page: scripts/build_emoji_table.py.",
            f"# Sources: Unicode CLDR {CLDR_RELEASE} annotations "
            f"({'zh' if variant == 'sc' else 'zh by the simplified form, then zh_Hant'}) and emoji-test.txt, "
            "Unicode License v3.",
            "# word, emoji, Emoji version; a word's emoji in their order",
        ]
        lines = [f"{word}\t{e.text}\t{e.version[0]}.{e.version[1]}" for word in sorted(table) for e in table[word]]
        path = args.output_dir / f"emoji_{variant}.txt"
        path.write_text("\n".join(header + lines) + "\n", encoding="utf-8", newline="\n")
        print(variant, dict(stats), "lines", len(lines))
        if args.review_out:
            out = args.review_out.with_name(f"{args.review_out.stem}_{variant}{args.review_out.suffix}")
            loose, _ = build(words, chars, found, notes, review, to_simplified, own_notes, loose=True)
            write_review(out, table, loose, review, to_simplified, getattr(args, f"review_frequency_{variant}"),
                         args.review_limit)
    if unknown:
        # A listed word neither lexicon holds (or whose traditional form does not go back to it) has no effect.
        print("emoji_words.tsv: no word of the lexicon:", " ".join(sorted(unknown)))


if __name__ == "__main__":
    main()
