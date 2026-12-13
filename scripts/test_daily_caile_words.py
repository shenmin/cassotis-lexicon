"""Words of 2026-12-01: the user's words and their kinds: a verb or an adjective before 了, a numeral before 帧, a word
before 图 and before 包, 白 before a verb of what was done in vain, 好 before a verb of what is easy to do, and a verb
before 好, 的 and 得. The user: "日常库添加：裁（cai）了（le）、栽（zai）了、蔫了、强了、弱了、冒了、尾帧、首尾帧、大图、小图、强图、
色图、旧包、新包、粘包、白跑、白看、白写、白玩、白做、白弄、白相、白去、白来、白上、白下、白开、白挨、好做、好干、传（chuan）好、折月亮
（专有名词）、填的、回复了、改成了、……"; 折月亮 is a word of the proper-noun layer (manifests/vertical/proper_nouns.tsv).
Words of the families' keys at an import weight are weighted anew. Weighted as test_daily_wohen_words (occurrences
where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one
that its first character ends); a word stays under every more frequent word of its key."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': "# Everyday words, 2026-12-01, the more frequent ones: the user's 裁了, 栽了, 蔫了, 强了, 弱了, 冒了, 尾帧, 首尾帧, 大图, 小图, 强图, 色图, 旧包, 新包, 粘包, 白跑, 白看, 白写, 白玩, 白做, 白弄, 白相, 白去, 白来, 白上, 白下, 白开, 白挨, 好做, 好干, 传好, 填的, 回复了 and 改成了, and their kinds the lexicon lacked: verbs and adjectives before 了 (学了, 取了, 娶了, 背了, 慌了, 乱了, 愣了, 懵了), numerals before 帧 (两帧), words before 图 (下图, 读图, 识图, 全图, 出图, 详图, 热图, 切图) and before 包 (纸包, 空包, 女包, 整包, 菜包), 白 before a verb of what was done in vain (白等, 白练, 白给, 白说, 白学, 白捡), 好 before a verb of what is easy to do (好卖, 好找, 好考, 好买, 好懂, 好管), and verbs before 好 (讲好, 练好, 吃好, 煮好, 记好, 泡好) and before 的 and 得 (等的, 存的, 飞的, 装的, 卖得, 录得, 喝得); weighted by the general text where they stand as words (600, 400 or 200 at 30, 10 or 3 occurrences per 100 million characters, the user's words 200 at least), above a word of their key only where they are three times as frequent or everyday conversation (LCCC) decides; 白跑 above 白袍 and 白相 above the place name 柏乡 by everyday use, 尾帧 above the place name 韦镇; 要了, 年了 and 恢复了, which stood first on their keys as a pair or a phrase the batch's words would have pushed down (no word, so no choice with a context could take them), and 回复了 just above 恢复了 by everyday conversation (without a context the page keeps 恢复了 first); 愣了 under 冷了, 白下 under 白瞎, and 好关 and 好管 under 好官 far enough for the page to keep the everyday word first, and 逗了 under 逗乐 far enough for the short promotion table to leave 逗乐 first.", 'less': '# Everyday words, 2026-12-01, the less frequent ones (verbs and adjectives before 了, words around 帧, words before 图 and 包, 白 before a verb, 好 before a verb of what is easy to do, and verbs before 好, 的 and 得 that the general text seldom writes), by the same weights; words the general text seldom writes as words at 2 or below, 好送 at 0 under 好怂, which everyday conversation writes 5.5 times as often.'}
SIZES = {'common': 393, 'less': 253}
REQUESTED = ['裁了', '栽了', '蔫了', '强了', '弱了', '冒了', '尾帧', '首尾帧', '大图', '小图', '强图', '色图', '旧包', '新包', '粘包', '白跑', '白看', '白写', '白玩', '白做', '白弄', '白相', '白去', '白来', '白上', '白下', '白开', '白挨', '好做', '好干', '传好', '填的', '回复了', '改成了']
HEADER_FORCED = "# Weighted anew on 2026-12-01: the words of the batch's keys at an import weight by the general text (见了, 视图, 犯了, 游乐, 珍宝, 师徒, 仕途, 善的, 分了, 备好, 请了, 使徒, 谥号, 白河, 包好, 摆正, 定好, 豪气, 服了, 弄了, 交好, 拜读, 战壕, 沾了, 示好, 稳了, 白烟, 搭好); 服了, 见了, 白瞎, 好气, 师徒 and 仕途 above a word of their key by everyday conversation (服了 above 付了, 见了 above 建了, 白瞎 above the batch's 白下, 好气 above 浩气, 师徒 and 仕途 above 视图); 手包 and 收报 above 首保, 手包 first (the general text writes 收报, a closing price of financial news, 2.7 times as often, everyday conversation 手包 68 times as often); and the brand 都乐, in its own row, under the batch's 逗了 (everyday conversation writes 逗了 125 times as often)."
FORCED = [('doule', '都乐', '都樂', 60), ('baidu', '拜读', '拜讀', 111), ('baifu', '白腹', '白腹', 200), ('baihe', '白河', '白河', 241), ('baiji', '败绩', '敗績', 897), ('bailai', '百来', '百來', 400), ('baipao', '白袍', '白袍', 400), ('baishou', '百兽', '百獸', 400), ('baixia', '白瞎', '白瞎', 400), ('baiyan', '白烟', '白煙', 600), ('baizheng', '摆正', '擺正', 600), ('baohao', '包好', '包好', 600), ('beihao', '备好', '備好', 600), ('cadi', '擦地', '擦地', 400), ('chuanhao', '串号', '串號', 400), ('dahao', '搭好', '搭好', 279), ('daohao', '盗号', '盜號', 400), ('dinghao', '定好', '定好', 600), ('dinghao', '订好', '訂好', 400), ('dinghao', '顶好', '頂好', 200), ('fanle', '犯了', '犯了', 579), ('fenle', '分了', '分了', 600), ('fuhao', '负号', '負號', 399), ('fule', '服了', '服了', 701), ('guaile', '拐了', '拐了', 400), ('hanle', '含了', '含了', 400), ('haomai', '号脉', '號脈', 200), ('haoqi', '好气', '好氣', 400), ('haoqi', '浩气', '浩氣', 399), ('haoqi', '豪气', '豪氣', 600), ('haoshou', '号手', '號手', 199), ('jianle', '见了', '見了', 701), ('jiaohao', '交好', '交好', 519), ('jiede', '杰德', '傑德', 254), ('nongle', '弄了', '弄了', 600), ('qiangle', '呛了', '嗆了', 200), ('qingle', '请了', '請了', 294), ('shande', '善的', '善的', 600), ('shihao', '示好', '示好', 599), ('shihao', '谥号', '諡號', 600), ('shitu', '仕途', '仕途', 599), ('shitu', '使徒', '使徒', 597), ('shitu', '师徒', '師徒', 600), ('shitu', '视图', '視圖', 598), ('shoubao', '手包', '手包', 400), ('shoubao', '收报', '收報', 399), ('songle', '耸了', '聳了', 200), ('wenle', '稳了', '穩了', 419), ('xide', '熙德', '熙德', 200), ('xiele', '泄了', '洩了', 400), ('yanle', '宴乐', '宴樂', 277), ('youle', '游乐', '遊樂', 600), ('zhanhao', '战壕', '戰壕', 279), ('zhanle', '沾了', '沾了', 600), ('zhenbao', '珍宝', '珍寶', 600), ('zhenchang', '镇场', '鎮場', 200), ('zhenghao', '正号', '正號', 198)]
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = [('doule', '都乐')]
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# (pinyin, word) -> a row's traditional weight where it gives one: 爆了 takes 664 there since 2026-12-02 (飽了 first in
# traditional, 爆了 in simplified).
TC_WEIGHTS = {(pinyin, sc): weight for (pinyin, sc, _tc), weight in builder._parse_curated_tc_fixed_weights(
    (ROOT / "manifests/curated_daily_supplement_phrases.tsv").read_bytes()).items()}


def variant_weight(row, index):
    return TC_WEIGHTS.get((row[0], row[1]), row[3]) if index == 2 else row[3]
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {"sc": (("baipao", "白跑", "白袍"), ("baixiang", "白相", "柏乡"), ("shoubao", "手包", "收报"),
                  ("shoubao", "收报", "首保"), ("weizhen", "尾帧", "韦镇")),
           "tc": (("baipao", "白跑", "白袍"), ("baixiang", "白相", "柏鄉"), ("shoubao", "手包", "收報"),
                  ("shoubao", "收報", "首保"), ("weizhen", "尾幀", "韋鎮"))}


class DailyCaileWordsTests(unittest.TestCase):
    def test_blocks(self):
        for group, header in HEADERS.items():
            rows = block(header)
            self.assertEqual(SIZES[group], len(rows), group)
            self.assertEqual({"exact_rank_no_contains"}, {row[4] for row in rows}, group)
        self.assertEqual(len(ROWS), len({(row[0], row[1]) for row in ROWS}))
        texts = {row[1] for row in ROWS} | {row[1] for row in FORCED}
        for word in REQUESTED:
            self.assertIn(word, texts, word)
        forced = block(HEADER_FORCED)
        self.assertEqual({"exact_rank"}, {row[4] for row in forced})
        self.assertEqual({row[:4] for row in FORCED if row[:2] not in IN_PLACE}, {tuple(row[:4]) for row in forced})
        lines = [line.split("\t") for line in (ROOT / "manifests/curated_daily_supplement_phrases.tsv").read_text(
            encoding="utf-8").splitlines() if line and not line.startswith("#")]
        for pinyin, sc, tc, weight in FORCED:
            if (pinyin, sc) not in IN_PLACE:
                continue
            own = [fields for fields in lines if len(fields) == 5 and fields[0] == sc and fields[3] == pinyin
                   and fields[4].startswith("exact_rank")]
            self.assertEqual([[sc, tc, f"{weight / 1000:.3f}", pinyin]], [fields[:4] for fields in own], sc)

    def test_kinds(self):
        for pinyin, sc, tc, _weight in ROWS + tuple(row[:4] for row in FORCED):
            self.assertIn(len(sc), (2, 3), sc)
            self.assertEqual(len(sc), len(tc), sc)
            self.assertNotIn("'", pinyin)
        keys = {(row[0], row[1]) for row in ROWS + tuple(FORCED)}
        # Readings the user gave and readings by the meaning: 裁 cai, 栽 zai, 传 chuan, 粘 zhan of sticking packets,
        # 相 xiang of 白相 (to play), 干 gan of doing, 弹 tan of playing, 了 le, 的 de.
        for pinyin, word in (("caile", "裁了"), ("zaile", "栽了"), ("chuanhao", "传好"), ("zhanbao", "粘包"),
                             ("baixiang", "白相"), ("haogan", "好干"), ("haotan", "好弹"), ("shouweizhen", "首尾帧"),
                             ("huifule", "回复了"), ("gaichengle", "改成了"), ("tiande", "填的"),
                             ("yaole", "要了"), ("nianle", "年了"), ("huifule", "恢复了")):
            self.assertIn((pinyin, word), keys)

    def test_by_hand(self):
        for variant, pairs in BY_HAND.items():
            weight = {key: int(fields[0]) for key, fields in read_rows(f"dict_clean_{variant}.txt").items()}
            for pinyin, upper, lower in pairs:
                self.assertGreater(weight[(pinyin, upper)], weight[(pinyin, lower)], (variant, upper, lower))

    def test_proper_noun(self):
        listed = [line.split("\t") for line in (ROOT / "manifests/vertical/proper_nouns.tsv").read_text(
            encoding="utf-8").splitlines() if line and not line.startswith("#")]
        self.assertIn(["折月亮", "折月亮", "0.76", "zheyueliang"], listed)
        for variant in ("sc", "tc"):
            rows = read_rows(f"dict_clean_{variant}.txt")
            self.assertEqual("490", rows[("zheyueliang", "折月亮")][0])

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
        tc_fixed = builder._parse_curated_tc_fixed_weights(
            (ROOT / "manifests/curated_daily_supplement_phrases.tsv").read_bytes())
        builder._inject_curated_daily_post_rank_exact_entries(*maps, exact, tc_fixed_weights=tc_fixed)
        for index, mapping in enumerate(maps, 1):
            self.assertEqual({(row[0], row[index]): variant_weight(row, index) for row in ROWS}, mapping)

    def test_generated_entries_and_prior(self):
        for index, variant in enumerate(("sc", "tc"), 1):
            rows = read_rows(f"dict_clean_{variant}.txt")
            prior = read_rows(f"dict_completion_prior_{variant}.txt")
            for row in ROWS:
                self.assertEqual([str(variant_weight(row, index)), "no_contains"], rows[(row[0], row[index])])
                self.assertEqual(count_prior(variant, (row[0], row[index]), strings=True), prior[(row[0], row[index])])
            for row in FORCED:
                self.assertEqual(str(row[3]), rows[(row[0], row[index])][0])


if __name__ == "__main__":
    unittest.main()
