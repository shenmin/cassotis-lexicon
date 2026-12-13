"""Words of 2026-12-05: the user's 配吧, 配完, 配吗 and 配呢 (the user: "日常库再添加：配吧、配完、配吗、配呢（ne）"), 配 before the other particles and aspect words (配啊, 配嘛, 配了, 配过), and the words of 陪 and 赔 of their keys the lexicon lacked; the user's 几帧 ("再增加：几帧") and 帧 after a numeral or a demonstrative (这帧, 多少帧, 上一帧, 下一帧). Words of the keys at an import weight are weighted anew. Weighted as test_daily_dazhao_words (occurrences where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one that its first character ends); a word stays under every more frequent word of its key."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': "# Everyday words, 2026-12-05, the more frequent ones: the user's 配吧, 配完, 配吗 and 配呢, and 配 before the other particles and aspect words (配啊, 配嘛, 配了, 配过), with the words of 陪 and 赔 of their keys the lexicon lacked; the user's 几帧 and 帧 after a numeral or a demonstrative (这帧, 多少帧, 上一帧, 下一帧), weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-05, the less frequent ones (配, 陪 and 赔 before a particle or an aspect word; 帧 after a numeral or a demonstrative), that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 9, 'less': 28}
REQUESTED = ['配吧', '配完', '配吗', '配呢', '几帧']
REQUESTED_KEYS = (('peiba', '配吧'), ('peiwan', '配完'), ('peima', '配吗'), ('peine', '配呢'), ('jizhen', '几帧'))
HEADER_FORCED = ''
FORCED = []
# (pinyin, word) -> the traditional weight of a reweight whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = []
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (), 'tc': ()}


class DailyPeiWordsTests(unittest.TestCase):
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
        self.assertEqual({"exact_rank"}, {row[4] for row in forced})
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
            self.assertIn(len(sc), (2, 3, 4, 5), sc)
            self.assertEqual(len(sc), len(tc), sc)
            self.assertNotIn("'", pinyin)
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
                self.assertEqual([str(row[3]), "no_contains"], rows[(row[0], row[index])])
                self.assertEqual(count_prior(variant, (row[0], row[index]), strings=True), prior[(row[0], row[index])])
            for row in FORCED:
                weight = TC_WEIGHTS.get(row[:2], row[3]) if variant == "tc" else row[3]
                self.assertEqual(str(weight), rows[(row[0], row[index])][0])


if __name__ == "__main__":
    unittest.main()
