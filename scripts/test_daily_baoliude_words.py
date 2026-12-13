"""Words of 2026-12-08: the adverbs 毫无保留地 and 毫不保留地 (the user: baoliude gave 保留地, "拼音不对的候选"), and 266 words ending in 地 that the character's reading had keyed de, read di by their meaning (the ground, a place or land: 保留地 of a reservation, 离地, 泥地, 工作地, 托管地, 生息地); the paths that hold 保留地 as the adverb (毫无|保留地, 保留地|分享) keep de. Weighted as test_daily_pei_words (occurrences where the word is no part of a longer dictionary word, nor before one that its last character begins, nor after one that its first character ends); a word stays under every more frequent word of its key; and 会不会 above 回不回 on huibuhui (the user: "会不会权重应该高于回不回"), by hand at 801."""
from pathlib import Path
import sys
import unittest

from test_completion_count_prior import count_prior

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder
from test_daily_whitespace_phrases import read_rows
from test_daily_cuo_xiu_sha_shui_phrases import block

HEADERS = {'common': '# Everyday words, 2026-12-08, the more frequent ones: the adverbs 毫无保留地 and 毫不保留地 (地 de), weighted by the general text where they stand as words (600, 400 or 200; a requested word 200 at least), under every more frequent word of their key unless everyday conversation writes them far more often.'}
SIZES = {'common': 2}
REQUESTED = ['毫无保留地', '毫不保留地']
REQUESTED_KEYS = (('haowubaoliude', '毫无保留地'), ('haobubaoliude', '毫不保留地'))
HEADER_FORCED = "# Weighted anew on 2026-12-08: the user's 会不会 above 回不回 (会不会)."
FORCED = [('huibuhui', '会不会', '會不會', 801)]
# (pinyin, word) -> the traditional weight of a row whose two variants differ (the manifest's sixth column).
TC_WEIGHTS = {}
# (pinyin, word) of the reweighted words an earlier batch's exact row weighs: the new weight stands in that row.
IN_PLACE = []
ROWS = tuple(row[:4] for header in HEADERS.values() for row in block(header))
# Words placed by everyday use over the general text's counts: (pinyin, upper, lower) in each variant.
BY_HAND = {'sc': (), 'tc': ()}
# Entries taken out (a wrong word or form): (pinyin, sc, tc); none of the generated files holds them again.
REMOVED = ()
# Those a source gives: the builder leaves them out of it (manifests/removed_entries.tsv).
REMOVED_SOURCES = ()
# Words read anew by their meaning: (sc, tc, old key, new key), the keys without apostrophes.
READINGS = (('保留地', '保留地', 'baoliude', 'baoliudi'), ('离地', '離地', 'lide', 'lidi'), ('工作地', '工作地', 'gongzuode', 'gongzuodi'), ('丘陵地', '丘陵地', 'qiulingde', 'qiulingdi'), ('三摩地', '三摩地', 'sanmode', 'sanmodi'), ('泥地', '泥地', 'nide', 'nidi'), ('擦地', '擦地', 'cade', 'cadi'), ('蕃地', '蕃地', 'fande', 'fandi'), ('三角地', '三角地', 'sanjiaode', 'sanjiaodi'), ('居留地', '居留地', 'juliude', 'juliudi'), ('流放地', '流放地', 'liufangde', 'liufangdi'), ('填海造地', '填海造地', 'tianhaizaode', 'tianhaizaodi'), ('托管地', '託管地', 'tuoguande', 'tuoguandi'), ('毁天灭地', '毀天滅地', 'huitianmiede', 'huitianmiedi'), ('曳地', '曳地', 'yede', 'yedi'), ('甲米地', '甲米地', 'jiamide', 'jiamidi'), ('方寸地', '方寸地', 'fangcunde', 'fangcundi'), ('履行地', '履行地', 'lvxingde', 'lvxingdi'), ('私有地', '私有地', 'siyoude', 'siyoudi'), ('插花地', '插花地', 'chahuade', 'chahuadi'), ('犯罪地', '犯罪地', 'fanzuide', 'fanzuidi'), ('武家地', '武家地', 'wujiade', 'wujiadi'), ('缓冲地', '緩衝地', 'huanchongde', 'huanchongdi'), ('植民地', '植民地', 'zhiminde', 'zhimindi'), ('沙乌地', '沙烏地', 'shawude', 'shawudi'), ('供役地', '供役地', 'gongyide', 'gongyidi'), ('差天共地', '差天共地', 'chatiangongde', 'chatiangongdi'), ('填埋地', '填埋地', 'tianmaide', 'tianmaidi'), ('生息地', '生息地', 'shengxide', 'shengxidi'), ('耕作地', '耕作地', 'gengzuode', 'gengzuodi'), ('终末地', '終末地', 'zhongmode', 'zhongmodi'), ('漫天漫地', '漫天漫地', 'mantianmande', 'mantianmandi'), ('恩德比地', '恩德比地', 'endebide', 'endebidi'), ('拄地', '拄地', 'zhude', 'zhudi'), ('恨天怨地', '恨天怨地', 'hentianyuande', 'hentianyuandi'), ('立足地', '立足地', 'lizude', 'lizudi'), ('平川地', '平川地', 'pingchuande', 'pingchuandi'), ('养尸地', '養屍地', 'yangshide', 'yangshidi'), ('骂天骂地', '罵天罵地', 'matianmade', 'matianmadi'), ('说天说地', '說天說地', 'shuotianshuode', 'shuotianshuodi'), ('牛眠地', '牛眠地', 'niumiande', 'niumiandi'), ('秋播地', '秋播地', 'qiubode', 'qiubodi'), ('兵站地', '兵站地', 'bingzhande', 'bingzhandi'), ('容足地', '容足地', 'rongzude', 'rongzudi'), ('住民地', '住民地', 'zhuminde', 'zhumindi'), ('入会地', '入會地', 'ruhuide', 'ruhuidi'), ('喧天震地', '喧天震地', 'xuantianzhende', 'xuantianzhendi'), ('嘴啃地', '嘴啃地', 'zuikende', 'zuikendi'), ('寄航地', '寄航地', 'jihangde', 'jihangdi'), ('差天差地', '差天差地', 'chatianchade', 'chatianchadi'), ('寞天寂地', '寞天寂地', 'motianjide', 'motianjidi'), ('寸金地', '寸金地', 'cunjinde', 'cunjindi'), ('挖耳勺刨地', '挖耳勺刨地', 'waershaopaode', 'waershaopaodi'), ('明日方舟终末地', '明日方舟終末地', 'mingrifangzhouzhongmode', 'mingrifangzhouzhongmodi'), ('液体培地', '液體培地', 'yetipeide', 'yetipeidi'), ('淫狱团地', '淫獄團地', 'yinyutuande', 'yinyutuandi'), ('绝境北地', '絕境北地', 'juejingbeide', 'juejingbeidi'), ('脑浆子撒地', '腦漿子撒地', 'naojiangzisade', 'naojiangzisadi'), ('英属埃及托管地', '英屬埃及託管地', 'yingshuaijituoguande', 'yingshuaijituoguandi'), ('衒天衒地', '衒天衒地', 'xuantianxuande', 'xuantianxuandi'), ('詈天詈地', '詈天詈地', 'litianlide', 'litianlidi'), ('都市敷地', '都市敷地', 'dushifude', 'dushifudi'), ('受渡地', '受渡地', 'shoudude', 'shoududi'), ('明白番地', '明白番地', 'mingbaifande', 'mingbaifandi'), ('震天骇地', '震天駭地', 'zhentianhaide', 'zhentianhaidi'), ('聚居地', '聚居地', 'jujude', 'jujudi'), ('蒲隆地', '蒲隆地', 'pulongde', 'pulongdi'), ('吉布地', '吉布地', 'jibude', 'jibudi'), ('地母', '地母', 'demu', 'dimu'), ('悉地成就', '悉地成就', 'xidechengjiu', 'xidichengjiu'), ('瓜地洛普', '瓜地洛普', 'guadeluopu', 'guadiluopu'), ('天不怕地不怕', '天不怕地不怕', 'tianbupadebupa', 'tianbupadibupa'), ('蒙地卡罗方法', '蒙地卡羅方法', 'mengdekaluofangfa', 'mengdikaluofangfa'), ('対地信号', '対地信號', 'duidexinhao', 'duidixinhao'), ('麦地那龙线虫病', '麥地那龍線蟲病', 'maidenalongxianchongbing', 'maidinalongxianchongbing'), ('铺地织物', '鋪地織物', 'pudezhiwu', 'pudizhiwu'), ('蒲地蓝消炎口服液', '蒲地藍消炎口服液', 'pudelanxiaoyankoufuye', 'pudilanxiaoyankoufuye'), ('巨人露娜与地底探险', '巨人露娜與地底探險', 'jurenlunayudeditanxian', 'jurenlunayudiditanxian'), ('战国战神藤丸地狱变', '戰國戰神藤丸地獄變', 'zhanguozhanshentengwandeyubian', 'zhanguozhanshentengwandiyubian'), ('真侍魂霸王丸地狱变', '真侍魂霸王丸地獄變', 'zhenshihunbawangwandeyubian', 'zhenshihunbawangwandiyubian'), ('地奥心血康软胶囊', '地奧心血康軟膠囊', 'deaoxinxuekangruanjiaonang', 'diaoxinxuekangruanjiaonang'), ('复方醋酸甲地孕酮片', '復方醋酸甲地孕酮片', 'fufangcusuanjiadeyuntongpian', 'fufangcusuanjiadiyuntongpian'), ('复方醋酸甲地孕酮片', '複方醋酸甲地孕酮片', 'fufangcusuanjiadeyuntongpian', 'fufangcusuanjiadiyuntongpian'), ('依地酸钙钠注射液', '依地酸鈣鈉注射液', 'yidesuangainazhusheye', 'yidisuangainazhusheye'), ('蒲地蓝消炎片', '蒲地藍消炎片', 'pudelanxiaoyanpian', 'pudilanxiaoyanpian'), ('注射用头孢地嗪钠', '注射用頭孢地嗪鈉', 'zhusheyongtoubaodeqinna', 'zhusheyongtoubaodiqinna'), ('地暖系统', '地暖系統', 'denuanxitong', 'dinuanxitong'), ('地西泮注射液', '地西泮注射液', 'dexipanzhusheye', 'dixipanzhusheye'), ('复方地芬诺酯', '復方地芬諾酯', 'fufangdefennuozhi', 'fufangdifennuozhi'), ('复方地芬诺酯', '複方地芬諾酯', 'fufangdefennuozhi', 'fufangdifennuozhi'), ('坎地沙坦酯片', '坎地沙坦酯片', 'kandeshatanzhipian', 'kandishatanzhipian'), ('头孢地尼胶囊', '頭孢地尼膠囊', 'toubaodenijiaonang', 'toubaodinijiaonang'), ('盐酸伐地那非', '鹽酸伐地那非', 'yansuanfadenafei', 'yansuanfadinafei'), ('地奥心血康胶囊', '地奧心血康膠囊', 'deaoxinxuekangjiaonang', 'diaoxinxuekangjiaonang'), ('地米斯托克利', '地米斯托克利', 'demisituokeli', 'dimisituokeli'), ('醋酸氯地孕酮', '醋酸氯地孕酮', 'cusuanlvdeyuntong', 'cusuanlvdiyuntong'), ('地氯雷他定片', '地氯雷他定片', 'delvleitadingpian', 'dilvleitadingpian'), ('地芍消渴颗粒', '地芍消渴顆粒', 'deshaoxiaokekeli', 'dishaoxiaokekeli'), ('可力地高辛片', '可力地高辛片', 'kelidegaoxinpian', 'kelidigaoxinpian'), ('茸地益肾胶囊', '茸地益腎膠囊', 'rongdeyishenjiaonang', 'rongdiyishenjiaonang'), ('盐酸丁咯地尔', '鹽酸丁咯地爾', 'yansuandinggedeer', 'yansuandinggedier'), ('盐酸法舒地尔', '鹽酸法舒地爾', 'yansuanfashudeer', 'yansuanfashudier'), ('复方地芬诺酯片', '復方地芬諾酯片', 'fufangdefennuozhipian', 'fufangdifennuozhipian'), ('复方地芬诺酯片', '複方地芬諾酯片', 'fufangdefennuozhipian', 'fufangdifennuozhipian'), ('敞地制', '敞地制', 'changdezhi', 'changdizhi'), ('地背斜', '地背斜', 'debeixie', 'dibeixie'), ('地豆仁', '地豆仁', 'dedouren', 'didouren'), ('地豆油', '地豆油', 'dedouyou', 'didouyou'), ('地花菜', '地花菜', 'dehuacai', 'dihuacai'), ('地耐力', '地耐力', 'denaili', 'dinaili'), ('地爬子', '地爬子', 'depazi', 'dipazi'), ('地向斜', '地向斜', 'dexiangxie', 'dixiangxie'), ('地转偏向力', '地轉偏向力', 'dezhuanpianxiangli', 'dizhuanpianxiangli'), ('地转偏移力', '地轉偏移力', 'dezhuanpianyili', 'dizhuanpianyili'), ('附地菜', '附地菜', 'fudecai', 'fudicai'), ('古地金', '古地金', 'gudejin', 'gudijin'), ('化地部', '化地部', 'huadebu', 'huadibu'), ('火地人', '火地人', 'huoderen', 'huodiren'), ('及地果', '及地果', 'jideguo', 'jidiguo'), ('借地法', '借地法', 'jiedefa', 'jiedifa'), ('量地尺', '量地尺', 'liangdechi', 'liangdichi'), ('铺地锦', '鋪地錦', 'pudejin', 'pudijin'), ('坐地虎', '坐地虎', 'zuodehu', 'zuodihu'), ('前列地尔注射液', '前列地爾注射液', 'qianliedeerzhusheye', 'qianliedierzhusheye'), ('参地益肾口服液', '參地益腎口服液', 'candeyishenkoufuye', 'candiyishenkoufuye'), ('地圾桶', '地圾桶', 'dejitong', 'dijitong'), ('头孢地尼分散片', '頭孢地尼分散片', 'toubaodenifensanpian', 'toubaodinifensanpian'), ('淅地港', '淅地港', 'xidegang', 'xidigang'), ('地蜈蚣', '地蜈蚣', 'dewugong', 'diwugong'), ('布地奈德气雾剂', '布地奈德氣霧劑', 'budenaideqiwuji', 'budinaideqiwuji'), ('地红霉素肠溶片', '地紅黴素腸溶片', 'dehongmeisuchangrongpian', 'dihongmeisuchangrongpian'), ('蒲地蓝消炎胶囊', '蒲地藍消炎膠囊', 'pudelanxiaoyanjiaonang', 'pudilanxiaoyanjiaonang'), ('盐酸地芬尼多片', '鹽酸地芬尼多片', 'yansuandefenniduopian', 'yansuandifenniduopian'), ('复方地茯口服液', '復方地茯口服液', 'fufangdefukoufuye', 'fufangdifukoufuye'), ('复方地茯口服液', '複方地茯口服液', 'fufangdefukoufuye', 'fufangdifukoufuye'), ('复方甲地孕酮片', '復方甲地孕酮片', 'fufangjiadeyuntongpian', 'fufangjiadiyuntongpian'), ('复方甲地孕酮片', '複方甲地孕酮片', 'fufangjiadeyuntongpian', 'fufangjiadiyuntongpian'), ('盐酸阿莫地喹片', '鹽酸阿莫地喹片', 'yansuanamodekuipian', 'yansuanamodikuipian'), ('地城守护者', '地城守護者', 'dechengshouhuzhe', 'dichengshouhuzhe'), ('地城守卫者', '地城守衛者', 'dechengshouweizhe', 'dichengshouweizhe'), ('地城英雄志', '地城英雄志', 'dechengyingxiongzhi', 'dichengyingxiongzhi'), ('东方地灵殿', '東方地靈殿', 'dongfangdelingdian', 'dongfangdilingdian'), ('克罗地亚军事前线', '克羅地亞軍事前線', 'keluodeyajunshiqianxian', 'keluodiyajunshiqianxian'), ('沙乌地阿拉伯王国', '沙烏地阿拉伯王國', 'shawudealabowangguo', 'shawudialabowangguo'), ('地奥司明片', '地奧司明片', 'deaosimingpian', 'diaosimingpian'), ('地奥心血康', '地奧心血康', 'deaoxinxuekang', 'diaoxinxuekang'), ('地氯雷他定', '地氯雷他定', 'delvleitading', 'dilvleitading'), ('地诺前列素', '地諾前列素', 'denuoqianliesu', 'dinuoqianliesu'), ('地诺前列酮', '地諾前列酮', 'denuoqianlietong', 'dinuoqianlietong'), ('地屈孕酮片', '地屈孕酮片', 'dequyuntongpian', 'diquyuntongpian'), ('米诺地尔酊', '米諾地爾酊', 'minuodeerding', 'minuodierding'), ('萘哌地尔片', '萘哌地爾片', 'naipaideerpian', 'naipaidierpian'), ('依地酸钙钠', '依地酸鈣鈉', 'yidesuangaina', 'yidisuangaina'), ('地高辛酏剂', '地高辛酏劑', 'degaoxinyiji', 'digaoxinyiji'), ('卡维地洛片', '卡維地洛片', 'kaweideluopian', 'kaweidiluopian'), ('曲匹地尔片', '曲匹地爾片', 'qupideerpian', 'qupidierpian'), ('地坑院', '地坑院', 'dekengyuan', 'dikengyuan'), ('地垅墙', '地壠牆', 'delongqiang', 'dilongqiang'), ('地取切断', '地取切斷', 'dequqieduan', 'diquqieduan'), ('地山荷重', '地山荷重', 'deshanhezhong', 'dishanhezhong'), ('干地拾鱼', '乾地拾魚', 'gandeshiyu', 'gandishiyu'), ('建地丸太', '建地丸太', 'jiandewantai', 'jiandiwantai'), ('劣地向斜', '劣地向斜', 'liedexiangxie', 'liedixiangxie'), ('人地相宜', '人地相宜', 'rendexiangyi', 'rendixiangyi'), ('砂地植物', '砂地植物', 'shadezhiwu', 'shadizhiwu'), ('天克地冲', '天克地衝', 'tiankedechong', 'tiankedichong'), ('天克地冲', '天剋地衝', 'tiankedechong', 'tiankedichong'), ('天聋地哑', '天聾地啞', 'tianlongdeya', 'tianlongdiya'), ('安地卡及巴布达', '安地卡及巴布達', 'andekajibabuda', 'andikajibabuda'), ('吉布地共和国', '吉布地共和國', 'jibudegongheguo', 'jibudigongheguo'), ('蒲隆地共和国', '蒲隆地共和國', 'pulongdegongheguo', 'pulongdigongheguo'), ('沙乌地阿拉伯', '沙烏地阿拉伯', 'shawudealabo', 'shawudialabo'), ('跑马地马场大火', '跑馬地馬場大火', 'paomademachangdahuo', 'paomadimachangdahuo'), ('布拉地新', '布拉地新', 'buladexin', 'buladixin'), ('地诺单抗', '地諾單抗', 'denuodankang', 'dinuodankang'), ('菊地氏病', '菊地氏病', 'judeshibing', 'judishibing'), ('瓜地里挑瓜', '瓜地裡挑瓜', 'guadelitiaogua', 'guadilitiaogua'), ('瓜地里选瓜', '瓜地裡選瓜', 'guadelixuangua', 'guadilixuangua'), ('漫地里烤火', '漫地裡烤火', 'mandelikaohuo', 'mandilikaohuo'), ('地缚少年花子君', '地縛少年花子君', 'defushaonianhuazijun', 'difushaonianhuazijun'), ('地旷人', '地曠人', 'dekuangren', 'dikuangren'), ('地取切', '地取切', 'dequqie', 'diquqie'), ('地山荷', '地山荷', 'deshanhe', 'dishanhe'), ('瓜地洛', '瓜地洛', 'guadeluo', 'guadiluo'), ('建地丸', '建地丸', 'jiandewan', 'jiandiwan'), ('劣地向', '劣地向', 'liedexiang', 'liedixiang'), ('人地生', '人地生', 'rendesheng', 'rendisheng'), ('人地相', '人地相', 'rendexiang', 'rendixiang'), ('砂地植', '砂地植', 'shadezhi', 'shadizhi'), ('说地谈', '說地談', 'shuodetan', 'shuoditan'), ('天雷勾地火', '天雷勾地火', 'tianleigoudehuo', 'tianleigoudihuo'), ('吡贝地尔', '吡貝地爾', 'bibeideer', 'bibeidier'), ('布地奈德', '布地奈德', 'budenaide', 'budinaide'), ('地奥司明', '地奧司明', 'deaosiming', 'diaosiming'), ('地尔硫卓', '地爾硫卓', 'deerliuzhuo', 'dierliuzhuo'), ('地芬尼多', '地芬尼多', 'defenniduo', 'difenniduo'), ('地芬诺酯', '地芬諾酯', 'defennuozhi', 'difennuozhi'), ('地高辛片', '地高辛片', 'degaoxinpian', 'digaoxinpian'), ('地红霉素', '地紅黴素', 'dehongmeisu', 'dihongmeisu'), ('地屈孕酮', '地屈孕酮', 'dequyuntong', 'diquyuntong'), ('地昔帕明', '地昔帕明', 'dexipaming', 'dixipaming'), ('地西泮片', '地西泮片', 'dexipanpian', 'dixipanpian'), ('丁咯地尔', '丁咯地爾', 'dinggedeer', 'dinggedier'), ('伐地那非', '伐地那非', 'fadenafei', 'fadinafei'), ('法舒地尔', '法舒地爾', 'fashudeer', 'fashudier'), ('卡维地洛', '卡維地洛', 'kaweideluo', 'kaweidiluo'), ('米诺地尔', '米諾地爾', 'minuodeer', 'minuodier'), ('普诺地嗪', '普諾地嗪', 'punuodeqin', 'punuodiqin'), ('前列地尔', '前列地爾', 'qianliedeer', 'qianliedier'), ('头孢地尼', '頭孢地尼', 'toubaodeni', 'toubaodini'), ('头孢地嗪', '頭孢地嗪', 'toubaodeqin', 'toubaodiqin'), ('乌拉地尔', '烏拉地爾', 'wuladeer', 'wuladier'), ('茚地那韦', '茚地那韋', 'yindenawei', 'yindinawei'), ('锤地求升', '錘地求升', 'chuideqiusheng', 'chuidiqiusheng'), ('地城霸主', '地城霸主', 'dechengbazhu', 'dichengbazhu'), ('地城迷踪', '地城迷蹤', 'dechengmizong', 'dichengmizong'), ('地底魔神', '地底魔神', 'dedimoshen', 'didimoshen'), ('地底探险', '地底探險', 'deditanxian', 'diditanxian'), ('萘哌地尔', '萘哌地爾', 'naipaideer', 'naipaidier'), ('瓜地里挑', '瓜地裡挑', 'guadelitiao', 'guadilitiao'), ('瓜地里选', '瓜地裡選', 'guadelixuan', 'guadilixuan'), ('漫地里烤', '漫地裡烤', 'mandelikao', 'mandilikao'), ('大克罗地亚', '大克羅地亞', 'dakeluodeya', 'dakeluodiya'), ('蒙地内哥罗', '蒙地內哥羅', 'mengdeneigeluo', 'mengdineigeluo'), ('地高辛', '地高辛', 'degaoxin', 'digaoxin'), ('向地性', '向地性', 'xiangdexing', 'xiangdixing'), ('瓜地里', '瓜地裡', 'guadeli', 'guadili'), ('漫地里', '漫地裡', 'mandeli', 'mandili'), ('地特灵', '地特靈', 'deteling', 'diteling'), ('地卫一', '地衛一', 'deweiyi', 'diweiyi'), ('菊地病', '菊地病', 'judebing', 'judibing'), ('掘地求升', '掘地求升', 'juedeqiusheng', 'juediqiusheng'), ('马尔地夫', '馬爾地夫', 'maerdefu', 'maerdifu'), ('乌鲁地南', '烏魯地南', 'wuludenan', 'wuludinan'), ('地蒽酚', '地蒽酚', 'deenfen', 'dienfen'), ('地巴唑', '地巴唑', 'debazuo', 'dibazuo'), ('地不容', '地不容', 'deburong', 'diburong'), ('地肤子', '地膚子', 'defuzi', 'difuzi'), ('地五会', '地五會', 'dewuhui', 'diwuhui'), ('卤地菊', '鹵地菊', 'ludeju', 'ludiju'), ('阴地蕨', '陰地蕨', 'yindejue', 'yindijue'), ('地灵殿', '地靈殿', 'delingdian', 'dilingdian'), ('甲地孕酮', '甲地孕酮', 'jiadeyuntong', 'jiadiyuntong'), ('氯地孕酮', '氯地孕酮', 'lvdeyuntong', 'lvdiyuntong'), ('地插', '地插', 'decha', 'dicha'), ('地固', '地固', 'degu', 'digu'), ('地暖', '地暖', 'denuan', 'dinuan'), ('克罗地亚', '克羅地亞', 'keluodeya', 'keluodiya'), ('瓜地马拉', '瓜地馬拉', 'guademala', 'guadimala'), ('危地马拉', '危地馬拉', 'weidemala', 'weidimala'), ('相地而衰征', '相地而衰徵', 'xiangdeershuaizheng', 'xiangdiershuaizheng'), ('克罗地亚民主共同体', '克羅地亞民主共同體', 'keluodeyaminzhugongtongti', 'keluodiyaminzhugongtongti'), ('地枫皮', '地楓皮', 'defengpi', 'difengpi'), ('地锦草', '地錦草', 'dejincao', 'dijincao'), ('地西泮', '地西泮', 'dexipan', 'dixipan'), ('圣安地列斯断层', '聖安地列斯斷層', 'shengandeliesiduanceng', 'shengandiliesiduanceng'), ('克罗地亚人', '克羅地亞人', 'keluodeyaren', 'keluodiyaren'), ('地底', '地底', 'dedi', 'didi'), ('危地马拉政府', '危地馬拉政府', 'weidemalazhengfu', 'weidimalazhengfu'), ('克罗地亚议会', '克羅地亞議會', 'keluodeyayihui', 'keluodiyayihui'), ('克罗地亚队', '克羅地亞隊', 'keluodeyadui', 'keluodiyadui'), ('依地酸二钠', '依地酸二鈉', 'yidesuanerna', 'yidisuanerna'), ('危地马拉城', '危地馬拉城', 'weidemalacheng', 'weidimalacheng'), ('矮地茶', '矮地茶', 'aidecha', 'aidicha'), ('地灯', '地燈', 'dedeng', 'dideng'), ('地缝', '地縫', 'defeng', 'difeng'), ('地麦', '地麥', 'demai', 'dimai'), ('叫地地不灵', '叫地地不靈', 'jiaodedebuling', 'jiaodidibuling'), ('坐地起价', '坐地起價', 'zuodeqijia', 'zuodiqijia'), ('地穿甲', '地穿甲', 'dechuanjia', 'dichuanjia'), ('干地拾', '乾地拾', 'gandeshi', 'gandishi'), ('地升', '地升', 'desheng', 'disheng'))
# Paths that hold such a word in the sense of its old reading (sc, tc, the word's old key): they keep it.
KEPT_PATHS = (('毫无|保留地', '毫無|保留地', 'baoliude'), ('毫不|保留地', '毫不|保留地', 'baoliude'), ('保留地|传授', '保留地|傳授', 'baoliude'), ('保留地|奉献', '保留地|奉獻', 'baoliude'), ('保留地|分享', '保留地|分享', 'baoliude'))


class DailyBaoliudeWordsTests(unittest.TestCase):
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
