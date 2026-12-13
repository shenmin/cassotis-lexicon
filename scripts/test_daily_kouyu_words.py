"""Words of 2026-12-05 of everyday conversation the lexicon lacked: states, answers and particles, everyday actions and their complements, things of daily life, words that rarer entries of their keys hid, set phrases, words of cars, devices, money and games, older internet slang, places, the phrases of those keys that the words would otherwise take off the page, and measure words after a numeral. Weighted as test_daily_pei_words (occurrences where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one that its first character ends); a word stays under every more frequent word of its key unless everyday conversation writes it far more often. Words of the batch's keys that an old hand list or a source weighted far above their use are weighted anew, and three wrong entries are taken out (a misspelt word of an old hand list, a misspelt alias of a source, a Japanese form)."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': '# Everyday words, 2026-12-05, of everyday conversation, the more frequent ones: states, answers and particles, everyday actions and their complements, things of daily life, words that rarer entries of their keys hid, set phrases, words of cars, devices, money and games, older internet slang, places, the phrases of those keys that the words would otherwise take off the page, and measure words after a numeral, weighted by the general text where they stand as words (600, 400 or 200), under every more frequent word of their key unless everyday conversation writes them far more often.', 'less': '# Everyday words, 2026-12-05, of everyday conversation, the less frequent ones, that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 625, 'less': 191}
REQUESTED = ['问个问题']
REQUESTED_KEYS = (('wengewenti', '问个问题'),)
HEADER_FORCED = '# Weighted anew on 2026-12-05 (the conversation batch): words of its keys that an old hand list or a source weighted far above their use (㧟了, 报效, 补货, 电板, 第二章, 匪浅, 拂拭, 浮尸, 浮石, 个子, 歌子, 鸽子, 海归, 海龟, 核仁, 浇上, 脚伤, 结课, 极前, 极浅, 旧制, 咖哩, 苦思, 美事, 跑调, 牵住, 钳住, 轻舟, 煞车, 神手, 身手, 授信, 收心, 私聊, 薪金, 要跪, 椰菜, 医托, 一箱, 异香, 一员, 议院, 译员, 遗愿, 异族, 遗族, 莜麦, 运道, 再急, 作乐).'
FORCED = [('kuaile', '㧟了', '擓了', 1), ('baoxiao', '报效', '報效', 745), ('buhuo', '补货', '補貨', 823), ('dianban', '电板', '電板', 200), ('dierzhang', '第二章', '第二章', 599), ('feiqian', '匪浅', '匪淺', 400), ('fushi', '拂拭', '拂拭', 221), ('fushi', '浮尸', '浮屍', 222), ('fushi', '浮石', '浮石', 223), ('gezi', '个子', '個子', 599), ('gezi', '歌子', '歌子', 597), ('gezi', '鸽子', '鴿子', 600), ('haigui', '海归', '海歸', 600), ('haigui', '海龟', '海龜', 599), ('heren', '核仁', '核仁', 400), ('jiaoshang', '浇上', '澆上', 277), ('jiaoshang', '脚伤', '腳傷', 278), ('jieke', '结课', '結課', 259), ('jiqian', '极前', '極前', 2), ('jiqian', '极浅', '極淺', 200), ('jiuzhi', '旧制', '舊制', 357), ('kali', '咖哩', '咖哩', 600), ('kusi', '苦思', '苦思', 400), ('meishi', '美事', '美事', 400), ('paodiao', '跑调', '跑調', 400), ('qianzhu', '牵住', '牽住', 400), ('qianzhu', '钳住', '鉗住', 200), ('qingzhou', '轻舟', '輕舟', 125), ('shache', '煞车', '煞車', 399), ('shenshou', '神手', '神手', 200), ('shenshou', '身手', '身手', 600), ('shouxin', '授信', '授信', 445), ('shouxin', '收心', '收心', 600), ('siliao', '私聊', '私聊', 600), ('xinjin', '薪金', '薪金', 278), ('yaogui', '要跪', '要跪', 2), ('yecai', '椰菜', '椰菜', 113), ('yituo', '医托', '醫托', 400), ('yixiang', '一箱', '一箱', 238), ('yixiang', '异香', '異香', 5), ('yiyuan', '一员', '一員', 208), ('yiyuan', '议院', '議院', 204), ('yiyuan', '译员', '譯員', 205), ('yiyuan', '遗愿', '遺願', 206), ('yizu', '异族', '異族', 598), ('yizu', '遗族', '遺族', 200), ('youmai', '莜麦', '莜麥', 400), ('yundao', '运道', '運道', 200), ('zaiji', '再急', '再急', 199), ('zuole', '作乐', '作樂', 400)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {('qiandao', '钱到'): 194, ('youdao', '又到'): 466, ('daoshi', '到时'): 301, ('fushi', '辅食'): 344, ('yituo', '一坨'): 787, ('guizhi', '硅脂'): 375, ('moshou', '魔兽'): 585, ('jieke', '节课'): 727}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = []
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (), 'tc': ()}
# Entries taken out (a wrong word or form): (pinyin, sc, tc); none of the generated files holds them again.
REMOVED = (('wengewenti', '文个问题', '文個問題'), ('kuaile', '快楽', '快楽'), ('xiaoshuaige', '小摔哥', '小摔哥'))
# Those a source gives: the builder leaves them out of it (manifests/removed_entries.tsv).
REMOVED_SOURCES = (('xiaoshuaige', '小摔哥', '小摔哥'),)


class DailyKouyuWordsTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
