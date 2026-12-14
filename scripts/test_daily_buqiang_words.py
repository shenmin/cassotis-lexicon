"""Words of 2026-12-14: the user's 不强, 不弱, 不黑, 指示性, 知识性, 会亏, 但要, 却要, 却不, 但不, 可点, 能点, 愿点, 想点, 会点, 将点, 能选, 愿选, 想选, 将选, 是选, 是点, 鹈鹕, 盯一下, 瞅一下, 听一耳, 盯下 and 瞅下 (the user: "那么后续再加上：不强、不弱、不黑、指示性、知识性、会亏、但要、却要、却不、但不、……", then "再加：可点、能点、愿点、想点、会点、将点、能选、愿选、想选、将选、是选、是点、……" "再增加：鹈鹕、……", "第六轮跑完再加吧：盯一下、瞅一下、听一耳、……" and "盯下、瞅下、……"), and the families of their kinds the lexicon lacked: 不X (不红, 不火, 不够强, 越来越弱), X性 (指导性, 可操作性, 指示牌), 会亏X (会亏损, 亏大了), X点 (可点击, 点进去, 先点开) and X选 (可以选, 怎么选, 选一个), birds and other animals the lexicon lacked (海燕, 海狮, 苍鹰, 雨燕, 燕鸥, 涉禽), V一下 and its kin (看一眼, 听一听, 咬一口, 瞅瞅, 戳一下) and V下 (介绍下, 了解下, 确认下, 催下, 帮下), 但X (但仍, 但如果, 但不能) and 却X (却发现, 却一直, 却不知); every word of the extension goes in, the rare ones at a low weight. Weighted as test_daily_changju_words (occurrences where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one that its first character ends); a word stays under every more frequent word of its key. The words of buqiang are weighted anew by the counts (the user: "reweight"), so that 不强 stands first. The phrases the new words took off their keys' pages go in beside them by the same counts. 知识性 stands first on its key above 知识型, which the general text writes 2.5 times as seldom (the user's choice). 却一直, 公益性, 必然性 and 启发性 take the completions of queyi, gongyi, biran and qifa from 缺一不可, 工艺品, 必然结果 and 启发式, which lead them in no corpus by the rules' margins: the user let them through ("按你“建议”和“倾向”作"). 盯一下 stands third on its key, under 定一下 and 顶一下 and above 订一下 (the user's choice; the rules kept it last). 晃下, 扯一下, 点赞下, 核对下, 整理下, 转发下 and 复习下 take their key or completion from 荒遐, 车银优, 滇藏川, 核对帐目, 正离子, 转法轮 and 伏羲氏, which conversation hardly writes: let through by the same choice. 听一听 takes the completion of tingyi from 听一下 as well: a ceiling below 停一停 would break its own key. 听一会儿 goes above 停一会儿 on tingyihuier at any weight of its own (the short choice between two new rows)."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block
from test_completion_count_prior import count_prior

HEADERS = {'common': "# Everyday words, 2026-12-14, the more frequent ones: the user's 不强, 不弱, 不黑, 指示性, 知识性, 会亏, 但要, 却要, 却不, 但不, 可点, 能点, 愿点, 想点, 会点, 将点, 能选, 愿选, 想选, 将选, 是选, 是点, 鹈鹕, 盯一下, 瞅一下, 听一耳, 盯下 and 瞅下, with the families of their kinds the lexicon lacked: 不X (不红, 不火, 不够强, 越来越弱), X性 (指导性, 可操作性, 指示牌), 会亏X (会亏损, 亏大了), X点 (可点击, 点进去, 先点开) and X选 (可以选, 怎么选, 选一个), birds and other animals the lexicon lacked (海燕, 海狮, 苍鹰, 雨燕, 燕鸥, 涉禽), V一下 and its kin (看一眼, 听一听, 咬一口, 瞅瞅, 戳一下) and V下 (介绍下, 了解下, 确认下, 催下, 帮下), 但X (但仍, 但如果, 但不能) and 却X (却发现, 却一直, 却不知), weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-14, the less frequent ones (不X, X性, 会亏X, 却X, X点 and X选, birds, V一下 and V下 and the like), that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often.'}
SIZES = {'common': 304, 'less': 252}
REQUESTED = ['不强', '不弱', '不黑', '指示性', '知识性', '会亏', '但要', '却要', '却不', '但不', '可点', '能点', '愿点', '想点', '会点', '将点', '能选', '愿选', '想选', '将选', '是选', '是点', '鹈鹕', '盯一下', '瞅一下', '听一耳', '盯下', '瞅下']
REQUESTED_KEYS = (('buqiang', '不强'), ('buruo', '不弱'), ('buhei', '不黑'), ('zhishixing', '指示性'), ('zhishixing', '知识性'), ('huikui', '会亏'), ('danyao', '但要'), ('queyao', '却要'), ('quebu', '却不'), ('danbu', '但不'), ('kedian', '可点'), ('nengdian', '能点'), ('yuandian', '愿点'), ('xiangdian', '想点'), ('huidian', '会点'), ('jiangdian', '将点'), ('nengxuan', '能选'), ('yuanxuan', '愿选'), ('xiangxuan', '想选'), ('jiangxuan', '将选'), ('shixuan', '是选'), ('shidian', '是点'), ('tihu', '鹈鹕'), ('dingyixia', '盯一下'), ('chouyixia', '瞅一下'), ('tingyier', '听一耳'), ('dingxia', '盯下'), ('chouxia', '瞅下'))
HEADER_FORCED = '# Weighted anew on 2026-12-14 by the counts: the words of buqiang, so that 不强, which everyday conversation writes far more often than 步枪, stands first (不抢, 步枪, 补强).'
FORCED = [('buqiang', '不抢', '不搶', 599), ('buqiang', '步枪', '步槍', 598), ('buqiang', '补强', '補強', 597)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = [('buqiang', '不抢'), ('buqiang', '补强')]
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


class DailyBuqiangWordsTests(unittest.TestCase):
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
