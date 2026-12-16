"""Words of 2026-12-02 (the user's): 三者险, 远路 and 加读音, and 非得 under feide as it is said, above 飞的 and 飞得; baole
gives 爆了 first in simplified text and 飽了 in Taiwan's, by each script's usage. The user: "feide：非得，加读音，更高权重；
doule，第一个给逗乐；baole，我觉得应该反过来，简体首选“爆了”，繁体首选“饱了”，按照两岸简繁体文化用法" and "日常库再帮我添加：三者险、
远路、加读音". 爆了's row (of the batch of 2026-12-01) gives its traditional weight in a sixth column, which the build
reads for the fixed weight rows (_parse_curated_tc_fixed_weights); doule keeps 逗乐 first as it was. 优思弗, a drug's
brand name (the user's: "医学（药品）层添加：优思弗"), is a word of the medicine layer's curated list, and a catalogue term
of it: the general text holds it fewer than 50 times, so it is a candidate typed in full, never a completion.
Then the user's 花完, 加把劲, 使把劲, 努把力, 加把油 and 使使劲 and their kinds ("日常库添加：花完、加把劲、……" and "还有：使把
劲、努把力、加把油、使使劲、……；这一类"): a verb before 完 of what is done to the end, and a verb before 把劲, 把力 or 把油 (or
doubled before 劲, 力 and 油) of trying harder, weighted as test_daily_caile_words, the less frequent ones in a block of
their own; the words of their keys at an import weight are weighted anew (画完 above 花完). Then the kinds filled out
("V把N，VVN，这几套词尽量补足"): a verb, 把 as a measure word and a noun (洗把脸), a verb doubled before its object (散散心),
and the user's 你爱, 他爱 and 她爱 with the other pronouns before 爱 ("再加：你爱、他爱、她爱、……"); 开完 at 0.
Then the user's answers ("调低“你奶”，让“您爱”排第一;让“花完”排第一;要修正，“长了”两个读音都要(changle、zhangle），其他都要修
正读音"): 您爱 above 你奶 (998), 花完 above 画完 (601), 长了 under zhangle as well as changle, and 睡一觉, 一地, 撑地 and
极大地 (with its words) read by their meaning, in the overrides and wherever the generated files hold them; 异地 goes
above 一地 under yidi, and 非得 keeps feidei by a row of its own beside feide. Then "怎么着 应该加上 zenmezhao 吧？": 怎么着
under zenmezhe beside zenmezhao, each by a row of its own."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

MANIFEST = ROOT / "manifests/curated_daily_supplement_phrases.tsv"
MEDICINE = ROOT / "manifests/vertical/medicine.tsv"
CATALOGUE = ROOT / "manifests/medicine_catalogue_terms.tsv"
HEADER = "# Everyday words, 2026-12-02 (the user's):"
HEADER_LESS = "# Everyday words, 2026-12-02, the less frequent ones"
HEADER_FORCED = "# Weighted anew on 2026-12-02 by each script's usage (the user's):"
SIZES = {HEADER: 164, HEADER_LESS: 336}
REQUESTED = ("三者险", "远路", "加读音", "非得", "花完", "加把劲", "使把劲", "努把力", "加把油", "使使劲", "你爱", "他爱",
             "她爱")
# The first rows of the block, the words before the 完 family.
FIRST = (("sanzhexian", "三者险", "三者險", 400, "exact_rank_no_contains"),
        ("yuanlu", "远路", "遠路", 400, "exact_rank_no_contains"),
        ("jiaduyin", "加读音", "加讀音", 200, "exact_rank_no_contains"),
        ("feide", "非得", "非得", 601, "exact_rank_no_contains"))
ROWS = tuple(row for header in SIZES for row in block(header))
# (pinyin, word in each variant, its weight in each variant)
WEIGHTED = (("baole", "爆了", "爆了", 701, 664), ("baole", "饱了", "飽了", 700, 700),
            ("huawan", "画完", "畫完", 600, 600), ("jiaowan", "脚腕", "腳腕", 399, 399),
            ("shangwan", "赏玩", "賞玩", 369, 369), ("tuiwan", "腿弯", "腿彎", 141, 141),
            ("ninai", "你奶", "你奶", 998, 998), ("yidi", "异地", "異地", 601, 601),
            ("feidei", "非得", "非得", 483, 483), ("zenmezhao", "怎么着", "怎麼著", 716, 705))
# The order of each key in each variant, from the first word.
ORDER = {"sc": {"feide": ("非得", "飞的", "飞得"), "baole": ("爆了", "饱了", "报了", "抱了"), "yuanlu": ("原路", "远路"),
                "doule": ("逗乐", "逗了", "都乐"), "huawan": ("花完", "画完"), "jiabajin": ("加把劲",),
                "shibajin": ("使把劲",), "nubali": ("努把力",), "jiabayou": ("加把油",), "shishijin": ("使使劲",),
                "jiaowan": ("较晚", "交完", "脚腕", "教完", "浇完"), "shangwan": ("上万", "上完", "赏玩"),
                "jiangwan": ("讲完", "江湾"), "zhuwan": ("煮完", "猪湾"), "mowan": ("抹完", "磨完", "墨湾"),
                "tuiwan": ("推挽", "腿弯", "推完"), "niai": ("你爱", "溺爱"), "taai": ("他爱", "她爱"),
                "ninai": ("您爱", "你奶"), "xibalian": ("洗把脸",), "sansanxin": ("散散心",),
                "yidi": ("异地", "一地", "一滴"), "zhangle": ("涨了", "胀了", "长了"), "jidade": ("极大地",),
                "shuiyijiao": ("睡一觉",), "zenmezhe": ("怎么着",), "zenmezhao": ("怎么着",),
                "chengdi": ("称帝", "呈递", "撑地")},
         "tc": {"feide": ("非得", "飛的", "飛得"), "baole": ("飽了", "報了", "爆了", "抱了"), "yuanlu": ("原路", "遠路"),
                "doule": ("逗樂", "逗了", "都樂"), "huawan": ("花完", "畫完"), "jiabajin": ("加把勁",),
                "shibajin": ("使把勁",), "nubali": ("努把力",), "jiabayou": ("加把油",), "shishijin": ("使使勁",),
                "jiaowan": ("較晚", "交完", "腳腕", "教完", "澆完"), "shangwan": ("上萬", "上完", "賞玩"),
                "jiangwan": ("講完", "江灣"), "zhuwan": ("煮完", "豬灣"), "mowan": ("抹完", "磨完", "墨灣"),
                "tuiwan": ("推挽", "推輓", "腿彎", "推完"), "niai": ("你愛", "溺愛"), "taai": ("他愛", "她愛"),
                "ninai": ("您愛", "你奶"), "xibalian": ("洗把臉",), "sansanxin": ("散散心",),
                "yidi": ("異地", "一地", "一滴"), "zhangle": ("漲了", "長了", "脹了"), "jidade": ("極大地",),
                "shuiyijiao": ("睡一覺",), "zenmezhe": ("怎麼著",), "zenmezhao": ("怎麼著",),
                "chengdi": ("稱帝", "呈遞", "撐地")}}
# The words read anew: (wrong reading, right reading, simplified, traditional).
READ = (("shuiyijue", "shuiyijiao", "睡一觉", "睡一覺"), ("yide", "yidi", "一地", "一地"),
        ("chengde", "chengdi", "撑地", "撐地"), ("jidadi", "jidade", "极大地", "極大地"))


def manifest_lines():
    return [line.split("\t") for line in MANIFEST.read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#")]


class DailyFeideWordsTests(unittest.TestCase):
    def test_blocks(self):
        self.assertEqual(list(FIRST), block(HEADER)[:len(FIRST)])
        for header, size in SIZES.items():
            self.assertEqual(size, len(block(header)), header)
        self.assertEqual({"exact_rank_no_contains"}, {row[4] for row in ROWS})
        self.assertEqual(len(ROWS), len({(row[0], row[1]) for row in ROWS}))
        texts = {row[1] for row in ROWS}
        for word in REQUESTED:
            self.assertIn(word, texts, word)
        # 爆了 is weighted in place (below); the others in the block, in the order of the rows.
        self.assertEqual([(row[0], row[1], row[2], row[3], "exact_rank") for row in WEIGHTED if row[1] != "爆了"],
                         block(HEADER_FORCED))
        rows = [fields for fields in manifest_lines() if fields[0] == "饱了" and fields[3:4] == ["baole"]]
        self.assertEqual([["饱了", "飽了", "0.700", "baole", "exact_rank"]], rows)
        # 爆了 keeps the one row of the earlier batch, weighted in place, with its traditional weight.
        rows = [fields for fields in manifest_lines() if fields[0] == "爆了" and fields[3:4] == ["baole"]]
        self.assertEqual([["爆了", "爆了", "0.701", "baole", "exact_rank_no_contains", "0.664"]], rows)

    def test_traditional_weight_column(self):
        weights = builder._parse_curated_tc_fixed_weights(MANIFEST.read_bytes())
        # Later batches give words of their own a traditional weight as well.
        weights = {key: weight for key, weight in weights.items()
                   if key[:2] in {("baole", "爆了"), ("zenmezhao", "怎么着")}}
        self.assertEqual({("baole", "爆了", "爆了"): 664, ("zenmezhao", "怎么着", "怎麼著"): 705}, weights)
        entries, _ = builder._parse_curated_daily_phrase_entries(MANIFEST.read_bytes(), 2)
        wanted = {(row[0], row[1]) for row in WEIGHTED}
        selected = [entry for entry in entries if (entry[3], entry[0]) in wanted]
        regular, exact = builder._partition_curated_daily_post_rank_exact_entries(selected)
        self.assertFalse(regular)
        maps = ({}, {})
        builder._inject_curated_daily_post_rank_exact_entries(*maps, exact, tc_fixed_weights=weights)
        self.assertEqual({(row[0], row[1]): row[3] for row in WEIGHTED}, maps[0])
        self.assertEqual({(row[0], row[2]): row[4] for row in WEIGHTED}, maps[1])
        # Without the column a row gives both variants its weight; the column needs a fixed weight mode.
        self.assertEqual({}, builder._parse_curated_tc_fixed_weights("饱了\t飽了\t0.700\tbaole\texact_rank\n".encode()))
        with self.assertRaises(ValueError):
            builder._parse_curated_tc_fixed_weights("饱了\t飽了\t0.82\tbaole\t\t0.700\n".encode())
        # A key written with an apostrophe keeps it, as the row the weight belongs to is keyed: until 2026-12-16
        # the parser dropped it, the weight was never found and the traditional row took the simplified weight.
        payload = "西安\t西安\t0.900\txi'an\texact_rank\t0.500\n".encode()
        weights = builder._parse_curated_tc_fixed_weights(payload)
        self.assertEqual({("xi'an", "西安", "西安"): 500}, weights)
        entries, _ = builder._parse_curated_daily_phrase_entries(payload, 2)
        _, exact = builder._partition_curated_daily_post_rank_exact_entries(entries)
        maps = ({}, {})
        builder._inject_curated_daily_post_rank_exact_entries(*maps, exact, tc_fixed_weights=weights)
        self.assertEqual(({("xi'an", "西安"): 900}, {("xi'an", "西安"): 500}), maps)

    def test_generated_entries_and_prior(self):
        for index, variant in enumerate(("sc", "tc"), 1):
            rows = read_rows(f"dict_clean_{variant}.txt")
            prior = read_rows(f"dict_completion_prior_{variant}.txt")
            for row in ROWS:
                self.assertEqual([str(row[3]), "no_contains"], rows[(row[0], row[index])], row)
                self.assertEqual(count_prior(variant, (row[0], row[index]), strings=True), prior[(row[0], row[index])])
            for row in WEIGHTED:
                self.assertEqual(str(row[2 + index]), rows[(row[0], row[index])][0])
            # 开完 stays at 0 (a long case of the novel).
            self.assertEqual("0", rows[("kaiwan", ("开完", "開完")[index - 1])][0])
            # 非得 keeps its row under feidei.
            self.assertEqual("483", rows[("feidei", "非得")][0])

    def test_medicine_word(self):
        self.assertIn("优思弗\t優思弗\t0.84\tyousifu", MEDICINE.read_text(encoding="utf-8").splitlines())
        self.assertIn("优思弗\t優思弗", CATALOGUE.read_text(encoding="utf-8").splitlines())
        for variant, text in (("sc", "优思弗"), ("tc", "優思弗")):
            # The weight of the list's words of three characters; the exact-only prior of a catalogue term.
            self.assertEqual(["520"], read_rows(f"dict_clean_{variant}.txt")[("yousifu", text)])
            self.assertEqual(["1", "0", "0", "1", "150", "4", "0"],
                             read_rows(f"dict_completion_prior_{variant}.txt")[("yousifu", text)])
            lookup = (ROOT / f"data/generated/dict_completion_lookup_{variant}.txt").read_text(encoding="utf-8")
            self.assertNotIn("\t" + text + "\t", lookup)

    def test_order(self):
        for variant, keys in ORDER.items():
            weights = {}
            for (pinyin, text), fields in read_rows(f"dict_clean_{variant}.txt").items():
                if pinyin in keys:
                    weights.setdefault(pinyin, {})[text] = int(fields[0])
            for pinyin, words in keys.items():
                ranked = sorted(weights[pinyin], key=lambda text: -weights[pinyin][text])
                self.assertEqual(list(words), ranked[:len(words)], (variant, pinyin))
        for index, variant in enumerate(("sc", "tc"), 1):
            weights = {}
            for (pinyin, text), fields in read_rows(f"dict_clean_{variant}.txt").items():
                weights.setdefault(pinyin, {})[text] = int(fields[0])
            for row in ROWS + tuple(WEIGHTED):
                weight = weights[row[0]][row[index]]
                if weight > 0:
                    same = [text for text, value in weights[row[0]].items() if text != row[index] and value == weight]
                    self.assertFalse(same, (variant, row[index]))

    def test_readings(self):
        curated = (ROOT / "manifests/curated_daily_phrases.tsv").read_text(encoding="utf-8").splitlines()
        self.assertIn("极大地\t極大地\t0.84\tjidade", curated)
        self.assertFalse([line for line in curated if "\tjidadi" in line])
        self.assertIn(["一地", "一地", "0.600", "yidi", "exact_rank"], manifest_lines())
        for index, variant in enumerate(("sc", "tc"), 1):
            overrides = (ROOT / f"manifests/pinyin_overrides.{variant}.tsv").read_text(encoding="utf-8").splitlines()
            rows = read_rows(f"dict_clean_{variant}.txt")
            prior = read_rows(f"dict_completion_prior_{variant}.txt")
            for old, new, *texts in READ:
                text = texts[index - 1]
                self.assertTrue([line for line in overrides if line.startswith(f"{text}\t{new}\tcommon\t")], text)
                for table in (rows, prior):
                    self.assertIn((new, text), table)
                    self.assertNotIn((old, text), table)
            # The words of 极大地 read it as well; 长了 has both readings.
            self.assertFalse([key for key in rows if key[0].startswith("jidadi")])
            self.assertEqual("800", rows[("jidadegaishan", ("极大地改善", "極大地改善")[index - 1])][0])
            grow = ("长了", "長了")[index - 1]
            self.assertIn(("changle", grow), rows)
            self.assertEqual(["600", "no_contains"], rows[("zhangle", grow)])
            # 怎么着 reads both ways, each by a row of its own and no override.
            how = ("怎么着", "怎麼著")[index - 1]
            self.assertEqual(["716", "no_contains"], rows[("zenmezhe", how)])
            self.assertEqual([("716", "705")[index - 1]], rows[("zenmezhao", how)])
            self.assertIn(("zenmezhao", how), prior)
            self.assertFalse([line for line in overrides if line.startswith(f"{how}\t")])
            # The paths read 长了 by the word beside it: zhang where it grows, chang where it is long, both where
            # either can be.
            transitions = read_rows(f"dict_lm_transition_{variant}.txt")
            self.assertIn(("zengzhangle", f"增|{grow}"), transitions)
            self.assertNotIn(("zengchangle", f"增|{grow}"), transitions)
            self.assertIn(("taichangle", f"太|{grow}"), transitions)
            self.assertNotIn(("taizhangle", f"太|{grow}"), transitions)
            self.assertIn(("changlehenduo", f"{grow}|很多"), transitions)
            self.assertIn(("zhanglehenduo", f"{grow}|很多"), transitions)
            great = ("极大地", "極大地")[index - 1]
            self.assertFalse([key for key in transitions if key[0].startswith("jidadi") and key[1].startswith(great)])
            self.assertTrue([key for key in transitions if key[0].startswith("jidade") and key[1].startswith(great)])
            completions = (ROOT / f"data/generated/dict_transition_completion_{variant}.txt").read_text(
                encoding="utf-8").splitlines()
            self.assertFalse([line for line in completions if f"zeng'chang'le\t增{grow}" in line])
            self.assertTrue([line for line in completions if f"zeng'zhang'le\t增{grow}" in line])


if __name__ == "__main__":
    unittest.main()
