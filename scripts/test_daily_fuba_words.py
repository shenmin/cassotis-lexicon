"""Words of 2026-12-06: the user's 付吧, 交吧, 缴吧, 教吧, 投吧, 偷吧, 入吧, 进吧, 紧吧 and 生吧, and 生呗, 付呗, 交呗, 教呗 and 投呗 (the user: "帮我再加：几帧、付吧、交吧、缴吧、……", then "投吧、偷吧、入吧、进吧、紧吧、生吧、生呗、付呗、交呗、教呗、教吧、投呗、……"), and 自营店, 隔了, 说话间, 这该, 那该, 加好了, 双库, 单库, 再停, 换过去, 接在, 安顿好, 总花费, 主轨道, 独占性, 意象化, 主路由, 调弱, 调强, 如有, 连入, 连出, 刷回, 横跳, 竖跳, 顶了, 自部署, 做低, 做高, 做强, 做弱, 搬去, 搬上, 搬下, 拟好, 挽手臂 and 那就把 (the user: "再加一批：自营店、隔了、说话间、……、挽手臂、那就把、……"; 调弱 and 调强 read tiao), the words of their keys the lexicon lacked and the families of both lists; 几帧, asked for again, above the other words of jizhen. Words of the keys at an import weight are weighted anew; the phrases the new words took off their keys' pages go in beside them by the same counts; 调高, 调低, 调大, 调小, 调快, 调慢, 调暗 and 调亮 read tiao, and their diao rows are taken out. Weighted as test_daily_pei_words (occurrences where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one that its first character ends); a word stays under every more frequent word of its key."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': "# Everyday words, 2026-12-06, the more frequent ones: the user's 付吧, 交吧, 缴吧, 教吧, 投吧, 偷吧, 入吧, 进吧, 紧吧 and 生吧, and 生呗, 付呗, 交呗, 教呗 and 投呗, and 自营店, 隔了, 说话间, 这该, 那该, 加好了, 双库, 单库, 再停, 换过去, 接在, 安顿好, 总花费, 主轨道, 独占性, 意象化, 主路由, 调弱, 调强, 如有, 连入, 连出, 刷回, 横跳, 竖跳, 顶了, 自部署, 做低, 做高, 做强, 做弱, 搬去, 搬上, 搬下, 拟好, 挽手臂 and 那就把, with the words of their keys the lexicon lacked (叫吧, 叫呗), a verb or an adjective of one character before 吧 or 呗 (走呗, 买吧, 贵吧), words of paying (付完, 缴了), of repositories and databases (主库, 分库分表), of a program's parts and routers (主线程, 子域名, 旁路由), totals (总开销, 总耗时), 自X and deploying (自托管, 本地部署), X性 and X化 (排他性, 可视化), 调X read tiao and 做X (调高, 调亮, 做深), moving and switching (搬回去, 切过去, 改回来), X好了 (配好了, 安排好了), X间 (交谈间), 这该, 那该 and 那就 phrases (那该怎么办, 那就先), 隔, 顶, 横跳 and 挽 phrases (隔一天, 顶住了, 反复横跳, 挽着手臂), photos (路透照) and 如有 phrases (如有需要), weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-06, the less frequent ones (a verb or an adjective of one character before 吧 or 呗; words of paying, of software, 调X and 做X, moving and switching, X好了, X间 and the like), that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 218, 'less': 390}
REQUESTED = ['付吧', '交吧', '缴吧', '投吧', '偷吧', '入吧', '进吧', '紧吧', '生吧', '生呗', '付呗', '交呗', '教呗', '教吧', '投呗', '自营店', '隔了', '说话间', '这该', '那该', '加好了', '双库', '单库', '再停', '换过去', '接在', '安顿好', '总花费', '主轨道', '独占性', '意象化', '主路由', '调弱', '调强', '如有', '连入', '连出', '刷回', '横跳', '竖跳', '顶了', '自部署', '做低', '做高', '做强', '做弱', '搬去', '搬上', '搬下', '拟好', '挽手臂', '那就把']
REQUESTED_KEYS = (('fuba', '付吧'), ('jiaoba', '交吧'), ('jiaoba', '缴吧'), ('touba', '投吧'), ('touba', '偷吧'), ('ruba', '入吧'), ('jinba', '进吧'), ('jinba', '紧吧'), ('shengba', '生吧'), ('shengbei', '生呗'), ('fubei', '付呗'), ('jiaobei', '交呗'), ('jiaobei', '教呗'), ('jiaoba', '教吧'), ('toubei', '投呗'), ('ziyingdian', '自营店'), ('gele', '隔了'), ('shuohuajian', '说话间'), ('zhegai', '这该'), ('nagai', '那该'), ('jiahaole', '加好了'), ('shuangku', '双库'), ('danku', '单库'), ('zaiting', '再停'), ('huanguoqu', '换过去'), ('jiezai', '接在'), ('andunhao', '安顿好'), ('zonghuafei', '总花费'), ('zhuguidao', '主轨道'), ('duzhanxing', '独占性'), ('yixianghua', '意象化'), ('zhuluyou', '主路由'), ('tiaoruo', '调弱'), ('tiaoqiang', '调强'), ('ruyou', '如有'), ('lianru', '连入'), ('lianchu', '连出'), ('shuahui', '刷回'), ('hengtiao', '横跳'), ('shutiao', '竖跳'), ('dingle', '顶了'), ('zibushu', '自部署'), ('zuodi', '做低'), ('zuogao', '做高'), ('zuoqiang', '做强'), ('zuoruo', '做弱'), ('banqu', '搬去'), ('banshang', '搬上'), ('banxia', '搬下'), ('nihao', '拟好'), ('wanshoubi', '挽手臂'), ('najiuba', '那就把'))
HEADER_FORCED = "# Weighted anew on 2026-12-06: the user's 几帧 above the other words of its key, 盯了 under 顶了 and 叮了 by the counts, and the words of the batch's keys at an import weight by the general text (盯了, 几帧, 半开, 富平, 干贝, 江北, 结巴, 借出, 戒除, 拍背, 手把, 万把, 作案, 做市)."
FORCED = [('dingle', '盯了', '盯了', 636), ('jizhen', '几帧', '幾幀', 156), ('bankai', '半开', '半開', 600), ('fuping', '富平', '富平', 510), ('ganbei', '干贝', '乾貝', 400), ('jiangbei', '江北', '江北', 998), ('jieba', '结巴', '結巴', 400), ('jiechu', '借出', '借出', 578), ('jiechu', '戒除', '戒除', 579), ('paibei', '拍背', '拍背', 400), ('shouba', '手把', '手把', 279), ('wanba', '万把', '萬把', 400), ('zuoan', '作案', '作案', 924), ('zuoshi', '做市', '做市', 183)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = [('jizhen', '几帧')]
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (('jizhen', '几帧', '急诊'), ('dingle', '顶了', '叮了'), ('dingle', '叮了', '盯了')), 'tc': (('jizhen', '幾幀', '急診'), ('dingle', '頂了', '叮了'), ('dingle', '叮了', '盯了'))}
# Entries taken out (a wrong word or form): (pinyin, sc, tc); none of the generated files holds them again.
REMOVED = (('diaogao', '调高', '調高'), ('diaodi', '调低', '調低'), ('diaoda', '调大', '調大'), ('diaoxiao', '调小', '調小'), ('diaokuai', '调快', '調快'), ('diaoman', '调慢', '調慢'), ('diaoan', '调暗', '調暗'), ('diaoliang', '调亮', '調亮'))
# Those a source gives: the builder leaves them out of it (manifests/removed_entries.tsv).
REMOVED_SOURCES = ()


class DailyFubaWordsTests(unittest.TestCase):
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
            self.assertIn(len(sc), (2, 3, 4, 5, 6), sc)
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
