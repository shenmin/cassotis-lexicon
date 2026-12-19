"""Leaders that weighed more than 1000, which the first-word batches had lowered under the old limit of a fixed weight, at their weights again (2026-12-18), and each key's first word one above them: no key's order changes."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block
from test_completion_count_prior import count_prior

HEADERS = {}
SIZES = {}
REQUESTED = []
REQUESTED_KEYS = ()
HEADER_FORCED = '# Weighted anew on 2026-12-18: words that weighed more than 1000 and that the first-word batches of 2026-12-16 and 2026-12-17 had lowered under the old limit of a fixed weight, at their weights again, and the first word of each such key one above them (独自, 搞笑, 高效, 各个, 哥哥, 惯例, 管理, 很快回复, 很快恢复, 会议, 回忆, 精力, 经历, 九只, 就只, 就职, 妹妹, 每每, 每晚, 没完, 女声, 女生, 七条, 起跳, 七只, 气质, 硕士, 说是, 四只, 四肢, 小事, 小时, 消失, 犹豫, 由于, 这会, 这回, 支线, 直线, 职衔, 种植, 终止, 做完, 昨晚).'
FORCED = [('duzi', '独自', '獨自', 1009), ('gaoxiao', '搞笑', '搞笑', 1010), ('gaoxiao', '高效', '高效', 1009), ('gege', '各个', '各個', 1018), ('gege', '哥哥', '哥哥', 1019), ('guanli', '惯例', '慣例', 999), ('guanli', '管理', '管理', 1000), ('henkuaihuifu', '很快回复', '很快回復', 1235), ('henkuaihuifu', '很快恢复', '很快恢復', 1236), ('huiyi', '会议', '會議', 1009), ('huiyi', '回忆', '回憶', 1010), ('jingli', '精力', '精力', 1018), ('jingli', '经历', '經歷', 1019), ('jiuzhi', '九只', '九隻', 420), ('jiuzhi', '就只', '就只', 1000), ('jiuzhi', '就职', '就職', 999), ('meimei', '妹妹', '妹妹', 1010), ('meimei', '每每', '每每', 1009), ('meiwan', '每晚', '每晚', 1019), ('meiwan', '没完', '沒完', 1018), ('nvsheng', '女声', '女聲', 1009), ('nvsheng', '女生', '女生', 1010), ('qitiao', '七条', '七條', 420), ('qitiao', '起跳', '起跳', 421), ('qizhi', '七只', '七隻', 420), ('qizhi', '气质', '氣質', 1000), ('shuoshi', '硕士', '碩士', 1009), ('shuoshi', '说是', '說是', 1010), ('sizhi', '四只', '四隻', 420), ('sizhi', '四肢', '四肢', 421), ('xiaoshi', '小事', '小事', 1018), ('xiaoshi', '小时', '小時', 1019), ('xiaoshi', '消失', '消失', 1020), ('youyu', '犹豫', '猶豫', 1036), ('youyu', '由于', '由於', 1037), ('zhehui', '这会', '這會', 1019), ('zhehui', '这回', '這回', 1018), ('zhixian', '支线', '支線', 999), ('zhixian', '直线', '直線', 1000), ('zhixian', '职衔', '職銜', 998), ('zhongzhi', '种植', '種植', 1019), ('zhongzhi', '终止', '終止', 1018), ('zuowan', '做完', '做完', 1018), ('zuowan', '昨晚', '昨晚', 1019)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {('guanli', '惯例'): 1010, ('guanli', '管理'): 1011, ('jiuzhi', '九只'): 1009, ('jiuzhi', '就只'): 1025, ('jiuzhi', '就职'): 1024, ('qitiao', '七条'): 1009, ('qitiao', '起跳'): 1010, ('qizhi', '七只'): 1009, ('qizhi', '气质'): 1010, ('sizhi', '四只'): 1018, ('sizhi', '四肢'): 1019, ('youyu', '由于'): 1051, ('zhixian', '支线'): 1000, ('zhixian', '直线'): 1008, ('zhixian', '职衔'): 1007}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = [('duzi', '独自'), ('gaoxiao', '搞笑'), ('gaoxiao', '高效'), ('gege', '各个'), ('gege', '哥哥'), ('guanli', '惯例'), ('guanli', '管理'), ('henkuaihuifu', '很快回复'), ('henkuaihuifu', '很快恢复'), ('huiyi', '会议'), ('huiyi', '回忆'), ('jingli', '精力'), ('jingli', '经历'), ('jiuzhi', '九只'), ('jiuzhi', '就只'), ('jiuzhi', '就职'), ('meimei', '妹妹'), ('meimei', '每每'), ('meiwan', '每晚'), ('meiwan', '没完'), ('nvsheng', '女声'), ('nvsheng', '女生'), ('qitiao', '七条'), ('qitiao', '起跳'), ('qizhi', '七只'), ('qizhi', '气质'), ('shuoshi', '硕士'), ('shuoshi', '说是'), ('sizhi', '四只'), ('sizhi', '四肢'), ('xiaoshi', '小事'), ('xiaoshi', '小时'), ('xiaoshi', '消失'), ('youyu', '犹豫'), ('youyu', '由于'), ('zhehui', '这会'), ('zhehui', '这回'), ('zhixian', '支线'), ('zhixian', '直线'), ('zhixian', '职衔'), ('zhongzhi', '种植'), ('zhongzhi', '终止'), ('zuowan', '做完'), ('zuowan', '昨晚')]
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


class DailyLeadersWordsTests(unittest.TestCase):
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
