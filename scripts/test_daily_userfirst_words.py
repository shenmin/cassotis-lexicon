"""First words of their keys by the user's hand (2026-12-18): keys whose first word without a context the user named, each one above the word that was first."""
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
HEADER_FORCED = "# Weighted anew on 2026-12-18: first words of their keys by the user's hand, each one above the word that was first (语气, 无疑, 我有, 幸好, 独自, 不再, 刚一, 简短, 伸手, 示意, 望向, 转向, 不懂, 捕获, 都将, 耳机, 勾起, 海面, 回望, 近九, 落下, 面向, 眯起, 脑中, 牵着, 轻敌, 秋夜, 入职, 谁知, 消散, 消失, 一改, 异国, 一向, 一行, 有句, 原定, 债券, 只觉, 嘱咐, 以下, 按你, 调到, 向他, 向她, 密钥, 哪位)."
FORCED = [('yuqi', '语气', '語氣', 1001), ('wuyi', '无疑', '無疑', 842), ('woyou', '我有', '我有', 1001), ('xinghao', '幸好', '幸好', 701), ('duzi', '独自', '獨自', 1009), ('buzai', '不再', '不再', 900), ('gangyi', '刚一', '剛一', 413), ('jianduan', '简短', '簡短', 806), ('shenshou', '伸手', '伸手', 1001), ('shiyi', '示意', '示意', 522), ('wangxiang', '望向', '望向', 702), ('zhuanxiang', '转向', '轉向', 1001), ('budong', '不懂', '不懂', 1001), ('buhuo', '捕获', '捕獲', 824), ('doujiang', '都将', '都將', 1001), ('erji', '耳机', '耳機', 930), ('gouqi', '勾起', '勾起', 1001), ('haimian', '海面', '海面', 1001), ('huiwang', '回望', '回望', 1001), ('jinjiu', '近九', '近九', 282), ('laxia', '落下', '落下', 836), ('mianxiang', '面向', '面向', 991), ('miqi', '眯起', '眯起', 282), ('naozhong', '脑中', '腦中', 601), ('qianzhe', '牵着', '牽著', 282), ('qingdi', '轻敌', '輕敵', 499), ('qiuye', '秋夜', '秋夜', 601), ('ruzhi', '入职', '入職', 1001), ('shuizhi', '谁知', '誰知', 1001), ('xiaosan', '消散', '消散', 996), ('xiaoshi', '消失', '消失', 1020), ('yigai', '一改', '一改', 750), ('yiguo', '异国', '異國', 701), ('yixiang', '一向', '一向', 421), ('yixing', '一行', '一行', 1001), ('youju', '有句', '有句', 330), ('yuanding', '原定', '原定', 810), ('zhaiquan', '债券', '債券', 928), ('zhijue', '只觉', '只覺', 282), ('zhufu', '嘱咐', '囑咐', 972), ('yixia', '以下', '以下', 1037), ('anni', '按你', '按你', 822), ('tiaodao', '调到', '調到', 601), ('xiangta', '向他', '向他', 702), ('xiangta', '向她', '向她', 701), ('miyao', '密钥', '密鑰', 340), ('nawei', '哪位', '哪位', 699)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {('jianduan', '简短'): 790, ('qianzhe', '牵着'): 553, ('qingdi', '轻敌'): 422, ('yigai', '一改'): 787, ('yixiang', '一向'): 606, ('youju', '有句'): 280, ('zhaiquan', '债券'): 922, ('zhufu', '嘱咐'): 967}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = [('anni', '按你'), ('duzi', '独自'), ('gouqi', '勾起'), ('huiwang', '回望'), ('laxia', '落下'), ('miyao', '密钥'), ('shenshou', '伸手'), ('tiaodao', '调到'), ('xiaoshi', '消失'), ('yixing', '一行'), ('zhuanxiang', '转向')]
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (('yuqi', '语气', '预期'), ('wuyi', '无疑', '五一'), ('woyou', '我有', '我又'), ('xinghao', '幸好', '型号'), ('duzi', '独自', '肚子'), ('buzai', '不再', '不在'), ('gangyi', '刚一', '刚毅'), ('jianduan', '简短', '间断'), ('nawei', '那位', '哪位'), ('shenshou', '伸手', '深受'), ('shiyi', '示意', '十一'), ('wangxiang', '望向', '妄想'), ('zhuanxiang', '转向', '专项'), ('budong', '不懂', '不动'), ('buhuo', '捕获', '补货'), ('doujiang', '都将', '豆浆'), ('erji', '耳机', '二级'), ('gouqi', '勾起', '枸杞'), ('haimian', '海面', '海绵'), ('huiwang', '回望', '会忘'), ('jinjiu', '近九', '禁酒'), ('laxia', '落下', '拉下'), ('mianxiang', '面向', '面相'), ('miqi', '眯起', '米奇'), ('miyao', '密钥', '迷药'), ('naozhong', '脑中', '闹钟'), ('qianzhe', '牵着', '前者'), ('qingdi', '轻敌', '情敌'), ('qiuye', '秋夜', '秋叶'), ('ruzhi', '入职', '乳汁'), ('shuizhi', '谁知', '水质'), ('xiangta', '向他', '像他'), ('xiangta', '向她', '像他'), ('xiaosan', '消散', '小三'), ('xiaoshi', '消失', '小时'), ('yigai', '一改', '一概'), ('yiguo', '异国', '移过'), ('yixiang', '一向', '一项'), ('yixing', '一行', '异性'), ('youju', '有句', '邮局'), ('yuanding', '原定', '园丁'), ('zhaiquan', '债券', '债权'), ('zhijue', '只觉', '知觉'), ('zhufu', '嘱咐', '祝福'), ('yixia', '以下', '一下'), ('anni', '按你', '安妮'), ('tiaodao', '调到', '跳到'), ('xiangta', '向他', '向她')), 'tc': (('yuqi', '語氣', '預期'), ('wuyi', '無疑', '五一'), ('woyou', '我有', '我又'), ('xinghao', '幸好', '型號'), ('duzi', '獨自', '肚子'), ('buzai', '不再', '不在'), ('gangyi', '剛一', '剛毅'), ('jianduan', '簡短', '間斷'), ('nawei', '那位', '哪位'), ('shenshou', '伸手', '深受'), ('shiyi', '示意', '十一'), ('wangxiang', '望向', '妄想'), ('zhuanxiang', '轉向', '專項'), ('budong', '不懂', '不動'), ('buhuo', '捕獲', '補貨'), ('doujiang', '都將', '豆漿'), ('erji', '耳機', '二級'), ('gouqi', '勾起', '枸杞'), ('haimian', '海面', '海綿'), ('huiwang', '回望', '會忘'), ('jinjiu', '近九', '禁酒'), ('laxia', '落下', '拉下'), ('mianxiang', '面向', '面相'), ('miqi', '眯起', '米奇'), ('miyao', '密鑰', '迷藥'), ('naozhong', '腦中', '鬧鐘'), ('qianzhe', '牽著', '前者'), ('qingdi', '輕敵', '情敵'), ('qiuye', '秋夜', '秋葉'), ('ruzhi', '入職', '乳汁'), ('shuizhi', '誰知', '水質'), ('xiangta', '向他', '像他'), ('xiangta', '向她', '像他'), ('xiaosan', '消散', '小三'), ('xiaoshi', '消失', '小時'), ('yigai', '一改', '一概'), ('yiguo', '異國', '移過'), ('yixiang', '一向', '一項'), ('yixing', '一行', '異性'), ('youju', '有句', '郵局'), ('yuanding', '原定', '園丁'), ('zhaiquan', '債券', '債權'), ('zhijue', '只覺', '知覺'), ('zhufu', '囑咐', '祝福'), ('yixia', '以下', '一下'), ('anni', '按你', '安妮'), ('tiaodao', '調到', '跳到'), ('yixiang', '一向', '已向'), ('xiangta', '向他', '向她'))}
# Entries taken out (a wrong word or form): (pinyin, sc, tc); none of the generated files holds them again.
REMOVED = ()
# Those a source gives: the builder leaves them out of it (manifests/removed_entries.tsv).
REMOVED_SOURCES = ()
# Words read anew by their meaning: (sc, tc, old key, new key), the keys without apostrophes.
READINGS = ()
# Paths that hold such a word in the sense of its old reading (sc, tc, the word's old key): they keep it.
KEPT_PATHS = ()


class DailyUserfirstWordsTests(unittest.TestCase):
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
