"""A word of two characters or more never stands under a key that a single character reads, a key that is a syllable
of its own: there it stands on that syllable's page, before the syllable's characters. The user, 2026-12-02: "输入nian，
需要把“你按”、“你/an”这些靠后排，否则挡住“年”，“念”" (a curated word under nian, and with it the engine took nian for two
syllables). Such a word takes its apostrophe key as the build writes every other word (xi'an 西安, ti'an 提案, ni'an
你按), also where a curated row gives the compact key (build_external_cedict._given_pinyin_is_kept), and no compact
alias."""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows


class SyllableKeysTests(unittest.TestCase):
    def test_no_word_under_a_syllable(self):
        for variant in ("sc", "tc"):
            rows = read_rows(f"dict_unihan_{variant}.txt")
            rows.update(read_rows(f"dict_clean_{variant}.txt"))
            syllables = {pinyin for pinyin, text in rows if len(text) == 1}
            words = sorted((pinyin, text) for pinyin, text in rows if len(text) > 1 and pinyin in syllables)
            self.assertEqual([], words, variant)

    def test_a_given_key_that_is_a_syllable_takes_the_apostrophe(self):
        unihan = {"你": "ni", "按": "an", "年": "nian", "答": "da", "案": "an"}
        maps = dict(unihan_map=unihan,
                    unihan_readings_map={char: {reading} for char, reading in unihan.items()},
                    unihan_source_rank_map={(char, reading): 1 for char, reading in unihan.items()},
                    unihan_pinlu_detail_map={(char, reading): 100 for char, reading in unihan.items()})
        # Given keys: each written as given but the word's under a syllable's key (daan is no syllable).
        mapping = {("nian", "年"): 900, ("nian", "你按"): 2, ("daan", "答案"): 865}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "dict.txt"
            builder._write_dict(path, mapping, preserve_pinyin_keys=set(mapping), **maps)
            written = sorted(path.read_text(encoding="utf-8").splitlines())
        self.assertEqual(["daan\t答案\t865", "ni'an\t你按\t2", "nian\t年\t900"], written)
        self.assertEqual({("nian", "年"): "nian", ("nian", "你按"): "ni'an", ("daan", "答案"): "daan"},
                         builder._build_output_pinyin_bucket_map(mapping, preserve_pinyin_keys=set(mapping), **maps))


if __name__ == "__main__":
    unittest.main()
