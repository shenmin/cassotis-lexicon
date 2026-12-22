"""Everyday words of 2026-12-21: 两斤 to 十斤, 两匹 to 十匹, 四批 to 十批, 三回 to 十回, 冬被, 夏被, 爆雷, the numerals 一 to 十 and 几 before measure words, and the families of their kinds. Phrases the batch's entries took off the pages of their keys go in beside it, where the general text or conversation writes them often enough."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block
from test_completion_count_prior import count_prior

HEADERS = {'common': "# Everyday words, 2026-12-21, the more frequent ones: the user's words (两斤 to 十斤, 两匹 to 十匹, 四批 to 十批, 三回 to 十回, 冬被, 夏被, 爆雷), with the numerals 一 to 十 and 几 before the measure words of everyday speech the lexicon lacked with them, quilts of the seasons and words beside 爆雷; weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-21, the less frequent ones of the numerals before measure words and the families of 冬被 and 爆雷, that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 573, 'less': 292}
REQUESTED = ['两斤', '三斤', '四斤', '五斤', '六斤', '七斤', '八斤', '九斤', '十斤', '冬被', '夏被', '四批', '四匹', '两匹', '三匹', '五匹', '五批', '六匹', '六批', '七批', '七匹', '八批', '八匹', '九匹', '九批', '十匹', '十批', '三回', '四回', '五回', '六回', '七回', '八回', '九回', '十回', '爆雷']
REQUESTED_KEYS = (('liangjin', '两斤'), ('sanjin', '三斤'), ('sijin', '四斤'), ('wujin', '五斤'), ('liujin', '六斤'), ('qijin', '七斤'), ('bajin', '八斤'), ('jiujin', '九斤'), ('shijin', '十斤'), ('dongbei', '冬被'), ('xiabei', '夏被'), ('sipi', '四批'), ('sipi', '四匹'), ('liangpi', '两匹'), ('sanpi', '三匹'), ('wupi', '五匹'), ('wupi', '五批'), ('liupi', '六匹'), ('liupi', '六批'), ('qipi', '七批'), ('qipi', '七匹'), ('bapi', '八批'), ('bapi', '八匹'), ('jiupi', '九匹'), ('jiupi', '九批'), ('shipi', '十匹'), ('shipi', '十批'), ('sanhui', '三回'), ('sihui', '四回'), ('wuhui', '五回'), ('liuhui', '六回'), ('qihui', '七回'), ('bahui', '八回'), ('jiuhui', '九回'), ('shihui', '十回'), ('baolei', '爆雷'))
HEADER_FORCED = '# Weighted anew on 2026-12-21 (极宽, 极爽).'
FORCED = [('jikuan', '极宽', '極寬', 200), ('jishuang', '极爽', '極爽', 2)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {('wuyuan', '五元'): 466}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = []
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (), 'tc': ()}
# Entries taken out (a wrong word or form): (pinyin, sc, tc); none of the generated files holds them again.
REMOVED = ()
# Those a source gives: the builder leaves them out of it (manifests/removed_entries.tsv).
REMOVED_SOURCES = ()
# Words read anew by their meaning: (sc, tc, old key, new key), the keys without apostrophes.
READINGS = ()
# Paths that hold such a word in the sense of its old reading (sc, tc, the word's old key): they keep it.
KEPT_PATHS = ()
# Words of a vertical layer's curated list (pinyin, sc, tc, weight, usage score), and the layer.
VERTICAL = ()
VERTICAL_LAYER = 'medicine'


class DailyLiangjinWordsTests(unittest.TestCase):
    def test_blocks(self):
        for group, header in HEADERS.items():
            rows = block(header)
            self.assertEqual(SIZES[group], len(rows), group)
            self.assertEqual({"exact_rank_no_contains"}, {row[4] for row in rows}, group)
        self.assertEqual(len(ROWS), len({(row[0], row[1]) for row in ROWS}))
        texts = {row[1] for row in ROWS} | {row[1] for row in FORCED}
        for word in REQUESTED:
            self.assertIn(word, texts, word)
        if not FORCED:
            return
        forced = block(HEADER_FORCED)
        # Every reweight may stand in an earlier batch's row (weighted in place), which leaves the block empty.
        self.assertLessEqual({row[4] for row in forced}, {"exact_rank"})
        self.assertEqual({row[:4] for row in FORCED if row[:2] not in IN_PLACE}, {tuple(row[:4]) for row in forced})
        lines = [line.split("\t") for line in (ROOT / "manifests/curated_daily_supplement_phrases.tsv").read_text(
            encoding="utf-8").splitlines() if line and not line.startswith("#")]
        for pinyin, sc, tc, weight in FORCED:
            if (pinyin, sc) not in IN_PLACE:
                continue
            own = [fields for fields in lines if len(fields) >= 5 and fields[0] == sc and fields[3] == pinyin
                   and fields[4].startswith("exact_rank")]
            self.assertEqual([[sc, tc, f"{weight / 1000:.3f}", pinyin]], [fields[:4] for fields in own], sc)

    def test_kinds(self):
        for pinyin, sc, tc, _weight in ROWS + tuple(row[:4] for row in FORCED):
            # Two characters at least (a batch of weights alone reaches longer words of the dictionary).
            self.assertGreaterEqual(len(sc), 2, sc)
            self.assertEqual(len(sc), len(tc), sc)
            # An apostrophe only between syllables (苦啊 ku'a: its letters read as one syllable without it).
            self.assertTrue(builder.EXPLICIT_PINYIN_RE.fullmatch(pinyin), pinyin)
        keys = {(row[0], row[1]) for row in ROWS + tuple(FORCED)}
        # The requested words under their keys.
        for pinyin, word in REQUESTED_KEYS:
            self.assertIn((pinyin, word), keys)

    def test_by_hand(self):
        for variant, pairs in BY_HAND.items():
            weight = {key: int(fields[0]) for key, fields in read_rows(f"dict_clean_{variant}.txt").items()}
            for pinyin, upper, lower in pairs:
                self.assertGreater(weight[(pinyin, upper)], weight[(pinyin, lower)], (variant, upper, lower))

    def test_order(self):
        by_key = {}
        for (pinyin, text), fields in read_rows("dict_clean_sc.txt").items():
            by_key.setdefault(pinyin, {})[text] = int(fields[0])
        for pinyin, word, _tc, weight in ROWS + tuple(FORCED):
            self.assertEqual(weight, by_key[pinyin][word], word)
            others = [text for text, value in by_key[pinyin].items() if text != word and value == weight]
            if weight > 0:
                self.assertFalse(others, (pinyin, word))

    def test_explicit_ranks_survive_rebuild(self):
        payload = (ROOT / "manifests/curated_daily_supplement_phrases.tsv").read_bytes()
        entries, _ = builder._parse_curated_daily_phrase_entries(payload, 2)
        rows = ROWS + tuple(FORCED)
        wanted = {row[:2] for row in rows}
        selected = [entry for entry in entries if (entry[3], entry[0]) in wanted]
        regular, exact = builder._partition_curated_daily_post_rank_exact_entries(selected)
        # A reweighted word can also have an earlier, ordinary usage-score row, or an earlier exact row of a
        # placeholder weight (再喝 of the 再X words, -1.99) beside its exact_rank row, which the injection overrides.
        self.assertLessEqual({(r[3], r[0]) for r in regular}, {r[:2] for r in FORCED})
        self.assertEqual(wanted, {(r[3], r[0]) for r in exact})
        maps = [{(r[0], r[i]): -1 for r in FORCED} for i in (1, 2)]
        builder._inject_curated_daily_post_rank_exact_entries(
            *maps, exact, tc_fixed_weights=builder._parse_curated_tc_fixed_weights(payload))
        for index, mapping in enumerate(maps, 1):
            expected = {(r[0], r[index]): TC_WEIGHTS.get(r[:2], r[3]) if index == 2 else r[3]
                        for r in rows}
            self.assertEqual(expected, mapping)

    def test_generated_entries_and_prior(self):
        for index, variant in enumerate(("sc", "tc"), 1):
            rows = read_rows(f"dict_clean_{variant}.txt")
            prior = read_rows(f"dict_completion_prior_{variant}.txt")
            for row in ROWS:
                weight = TC_WEIGHTS.get(row[:2], row[3]) if variant == "tc" else row[3]
                self.assertEqual([str(weight), "no_contains"], rows[(row[0], row[index])])
                self.assertEqual(count_prior(variant, (row[0], row[index]), strings=True), prior[(row[0], row[index])])
            for row in FORCED:
                weight = TC_WEIGHTS.get(row[:2], row[3]) if variant == "tc" else row[3]
                self.assertEqual(str(weight), rows[(row[0], row[index])][0])

    def test_vertical_layer(self):
        if not VERTICAL:
            return
        listed = (ROOT / "manifests/vertical" / f"{VERTICAL_LAYER}.tsv").read_text(encoding="utf-8").splitlines()
        for pinyin, sc, tc, _weight, usage in VERTICAL:
            self.assertIn(f"{sc}\t{tc}\t{usage:.2f}\t{pinyin}", listed)
        for index, variant in enumerate(("sc", "tc"), 1):
            rows = read_rows(f"dict_clean_{variant}.txt")
            prior = read_rows(f"dict_completion_prior_{variant}.txt")
            for row in VERTICAL:
                self.assertEqual([str(row[3])], rows[(row[0], row[index])], row[index])
                self.assertIn((row[0], row[index]), prior)

    def test_removed_entries_stay_out(self):
        for index, variant in enumerate(("sc", "tc"), 1):
            rows = read_rows(f"dict_clean_{variant}.txt")
            prior = read_rows(f"dict_completion_prior_{variant}.txt")
            for row in REMOVED:
                self.assertNotIn((row[0], row[index]), rows)
                self.assertNotIn((row[0], row[index]), prior)
        words = builder._load_removed_source_words(ROOT / "manifests/removed_entries.tsv")
        for row in REMOVED_SOURCES:
            self.assertIn(row[1], words)

    def test_readings(self):
        for index, variant in enumerate(("sc", "tc")):
            keys = {}
            for name in (f"dict_clean_{variant}.txt", f"dict_unihan_{variant}.txt"):
                for pinyin, text in read_rows(name):
                    keys.setdefault(text, set()).add(pinyin.replace("'", ""))
            overrides = {}
            for line in (ROOT / f"manifests/pinyin_overrides.{variant}.tsv").read_text(encoding="utf-8").splitlines():
                if line and not line.startswith("#"):
                    fields = line.split("\t")
                    overrides[fields[0]] = fields[1].replace("'", "")
            for reading in READINGS:
                word = reading[index]
                self.assertIn(reading[3], keys[word], word)
                self.assertNotIn(reading[2], keys[word], word)
                self.assertEqual(reading[3], overrides[word], word)
            paths = {}
            for pinyin, path in read_rows(f"dict_lm_transition_{variant}.txt"):
                paths.setdefault(path, set()).add(pinyin)
            for kept in KEPT_PATHS:
                self.assertTrue(paths.get(kept[index]), kept[index])
                for pinyin in paths[kept[index]]:
                    self.assertIn(kept[2], pinyin, kept[index])


if __name__ == "__main__":
    unittest.main()
