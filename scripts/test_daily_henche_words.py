"""Words of 2026-12-03: the user's words and their kinds: an adverb, a modal or a pronoun before 扯 (很扯, 挺扯, 又扯,
还扯 read haiche, 来扯), 才 before a verb (才弄, 才搞), an adverb or a modal before 弄 and 搞, and a pronoun, an adverb or
a modal before 接 (你接, 他接), and a pronoun before a verb of one character (你听, 他走, 她笑). The user: "日常库继续添加：
很扯、来扯、挺扯、又扯、还（hai）扯、才弄、才搞、……", "还有：你接、我接、她接、他接、" and "还有：你听、我听、他听、她听、你走、他走、
她走、你笑、我笑、她笑、他笑、你法、我法", and "wobei首选“我被”" (被 after a pronoun). Words of the families' keys at an import weight are weighted anew.
Weighted as test_daily_caile_words (occurrences where the word is no part of a longer dictionary word, nor before one
that its last character begins, nor after one that its first character ends); a word stays under every more frequent
word of its key. 他汀, a class of drugs (the user's, 2026-12-04: "医学药物层加上：他汀"), is a word of the medicine layer's
curated list at the weight the build gives the list's words of two characters; the general text holds it 1,360 times,
so it is no catalogue term."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': "# Everyday words, 2026-12-03, the more frequent ones: the user's 很扯, 来扯, 挺扯, 又扯, 还扯 (read haiche), 才弄, 才搞, 你接, 我接, 她接, 他接, 你听, 我听, 他听, 她听, 你走, 他走, 她走, 你笑, 我笑, 她笑, 他笑, 你法, 我法 and 我被, and their kinds the lexicon lacked: adverbs, modals and pronouns before 扯, 才 before a verb, adverbs and modals before 弄, 搞 and 接, and pronouns before a verb or 被, weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often (你猜 above 尼采, 我放 above 卧房, 我留 above 涡流); the user's words above a word of their key that both corpora write less often (他笑 above 他小 and 她小, 她接 above 她借).", 'less': '# Everyday words, 2026-12-03, the less frequent ones (adverbs, modals and pronouns before 扯, 才 before a verb, adverbs and modals before 弄, 搞 and 接, and pronouns before a verb that the general text seldom writes), by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 192, 'less': 706}
REQUESTED = ['很扯', '来扯', '挺扯', '又扯', '还扯', '才弄', '才搞', '你接', '我接', '她接', '他接', '你听', '我听', '他听', '她听', '你走', '他走', '她走', '你笑', '我笑', '她笑', '他笑', '你法', '我法', '我被']
HEADER_FORCED = "# Weighted anew on 2026-12-03: the words of the batch's keys at an import weight by the general text (安打, 暗河, 暗灰, 安庆, 暗箱, 彩车, 彩铅, 菜汤, 菜油, 财主, 踩住, 会车, 你抄, 你超, 泥灰, 你借, 逆水, 睡饱, 水肺, 水痕, 水化, 水花, 水纹, 水螅, 他搬, 她搬, 塔防, 他讲, 他借, 踏雪, 塔影, 他坐, 她坐, 我抄, 我超, 卧房, 我借, 仙界, 译介, 暂代, 攒动); 他借 at 401, just above the user's 他接."
FORCED = [('anda', '安打', '安打', 600), ('anhe', '暗河', '暗河', 167), ('anhui', '暗灰', '暗灰', 200), ('anqing', '安庆', '安慶', 1000), ('anxiang', '暗箱', '暗箱', 107), ('caiche', '彩车', '彩車', 400), ('caiqian', '彩铅', '彩鉛', 600), ('caitang', '菜汤', '菜湯', 400), ('caiyou', '菜油', '菜油', 322), ('caizhu', '财主', '財主', 600), ('caizhu', '踩住', '踩住', 400), ('huiche', '会车', '會車', 279), ('nichao', '你抄', '你抄', 199), ('nichao', '你超', '你超', 200), ('nihui', '泥灰', '泥灰', 199), ('nijie', '你借', '你借', 200), ('nishui', '逆水', '逆水', 354), ('shuibao', '睡饱', '睡飽', 818), ('shuifei', '水肺', '水肺', 400), ('shuihen', '水痕', '水痕', 400), ('shuihua', '水化', '水化', 599), ('shuihua', '水花', '水花', 600), ('shuiwen', '水纹', '水紋', 24), ('shuixi', '水螅', '水螅', 279), ('taban', '他搬', '他搬', 400), ('taban', '她搬', '她搬', 200), ('tafang', '塔防', '塔防', 200), ('tajiang', '他讲', '他講', 600), ('tajie', '他借', '他借', 401), ('taxue', '踏雪', '踏雪', 279), ('taying', '塔影', '塔影', 400), ('tazuo', '他坐', '他坐', 400), ('tazuo', '她坐', '她坐', 200), ('wochao', '我抄', '我抄', 199), ('wochao', '我超', '我超', 200), ('wofang', '卧房', '臥房', 399), ('wojie', '我借', '我借', 400), ('xianjie', '仙界', '仙界', 600), ('yijie', '译介', '譯介', 279), ('zandai', '暂代', '暫代', 200), ('zandong', '攒动', '攢動', 600)]
# (pinyin, word) -> the traditional weight of a reweight whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = []
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (), 'tc': ()}


class DailyHencheWordsTests(unittest.TestCase):
    def test_medicine_word(self):
        medicine = (ROOT / "manifests/vertical/medicine.tsv").read_text(encoding="utf-8").splitlines()
        self.assertIn("他汀\t他汀\t0.84\ttating", medicine)
        catalogue = (ROOT / "manifests/medicine_catalogue_terms.tsv").read_text(encoding="utf-8").splitlines()
        self.assertNotIn("他汀\t他汀", catalogue)
        for variant in ("sc", "tc"):
            # The weight of the list's words of two characters (_cap_medicine_vertical_weight); the layer's prior.
            self.assertEqual(["460"], read_rows(f"dict_clean_{variant}.txt")[("tating", "他汀")])
            self.assertEqual(["12", "0", "0", "1", "226", "3", "0"],
                             read_rows(f"dict_completion_prior_{variant}.txt")[("tating", "他汀")])
        self.assertEqual(460, builder._cap_medicine_vertical_weight(1000, "他汀", "project-curated-vertical-medicine"))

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
            self.assertEqual(2, len(sc), sc)
            self.assertEqual(len(sc), len(tc), sc)
            self.assertNotIn("'", pinyin)
        keys = {(row[0], row[1]) for row in ROWS + tuple(FORCED)}
        # The user's reading of 还扯 (hai), and the requested words under their keys.
        for pinyin, word in (("henche", "很扯"), ("laiche", "来扯"), ("tingche", "挺扯"), ("youche", "又扯"),
                             ("haiche", "还扯"), ("cainong", "才弄"), ("caigao", "才搞"), ("nijie", "你接"),
                             ("wojie", "我接"), ("tajie", "她接"), ("tajie", "他接"), ("nifa", "你法"),
                             ("wofa", "我法"), ("tazou", "她走"), ("taxiao", "他笑"), ("wobei", "我被")):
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
