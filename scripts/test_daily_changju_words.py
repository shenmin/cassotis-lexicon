"""Words of 2026-12-13: the user's 长剧, 分镜剧, 反色, 啊啊, 更新为, 刊例价, 刊例, 新建文稿, 已连接, 我改成, 你改成, 涉及到, 言如泉涌, 配置过, 配置好, 配置了, 字符级, 声明式, 前一版, 后一版, 像一个, 像个, 上边沿, 下边沿, 居左, 居右, 居上, 居下, 测过, 改出, 那一步, 基础色, 我重新, 做在, 万条, 光有, 头些, 头些年, 也改, 队列式, 太矬了, 太矬, 很矬, 非常矬, 挺矬, 有点矬, 比较矬, 太拉, 被拒, 不存, 父文件夹, 布尔值, 七项, 八项, 六项, 九项, 你测, 你测试, 也只, 越老, 越傻, 越长, 越短, 越来, 越浅, 越黑, 越白, 的号, 的好, 回补, 测测, 软删, 硬删, 有笔, 小额, 太搭, 挺搭, 非常搭, 比较搭, 前三, 前二, 前四, 前十, 前百, 前二十, 拒答, 拒搭, 废纸篓, 每篇, 以备, 修掉, 捋一下, 捋捋, 做一半, 坐一半, 二问, 首问, 三问, 九评, 十问, 时评, 十评, 多存, 少存, 秒内, 当次, 当此, 三段, 两段, 四段, 六段, 七段, 八段, 九段, 十段, 哪来的, 生产机, 两点多, 三点多, 四点多, 五点多, 六点多, 七点多, 八点多, 九点多, 十点多, 十一点多, 十二点多, 一点多, 之好, 粗算, 细算, 判了, 撞个, 调参, 全币, 全币种, 一反, 一反驳, 包年, 触发点, 验签, 回调地址, 假内容, 切号, 改后, 离线页, 配置吧, 月订, 年订, 为名, 订阅项, 批词, 批件, 批人, 批我, 批你, 先存, 年付, 月付, 来配, 商店版, 太挤, 很挤, 非常挤, 挺挤, 有点挤, 来挤, 去挤, 稍挤, 开售, 开卖, 开麦, 更早, 设置项, 按左, 按右, 按上, 按这, 按这个 and 按那个 (the user: "日常库添加：长剧、分镜剧、反色、……", then "年付、月付、来配、商店版、太挤、……", "开售、开卖、开麦、……", "更早", "设置项、订阅项" and "按左、按右、按上、按这、按这个、按那个"; 越长 reads yuechang, 的号 and 的好 dehao, 调参 tiaocan), and the families of their kinds the lexicon lacked: X矬, X搭 and X拉 (真矬, 很搭的, 真拉), 前N (前六, 前几), N段, N点多 and N项, 越X (越远, 越久, 越早), 配置X, 批X, N问 and N评, paying by the season or year (季付, 按月付), deleting (软删除, 逻辑删除), testing and changing (测完, 也改成, 改前), saving (已存), X一半 (吃一半, 看一半), versions and pages (新一版, 落地页, 列表页), connections and settings (未连接, 连接中, 检查项), X级 and X式 (字节级, 命令式), N条 (千条, 几万条), crowding (挤一挤, 太挤了), X配 (再配, 去配), editions (安装版, 体验版), 开X and X麦 (开团, 开售时间, 关麦), 更X (更早的, 更早以前), 按X (按回车, 按下面) and X重新 (他重新); every word of the extension goes in, the rare ones at a low weight (the user: "不删，都收"). Weighted as test_daily_fuba_words (occurrences where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one that its first character ends); a word stays under every more frequent word of its key. The phrases the new words took off their keys' pages go in beside them by the same counts."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block
from test_completion_count_prior import count_prior

HEADERS = {'common': "# Everyday words, 2026-12-13, the more frequent ones: the user's 长剧, 分镜剧, 反色, 啊啊, 更新为, 刊例价, 刊例, 新建文稿, 已连接, 我改成, 你改成, 涉及到, 言如泉涌, 配置过, 配置好, 配置了, 字符级, 声明式, 前一版, 后一版, 像一个, 像个, 上边沿, 下边沿, 居左, 居右, 居上, 居下, 测过, 改出, 那一步, 基础色, 我重新, 做在, 万条, 光有, 头些, 头些年, 也改, 队列式, 太矬了, 太矬, 很矬, 非常矬, 挺矬, 有点矬, 比较矬, 太拉, 被拒, 不存, 父文件夹, 布尔值, 七项, 八项, 六项, 九项, 你测, 你测试, 也只, 越老, 越傻, 越长, 越短, 越来, 越浅, 越黑, 越白, 的号, 的好, 回补, 测测, 软删, 硬删, 有笔, 小额, 太搭, 挺搭, 非常搭, 比较搭, 前三, 前二, 前四, 前十, 前百, 前二十, 拒答, 拒搭, 废纸篓, 每篇, 以备, 修掉, 捋一下, 捋捋, 做一半, 坐一半, 二问, 首问, 三问, 九评, 十问, 时评, 十评, 多存, 少存, 秒内, 当次, 当此, 三段, 两段, 四段, 六段, 七段, 八段, 九段, 十段, 哪来的, 生产机, 两点多, 三点多, 四点多, 五点多, 六点多, 七点多, 八点多, 九点多, 十点多, 十一点多, 十二点多, 一点多, 之好, 粗算, 细算, 判了, 撞个, 调参, 全币, 全币种, 一反, 一反驳, 包年, 触发点, 验签, 回调地址, 假内容, 切号, 改后, 离线页, 配置吧, 月订, 年订, 为名, 订阅项, 批词, 批件, 批人, 批我, 批你, 先存, 年付, 月付, 来配, 商店版, 太挤, 很挤, 非常挤, 挺挤, 有点挤, 来挤, 去挤, 稍挤, 开售, 开卖, 开麦, 更早, 设置项, 按左, 按右, 按上, 按这, 按这个 and 按那个, with the families of their kinds the lexicon lacked: X矬, X搭 and X拉 (真矬, 很搭的, 真拉), 前N (前六, 前几), N段, N点多 and N项, 越X (越远, 越久, 越早), 配置X, 批X, N问 and N评, paying by the season or year (季付, 按月付), deleting (软删除, 逻辑删除), testing and changing (测完, 也改成, 改前), saving (已存), X一半 (吃一半, 看一半), versions and pages (新一版, 落地页, 列表页), connections and settings (未连接, 连接中, 检查项), X级 and X式 (字节级, 命令式), N条 (千条, 几万条), crowding (挤一挤, 太挤了), X配 (再配, 去配), editions (安装版, 体验版), 开X and X麦 (开团, 开售时间, 关麦), 更X (更早的, 更早以前), 按X (按回车, 按下面) and X重新 (他重新), weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.", 'less': '# Everyday words, 2026-12-13, the less frequent ones (X矬, X搭 and X拉, 前N, paying, deleting, testing and changing, X一半, versions and pages, X级, crowding, 开X and X麦, 按X and the like), that the general text seldom writes, by the same weights: at 2 or below, above a rarer word of their key where the general text writes them three times as often; the words the counts would have left out go in all the same (the user: "不删，都收").'}
SIZES = {'common': 262, 'less': 135}
REQUESTED = ['长剧', '分镜剧', '反色', '啊啊', '更新为', '刊例价', '刊例', '新建文稿', '已连接', '我改成', '你改成', '涉及到', '言如泉涌', '配置过', '配置好', '配置了', '字符级', '声明式', '前一版', '后一版', '像一个', '像个', '上边沿', '下边沿', '居左', '居右', '居上', '居下', '测过', '改出', '那一步', '基础色', '我重新', '做在', '万条', '光有', '头些', '头些年', '也改', '队列式', '太矬了', '太矬', '很矬', '非常矬', '挺矬', '有点矬', '比较矬', '太拉', '被拒', '不存', '父文件夹', '布尔值', '七项', '八项', '六项', '九项', '你测', '你测试', '也只', '越老', '越傻', '越长', '越短', '越来', '越浅', '越黑', '越白', '的号', '的好', '回补', '测测', '软删', '硬删', '有笔', '小额', '太搭', '挺搭', '非常搭', '比较搭', '前三', '前二', '前四', '前十', '前百', '前二十', '拒答', '拒搭', '废纸篓', '每篇', '以备', '修掉', '捋一下', '捋捋', '做一半', '坐一半', '二问', '首问', '三问', '九评', '十问', '时评', '十评', '多存', '少存', '秒内', '当次', '当此', '三段', '两段', '四段', '六段', '七段', '八段', '九段', '十段', '哪来的', '生产机', '两点多', '三点多', '四点多', '五点多', '六点多', '七点多', '八点多', '九点多', '十点多', '十一点多', '十二点多', '一点多', '之好', '粗算', '细算', '判了', '撞个', '调参', '全币', '全币种', '一反', '一反驳', '包年', '触发点', '验签', '回调地址', '假内容', '切号', '改后', '离线页', '配置吧', '月订', '年订', '为名', '订阅项', '批词', '批件', '批人', '批我', '批你', '先存', '年付', '月付', '来配', '商店版', '太挤', '很挤', '非常挤', '挺挤', '有点挤', '来挤', '去挤', '稍挤', '开售', '开卖', '开麦', '更早', '设置项', '按左', '按右', '按上', '按这', '按这个', '按那个']
REQUESTED_KEYS = (('changju', '长剧'), ('fenjingju', '分镜剧'), ('fanse', '反色'), ('aa', '啊啊'), ('gengxinwei', '更新为'), ('kanlijia', '刊例价'), ('kanli', '刊例'), ('xinjianwengao', '新建文稿'), ('yilianjie', '已连接'), ('wogaicheng', '我改成'), ('nigaicheng', '你改成'), ('shejidao', '涉及到'), ('yanruquanyong', '言如泉涌'), ('peizhiguo', '配置过'), ('peizhihao', '配置好'), ('peizhile', '配置了'), ('zifuji', '字符级'), ('shengmingshi', '声明式'), ('qianyiban', '前一版'), ('houyiban', '后一版'), ('xiangyige', '像一个'), ('xiangge', '像个'), ('shangbianyan', '上边沿'), ('xiabianyan', '下边沿'), ('juzuo', '居左'), ('juyou', '居右'), ('jushang', '居上'), ('juxia', '居下'), ('ceguo', '测过'), ('gaichu', '改出'), ('nayibu', '那一步'), ('jichuse', '基础色'), ('wochongxin', '我重新'), ('zuozai', '做在'), ('wantiao', '万条'), ('guangyou', '光有'), ('touxie', '头些'), ('touxienian', '头些年'), ('yegai', '也改'), ('duilieshi', '队列式'), ('taicuole', '太矬了'), ('taicuo', '太矬'), ('hencuo', '很矬'), ('feichangcuo', '非常矬'), ('tingcuo', '挺矬'), ('youdiancuo', '有点矬'), ('bijiaocuo', '比较矬'), ('taila', '太拉'), ('beiju', '被拒'), ('bucun', '不存'), ('fuwenjianjia', '父文件夹'), ('buerzhi', '布尔值'), ('qixiang', '七项'), ('baxiang', '八项'), ('liuxiang', '六项'), ('jiuxiang', '九项'), ('nice', '你测'), ('niceshi', '你测试'), ('yezhi', '也只'), ('yuelao', '越老'), ('yuesha', '越傻'), ('yuechang', '越长'), ('yueduan', '越短'), ('yuelai', '越来'), ('yueqian', '越浅'), ('yuehei', '越黑'), ('yuebai', '越白'), ('dehao', '的号'), ('dehao', '的好'), ('huibu', '回补'), ('cece', '测测'), ('ruanshan', '软删'), ('yingshan', '硬删'), ('youbi', '有笔'), ('xiaoe', '小额'), ('taida', '太搭'), ('tingda', '挺搭'), ('feichangda', '非常搭'), ('bijiaoda', '比较搭'), ('qiansan', '前三'), ('qianer', '前二'), ('qiansi', '前四'), ('qianshi', '前十'), ('qianbai', '前百'), ('qianershi', '前二十'), ('juda', '拒答'), ('juda', '拒搭'), ('feizhilou', '废纸篓'), ('meipian', '每篇'), ('yibei', '以备'), ('xiudiao', '修掉'), ('lvyixia', '捋一下'), ('lvlv', '捋捋'), ('zuoyiban', '做一半'), ('zuoyiban', '坐一半'), ('erwen', '二问'), ('shouwen', '首问'), ('sanwen', '三问'), ('jiuping', '九评'), ('shiwen', '十问'), ('shiping', '时评'), ('shiping', '十评'), ('duocun', '多存'), ('shaocun', '少存'), ('miaonei', '秒内'), ('dangci', '当次'), ('dangci', '当此'), ('sanduan', '三段'), ('liangduan', '两段'), ('siduan', '四段'), ('liuduan', '六段'), ('qiduan', '七段'), ('baduan', '八段'), ('jiuduan', '九段'), ('shiduan', '十段'), ('nalaide', '哪来的'), ('shengchanji', '生产机'), ('liangdianduo', '两点多'), ('sandianduo', '三点多'), ('sidianduo', '四点多'), ('wudianduo', '五点多'), ('liudianduo', '六点多'), ('qidianduo', '七点多'), ('badianduo', '八点多'), ('jiudianduo', '九点多'), ('shidianduo', '十点多'), ('shiyidianduo', '十一点多'), ('shierdianduo', '十二点多'), ('yidianduo', '一点多'), ('zhihao', '之好'), ('cusuan', '粗算'), ('xisuan', '细算'), ('panle', '判了'), ('zhuangge', '撞个'), ('tiaocan', '调参'), ('quanbi', '全币'), ('quanbizhong', '全币种'), ('yifan', '一反'), ('yifanbo', '一反驳'), ('baonian', '包年'), ('chufadian', '触发点'), ('yanqian', '验签'), ('huidiaodizhi', '回调地址'), ('jianeirong', '假内容'), ('qiehao', '切号'), ('gaihou', '改后'), ('lixianye', '离线页'), ('peizhiba', '配置吧'), ('yueding', '月订'), ('nianding', '年订'), ('weiming', '为名'), ('dingyuexiang', '订阅项'), ('pici', '批词'), ('pijian', '批件'), ('piren', '批人'), ('piwo', '批我'), ('pini', '批你'), ('xiancun', '先存'), ('nianfu', '年付'), ('yuefu', '月付'), ('laipei', '来配'), ('shangdianban', '商店版'), ('taiji', '太挤'), ('henji', '很挤'), ('feichangji', '非常挤'), ('tingji', '挺挤'), ('youdianji', '有点挤'), ('laiji', '来挤'), ('quji', '去挤'), ('shaoji', '稍挤'), ('kaishou', '开售'), ('kaimai', '开卖'), ('kaimai', '开麦'), ('gengzao', '更早'), ('shezhixiang', '设置项'), ('anzuo', '按左'), ('anyou', '按右'), ('anshang', '按上'), ('anzhe', '按这'), ('anzhege', '按这个'), ('annage', '按那个'))
HEADER_FORCED = "# Weighted anew on 2026-12-13: 好记 by the counts (at 0 it left the batch's 好挤 no room below it), and the words of the batch's keys at an import weight by the general text (好记)."
FORCED = [('haoji', '好记', '好記', 600)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {('yezhi', '也只'): 10}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = [('haoji', '好记')]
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


class DailyChangjuWordsTests(unittest.TestCase):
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
