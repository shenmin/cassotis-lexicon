"""Words of 2026-12-04: the user's words and their kinds: 招 as a move or a trick (大招, 小招, 无招, 有招,
见招, 拆招; 怪招, 损招, 狠招 of what kind of move, 放招, 变招, 想招 of a verb), a verb before 大招, the ultimate move of a
game (憋大招, 放大招, 用大招, 开大招), and the saying 无招胜有招; and makeup and styling after the user's 定妆 and 试妆 (上妆,
带妆, 眼妆, 底妆, 美妆, 妆面, 妆感; 定妆粉, 卸妆油, 化妆刷, 散粉, 修容, 服化道), with the makeup words the lexicon held at an
import weight (眼影, 头饰, 粉底液, 遮瑕) weighted anew. The user: "帮我再添加：大招、小招、无招、有招、憋大招、
放大招、用大招、……", "“无招胜有招”这个短语……也加入词库", "“见招”“拆招”拆分开也加入词库" and "还有：定妆、试妆、……；
帮我拓展出一些妆造相关的词库中没有的词加入". Words of the families' keys
at an import weight are weighted anew. Weighted as test_daily_henche_words (occurrences where the word is no part of a
longer dictionary word, nor before one that its last character begins, nor after one that its first character ends);
a word stays under every more frequent word of its key."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': "# Everyday words, 2026-12-04, the more frequent ones: the user's 大招, 小招, 无招, 有招, 憋大招, 放大招, 用大招, 见招 and 拆招, the saying 无招胜有招 and 定妆 and 试妆, and their kinds the lexicon lacked: 招 as a move or a trick after what kind of move it is, a verb, a numeral or a demonstrative, and a verb before 大招, the ultimate move of a game (单招 and 教招 of admissions and recruitment among them), and 想找 and 老赵, which their keys lacked; makeup and styling: 妆 after a verb, after what kind of makeup it is and before what it has (上妆, 眼妆, 美妆, 妆面), and the tools, products and terms of makeup (定妆粉, 卸妆油, 化妆刷, 修容, 服化道), with 防撞, 晚装 and 素装 of their keys, weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-04, the less frequent ones (招 as a move after what kind of move it is, a verb, a numeral or a demonstrative, and a verb before 大招; makeup and styling words), that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 85, 'less': 92}
REQUESTED = ['大招', '小招', '无招', '有招', '憋大招', '放大招', '用大招', '无招胜有招', '见招', '拆招', '定妆', '试妆']
HEADER_FORCED = "# Weighted anew on 2026-12-04: the words of the batch's keys at an import weight by the general text (编发, 补妆, 蠢才, 蠢材, 唇色, 春色, 纯色, 春招, 发式, 发饰, 法事, 粉底液, 化装, 裸妆, 盘发, 头饰, 投师, 投石, 脱妆, 斜照, 烟味, 眼尾, 眼影, 遮瑕, 妆扮, 妆点, 壮士, 妆饰)."
FORCED = [('bianfa', '编发', '編髮', 999), ('buzhuang', '补妆', '補妝', 239), ('chuncai', '蠢才', '蠢才', 200), ('chuncai', '蠢材', '蠢材', 199), ('chunse', '唇色', '唇色', 400), ('chunse', '春色', '春色', 600), ('chunse', '纯色', '純色', 599), ('chunzhao', '春招', '春招', 600), ('fashi', '发式', '髮式', 400), ('fashi', '发饰', '髮飾', 479), ('fashi', '法事', '法事', 478), ('fendiye', '粉底液', '粉底液', 600), ('huazhuang', '化装', '化裝', 600), ('luozhuang', '裸妆', '裸妝', 185), ('panfa', '盘发', '盤發', 372), ('toushi', '头饰', '頭飾', 600), ('toushi', '投师', '投師', 200), ('toushi', '投石', '投石', 400), ('tuozhuang', '脱妆', '脫妝', 400), ('xiezhao', '斜照', '斜照', 400), ('yanwei', '烟味', '煙味', 600), ('yanwei', '眼尾', '眼尾', 599), ('yanying', '眼影', '眼影', 991), ('zhexia', '遮瑕', '遮瑕', 600), ('zhuangban', '妆扮', '妝扮', 400), ('zhuangdian', '妆点', '妝點', 400), ('zhuangshi', '壮士', '壯士', 479), ('zhuangshi', '妆饰', '妝飾', 200)]
# (pinyin, word) -> the traditional weight of a reweight whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = []
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (), 'tc': ()}


class DailyDazhaoWordsTests(unittest.TestCase):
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
        for pinyin, word in (("dazhao", "大招"), ("xiaozhao", "小招"), ("wuzhao", "无招"), ("youzhao", "有招"),
                             ("biedazhao", "憋大招"), ("fangdazhao", "放大招"), ("yongdazhao", "用大招"),
                             ("wuzhaoshengyouzhao", "无招胜有招"), ("jianzhao", "见招"), ("chaizhao", "拆招"),
                             ("dingzhuang", "定妆"), ("shizhuang", "试妆")):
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
