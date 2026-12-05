"""The tables of emoji that follow a word on the candidate page (scripts/build_emoji_table.py): each row a word of the
lexicon and an emoji Windows can be asked to draw (no skin tones, no flags of countries, Emoji 15.1 at most), the
reviewed words as the manifest lists them, a traditional word as its simplified form."""
from pathlib import Path
import collections
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_emoji_table as builder


def read_table(variant):
    table = collections.OrderedDict()
    for line in (ROOT / "data" / "generated" / f"emoji_{variant}.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        word, emoji, version = line.split("\t")
        table.setdefault(word, []).append((emoji, version))
    return table


def read_words(variant):
    words = set()
    for name in (f"dict_clean_{variant}.txt", f"dict_unihan_{variant}.txt"):
        for line in (ROOT / "data" / "generated" / name).read_text(encoding="utf-8").splitlines():
            fields = line.split("\t")
            if len(fields) >= 3:
                words.add(fields[1])
    return words


def emoji_of(table, word):
    return [emoji for emoji, _ in table.get(word, [])]


class EmojiTableTests(unittest.TestCase):
    def test_rows_are_well_formed(self):
        for variant in ("sc", "tc"):
            for word, listed in read_table(variant).items():
                self.assertLessEqual(len(listed), builder.MAX_EMOJI, word)
                self.assertEqual(len(listed), len({e for e, _ in listed}), word)
                for emoji, version in listed:
                    major, minor = (int(x) for x in version.split("."))
                    self.assertLessEqual((major, minor), builder.MAX_VERSION, (word, emoji))
                    self.assertFalse(any(0x1F3FB <= ord(c) <= 0x1F3FF for c in emoji), (word, emoji))
                    self.assertFalse(any(0x1F1E6 <= ord(c) <= 0x1F1FF for c in emoji), (word, emoji))

    def test_every_word_is_a_word_of_the_lexicon(self):
        for variant in ("sc", "tc"):
            words = read_words(variant)
            strangers = [w for w in read_table(variant) if w not in words]
            self.assertEqual([], strangers[:10], variant)

    def test_the_reviewed_words_take_the_manifest(self):
        sc, tc = read_table("sc"), read_table("tc")
        self.assertEqual(["😂", "😄"], emoji_of(sc, "哈哈"))
        self.assertEqual(["💪", "⛽"], emoji_of(sc, "加油"))
        self.assertEqual(["😂", "😄"], emoji_of(tc, "哈哈"))
        self.assertEqual(["😭", "😢"], emoji_of(tc, "哭"))
        # Dropped: a service dog for 服务, the face CLDR calls 啊.
        for word in ("服务", "啊", "中国"):
            self.assertEqual([], emoji_of(sc, word), word)
        self.assertEqual([], emoji_of(tc, "服務"))

    def test_other_words_take_names_and_keywords_of_their_names(self):
        sc = read_table("sc")
        self.assertEqual(["🧑‍🎓"], emoji_of(sc, "学生"))  # both genders list it: the form without one
        self.assertEqual("🐼", emoji_of(sc, "熊猫")[0])
        # A single character by its name only: as a keyword it is part of a description.
        self.assertEqual([], emoji_of(sc, "那"))
        self.assertEqual([], emoji_of(sc, "有"))  # 🈶: a Japanese sign

    def test_a_traditional_word_goes_by_its_simplified_form(self):
        tc = read_table("tc")
        self.assertEqual(["🧑‍🎓"], emoji_of(tc, "學生"))
        self.assertEqual(["🙂"], emoji_of(tc, "呵呵"))
        self.assertEqual([], emoji_of(tc, "男子"))  # zh_Hant's keywords would give 👨‍🦯
        self.assertEqual(["🚕"], emoji_of(tc, "計程車")[:1])  # Taiwan's word: zh_Hant's name

    def test_the_manifest_names_emoji_of_the_tables(self):
        found = builder.read_emoji(ROOT / "data" / "cache" / "emoji") if (ROOT / "data/cache/emoji").exists() else None
        if found is None:
            self.skipTest("sources not downloaded")
        for word, listed in builder.read_review(ROOT / "manifests" / "emoji_words.tsv").items():
            for emoji in listed:
                self.assertIn(builder.bare(emoji), found, (word, emoji))


if __name__ == "__main__":
    unittest.main()
