"""Words of 2026-12-15: the user's 每套, 瞅你, 瞅我, 瞅他, 瞅她, 瞧你, 瞧我, 瞧他, 瞧她, 瞅啥, 瞧啥, 盯他, 盯她, 盯我, 盯你, 叮我, 叮你, 叮他, 叮她, 学我, 学你, 学他, 学她, 伴你, 伴我, 伴他, 伴她, 呼你, 呼我, 呼他, 呼她, 搞掉, 弄掉, 拉掉, 词量, 字量, 见你, 见我, 见他, 见她 (the user: "继续加词：每套、瞅你、瞅我、瞅他、瞅她、瞧你、瞧我、瞧他、瞧她、瞅啥、瞧啥、盯他、盯她、盯我、盯你、叮我、叮你、叮他、叮她、学我、学你、学他、学她、伴你、伴我、伴他、伴她、呼你、呼我、呼他、呼她、搞掉、弄掉、拉掉、词量、字量、……", then "补上：见你、见我、见他、见她、", "chousha 首选应是 瞅啥" and "1. 见他 2.见她 3.践踏"), and the families of their kinds the lexicon lacked: V+pronoun (瞪你, 怼我, 哄他, 盯着你), V啥 (看啥, 急啥, 吃点啥), V掉 (删掉, 拔掉, 卸载掉, 弄丢), X量 (题量, 代码量, 播放量, 单词量) and 每X (每台, 每份, 每平米); every word of the extension goes in, the rare ones at a low weight. Weighted as test_daily_buqiang_words; a word stays under every more frequent word of its key. The phrases the new words took off their keys' pages go in beside them by the same counts."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block
from test_completion_count_prior import count_prior

HEADERS = {'common': "# Everyday words, 2026-12-15, the more frequent ones: the user's 每套, 瞅你, 瞅我, 瞅他, 瞅她, 瞧你, 瞧我, 瞧他, 瞧她, 瞅啥, 瞧啥, 盯他, 盯她, 盯我, 盯你, 叮我, 叮你, 叮他, 叮她, 学我, 学你, 学他, 学她, 伴你, 伴我, 伴他, 伴她, 呼你, 呼我, 呼他, 呼她, 搞掉, 弄掉, 拉掉, 词量, 字量, 见你, 见我, 见他, 见她, with the families of their kinds the lexicon lacked: V+pronoun (瞪你, 怼我, 哄他, 盯着你), V啥 (看啥, 急啥, 吃点啥), V掉 (删掉, 拔掉, 卸载掉, 弄丢), X量 (题量, 代码量, 播放量, 单词量) and 每X (每台, 每份, 每平米), weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-15, the less frequent ones (V+pronoun, V啥, V掉, X量, 每X and the like), that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 144, 'less': 98}
REQUESTED = ['每套', '瞅你', '瞅我', '瞅他', '瞅她', '瞧你', '瞧我', '瞧他', '瞧她', '瞅啥', '瞧啥', '盯他', '盯她', '盯我', '盯你', '叮我', '叮你', '叮他', '叮她', '学我', '学你', '学他', '学她', '伴你', '伴我', '伴他', '伴她', '呼你', '呼我', '呼他', '呼她', '搞掉', '弄掉', '拉掉', '词量', '字量', '见你', '见我', '见他', '见她']
REQUESTED_KEYS = (('meitao', '每套'), ('chouni', '瞅你'), ('chouwo', '瞅我'), ('chouta', '瞅他'), ('chouta', '瞅她'), ('qiaoni', '瞧你'), ('qiaowo', '瞧我'), ('qiaota', '瞧他'), ('qiaota', '瞧她'), ('chousha', '瞅啥'), ('qiaosha', '瞧啥'), ('dingta', '盯他'), ('dingta', '盯她'), ('dingwo', '盯我'), ('dingni', '盯你'), ('dingwo', '叮我'), ('dingni', '叮你'), ('dingta', '叮他'), ('dingta', '叮她'), ('xuewo', '学我'), ('xueni', '学你'), ('xueta', '学他'), ('xueta', '学她'), ('banni', '伴你'), ('banwo', '伴我'), ('banta', '伴他'), ('banta', '伴她'), ('huni', '呼你'), ('huwo', '呼我'), ('huta', '呼他'), ('huta', '呼她'), ('gaodiao', '搞掉'), ('nongdiao', '弄掉'), ('ladiao', '拉掉'), ('ciliang', '词量'), ('ziliang', '字量'), ('jianni', '见你'), ('jianwo', '见我'), ('jianta', '见他'), ('jianta', '见她'))
HEADER_FORCED = ''
FORCED = []
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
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


class DailyChouniWordsTests(unittest.TestCase):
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
        entries, _ = builder._parse_curated_daily_phrase_entries(
            (ROOT / "manifests/curated_daily_supplement_phrases.tsv").read_bytes(), 2)
        wanted = {(row[0], row[1]) for row in ROWS}
        selected = [entry for entry in entries if (entry[3], entry[0]) in wanted]
        regular, exact = builder._partition_curated_daily_post_rank_exact_entries(selected)
        self.assertFalse(regular)
        self.assertEqual(len(ROWS), len(exact))
        maps = ({}, {})
        builder._inject_curated_daily_post_rank_exact_entries(*maps, exact)
        for index, mapping in enumerate(maps, 1):
            self.assertEqual({(row[0], row[index]): row[3] for row in ROWS}, mapping)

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
