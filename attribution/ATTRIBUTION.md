# Attribution (Public)

This repository may publish generated lexicon artifacts that include entries
derived from external open data sources.

## CC-CEDICT

- Name: CC-CEDICT Chinese-English Dictionary
- Homepage: https://www.mdbg.net/chinese/dictionary?page=cc-cedict
- Download: https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz
- License: CC BY-SA 4.0
- Copyright holder: MDBG and CC-CEDICT contributors

Notes:

- The raw source file is not committed in this repository.
- This repository stores transformed dictionary artifacts only.

## THUOCL

- Name: THUOCL (Tsinghua Open Chinese Lexicon)
- Homepage: https://github.com/thunlp/THUOCL
- Download: https://github.com/thunlp/THUOCL/archive/refs/heads/master.zip
- License: MIT (see [upstream LICENSE](https://github.com/thunlp/THUOCL/blob/master/LICENSE)
  and [included notice](THUOCL-LICENSE.txt))
- Copyright holder: THUNLP and THUOCL contributors

Notes:

- THUOCL is used as an external broad-coverage word list with DF statistics.
- Filtered `THUOCL_IT` and `THUOCL_medical` subsets are also used as isolated
  vertical-layer candidate sources.
- The raw source archive is not committed in this repository.
- A reviewed animal/husbandry subset is kept in
  [thuocl_reviewed_animals.tsv](../manifests/vertical/thuocl_reviewed_animals.tsv),
  with explicit readings and upstream DF values. These add-only specialist terms
  use low exact weights, not general-frequency or character-popularity boosts.
- Additional cleaned three-to-ten-character entries from the IT, animal,
  finance, car, food, law and medical categories are recorded in
  [thuocl_specialist_admissions.tsv](../manifests/vertical/thuocl_specialist_admissions.tsv).
  The pinned source revision, checksum and filtering counts are recorded in
  [the admission report](../reports/thuocl_specialist_admissions.json).
- Prediction eligibility is separate from admission: catalogue-only entries
  are excluded from short-prefix and Tab prediction. Familiar general-use
  expressions are explicitly reviewed in
  [specialist_common_terms.tsv](../manifests/specialist_common_terms.tsv),
  without inventing corpus counts or changing existing dictionary weights.

## jieba dict.txt

- Name: jieba dictionary (`jieba/dict.txt`)
- Homepage: https://github.com/fxsjy/jieba
- Download: https://raw.githubusercontent.com/fxsjy/jieba/master/jieba/dict.txt
- License: MIT
- Copyright holder: Sun Junyi and jieba contributors

Notes:

- jieba word frequencies are used as ranking signal in external broad profile.
- Raw source file is not committed in this repository.

## OpenCC STPhrases

- Name: OpenCC dictionary (STPhrases)
- Homepage: https://github.com/BYVoid/OpenCC
- Download: https://raw.githubusercontent.com/BYVoid/OpenCC/master/data/dictionary/STPhrases.txt
- License: Apache-2.0
- Copyright holder: OpenCC contributors

## Unicode Unihan (Readings)

- Name: Unicode Unihan Database (`Unihan_Readings.txt`)
- Homepage: https://www.unicode.org/ucd/
- Download: https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip
- License: Unicode-3.0
- Copyright holder: Unicode Consortium

## Wiktionary zh titles (ns0)

- Name: Wikimedia zhwiktionary title dump (namespace 0)
- Homepage: https://dumps.wikimedia.org/zhwiktionary/latest/
- Download: https://dumps.wikimedia.org/zhwiktionary/latest/zhwiktionary-latest-all-titles-in-ns0.gz
- License: CC BY-SA 4.0 (as part of Wikimedia content licensing)
- Copyright holder: Wikimedia contributors

Notes:

- This repository uses titles as lexical seeds for daily wording, colloquial phrases, and chat-style expressions.
- Filtered title subsets are also used as lightweight lexical supplements for the isolated gaming and game-development vertical layers.
- Raw dump files are not committed in this repository.

## Wikipedia zh titles (ns0)

- Name: Wikimedia zhwiki title dump (namespace 0)
- Homepage: https://dumps.wikimedia.org/zhwiki/latest/
- Download: https://dumps.wikimedia.org/zhwiki/latest/zhwiki-latest-all-titles-in-ns0.gz
- License: CC BY-SA 4.0 (as part of Wikimedia content licensing)
- Copyright holder: Wikimedia contributors

Notes:

- This repository uses titles as external ranking/coverage signals for the broad profile.
- Filtered title subsets are also used as conservative lexical supplements for the isolated gaming and game-development vertical layers.
- Raw dump files are not committed in this repository.

## Wikimedia Pageviews Top (zh.wikipedia)

- Name: Wikimedia REST Pageviews Top API (zh.wikipedia)
- Homepage: https://wikitech.wikimedia.org/wiki/Analytics/AQS/Pageviews
- Endpoint: https://wikimedia.org/api/rest_v1/metrics/pageviews/top/zh.wikipedia/all-access/{year}/{month}/all-days
- License: CC BY-SA 4.0 (as part of Wikimedia content licensing)
- Copyright holder: Wikimedia contributors

Notes:

- This repository uses aggregated monthly top-pageview counts as ranking signal only.
- API responses are cached locally during build and are not committed as raw source dumps.

## Godot Docs zh-cn title index

- Name: Godot Docs zh-cn title index (`searchindex.js`)
- Homepage: https://docs.godotengine.org/zh-cn/stable/
- Download: https://docs.godotengine.org/zh-cn/stable/searchindex.js
- License: CC BY 3.0
- Copyright holder: Godot contributors

Notes:

- This repository uses filtered Chinese documentation titles as the main term source for the isolated game-development vertical layer.
- Cached source payloads may be stored locally during build but are not committed as raw source dumps.

## Getty AAT zh architectural terms

- Name: Getty Art & Architecture Thesaurus (AAT) Chinese architectural terms
- Homepage: https://www.getty.edu/research/tools/vocabularies/aat/
- Endpoint: https://vocab.getty.edu/sparql.json
- License: ODC-By 1.0
- Copyright holder: Getty Vocabulary Program / J. Paul Getty Trust

Notes:

- This repository queries Chinese-prefLabel architecture terms from Getty AAT
  through the official SPARQL endpoint.
- The imported set is limited to isolated architecture terminology layers and
  does not share the daily/chat preferred-term path.
- Query responses are cached locally during build and are not committed as raw
  source dumps.

## Wikidata zh architecture terms / landmarks

- Name: Wikidata Query Service architecture terms and landmark entities (Chinese labels/aliases)
- Homepage: https://www.wikidata.org/wiki/Wikidata:Main_Page
- Endpoint: https://query.wikidata.org/sparql
- License: CC0-1.0
- Copyright holder: Wikidata contributors

Notes:

- This repository queries Chinese labels and aliases for architectural elements,
  architectural styles, and architectural landmarks.
- The imported set is used only in isolated architecture vertical layers and
  is weighted conservatively to avoid overriding the main everyday lexicon.
- Query responses are cached locally during build and are not committed as raw
  source dumps.

## Wikidata zh gaming / game-engine entities

- Name: Wikidata Query Service gaming entities and game-engine entities (Chinese labels/aliases)
- Homepage: https://www.wikidata.org/wiki/Wikidata:Main_Page
- Endpoint: https://query.wikidata.org/sparql
- License: CC0-1.0
- Copyright holder: Wikidata contributors

Notes:

- This repository queries Chinese labels and aliases for video games, video-game series, genres, consoles, and game engines.
- Query responses are cached locally during build and are not committed as raw source dumps.

## MeSH descriptor catalog

- Name: Medical Subject Headings (MeSH) descriptor catalog
- Homepage: https://www.nlm.nih.gov/mesh/meshhome.html
- Download: https://nlmpubs.nlm.nih.gov/projects/mesh/MESH_FILES/xmlmesh/desc2026.xml
- License: NLM MeSH terms and conditions
- Copyright holder: U.S. National Library of Medicine

Notes:

- This repository uses MeSH descriptor records as the medical concept whitelist
  for the isolated medicine vertical layer.
- The raw XML catalog is cached locally during build and is not committed in
  this repository.

## Wikidata zh medical entities (MeSH-linked)

- Name: Wikidata Query Service medical entities (Chinese labels/aliases linked to MeSH)
- Homepage: https://www.wikidata.org/wiki/Wikidata:Main_Page
- Endpoint: https://query.wikidata.org/sparql
- License: CC0-1.0
- Copyright holder: Wikidata contributors

Notes:

- This repository queries Chinese labels and aliases for Wikidata items that
  expose a linked MeSH descriptor ID.
- Query results are filtered against the imported MeSH descriptor catalog before
  they are used in the isolated medicine vertical layer.
- Query responses are cached locally during build and are not committed as raw
  source dumps.

## chinese-poetry

- Name: chinese-poetry (Classical Chinese poetry database)
- Homepage: https://github.com/chinese-poetry/chinese-poetry
- Download: https://raw.githubusercontent.com/chinese-poetry/chinese-poetry/master/
  (`全唐诗/唐诗三百首.json`, `蒙学/qianjiashi.json`, `宋词/宋词三百首.json`,
  and the full Tang and Song corpora for the poems of the school curriculum)
- License: MIT (see [included notice](CHINESE-POETRY-LICENSE.txt))
- Copyright holder: JackeyGao and chinese-poetry contributors

Notes:

- The poems themselves are in the public domain; the dataset supplies their
  texts. Lines of 4 to 11 characters of the school curriculum, 唐诗三百首,
  千家诗 and 宋词三百首 are exact rows of the supplement manifest
  (`exact_rank_exact_only`: found when the whole line is typed, no completions),
  converted to simplified characters and to OpenCC `s2tw` traditional forms.
- The raw dataset is not committed in this repository.

## LCCC

- Name: LCCC (Large-scale Cleaned Chinese Conversation), LCCC-large; Wang et al.,
  "A Large-Scale Chinese Short-Text Conversation Dataset", NLPCC 2020
- Homepage: https://github.com/thu-coai/CDial-GPT
- Download: https://huggingface.co/datasets/silver/lccc (`lccc_large.jsonl.gz`)
- License: MIT (see [included notice](LCCC-LICENSE.txt))
- Copyright holder: lemon234071 (CDial-GPT)

Notes:

- Only word occurrence counts are used: how often the utterances hold each
  dictionary word as a word, counted as the general text is
  ([conversation_word_counts.tsv](../manifests/conversation_word_counts.tsv)),
  and the conversation frequency tables generated from them
  (`data/generated/dict_conversation_frequency_{sc,tc}.txt`). No utterance is
  stored in this repository.
- The dataset filtered sensitive words, so a word it does not hold is no
  evidence that the word is rare.
- The raw dataset is not committed in this repository.

## SUN Haifeng's Wubi 86 tables

- Name: 海峰五笔 Wubi 86 character and word tables (`GBK.tab`, `Word.tab`)
- Homepage: https://github.com/mike-fabian/ibus-table-chinese
- Download: https://raw.githubusercontent.com/mike-fabian/ibus-table-chinese/e0dd8bfdff9e0d2194c8e57f1ded606fb53e29c1/tables/wubi-haifeng/
- License: BSD 3-Clause (see [included notice](WUBI-HAIFENG-LICENSE.txt))
- Copyright holder: SUN Haifeng

Notes:

- They give the code table of the IME's Wubi/pinyin mixed scheme,
  `data/generated/wubi86_table.txt` (`scripts/build_wubi86_table.py`): the
  characters under their Wubi 86 full and short codes and the words under
  their codes, in the tables' order. Codes the tables leave empty take the
  characters' tolerant codes and dictionary words coded by the Wubi 86
  word-code rule.
- The table is separate from the pinyin dictionaries: nothing of their build
  reads it, and it is not counted in the lexicon's size.
- The source files are downloaded at a fixed commit and checked against their
  SHA-256; they are not committed in this repository.

## Wiktionary: Stroke orders of CJK Unified Ideographs in YES order

- Name: Appendix "Stroke orders of CJK Unified Ideographs in YES order", parts 1 to 4
- Homepage: https://en.wiktionary.org/wiki/Appendix:Stroke_orders_of_CJK_Unified_Ideographs_(YES_order)
- Download: the wikitext of the four parts at revisions 80463142, 86791900,
  86791907 and 86791917 (`index.php?title=...&oldid=...&action=raw`)
- License: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
- Copyright holder: Wiktionary contributors

Notes:

- The appendix gives the stroke order of each character in the CJK stroke
  symbols, after the PRC standards. The build maps each symbol to the five
  classes of the GB stroke order standard (horizontal, vertical, left-falling,
  dot, turning) and writes the mainland orders of the simplified stroke table,
  `data/generated/shape_input_sc.txt` (`scripts/build_shape_input_table.py`).
  Rows whose symbols do not add up to their stroke count, or hold an unknown
  symbol, are left out, and one row is corrected.
- The source files are not committed in this repository.

## CNS11643 全字庫

- Name: 全字庫 (CNS11643 中文標準交換碼全字庫) open data: `Properties.zip`
  (stroke orders, `CNS_strokes_sequence.txt`) and `MapingTables.zip` (CNS to
  Unicode), release 20261028
- Homepage: https://www.cns11643.gov.tw/ (open data: https://data.cns11643.gov.tw/opendata/)
- License: 政府資料開放授權條款第1版 (Open Government Data License, version 1.0,
  https://data.gov.tw/license)
- Provider: 數位發展部 (Ministry of Digital Affairs, Taiwan)

Notes:

- 本資料庫的繁體筆畫表使用數位發展部「全字庫」開放資料（2026年，版本
  20261028）之筆順屬性與 Unicode 對照表，依政府資料開放授權條款第1版利用。
- They give the stroke orders of the traditional stroke table,
  `data/generated/shape_input_tc.txt`, and of the simplified characters that
  the Wiktionary appendix lacks and that cannot be composed from their parts.
- The source files are downloaded and checked against their SHA-256; they are
  not committed in this repository.

## kfcd/chaizi

- Name: 漢語拆字字典 (`chaizi-jt.txt`, `chaizi-ft.txt`)
- Homepage: https://github.com/kfcd/chaizi
- Download: https://raw.githubusercontent.com/kfcd/chaizi/e177ab54ce4edf255315a60593ffecbd8167e96b/
- License: CC BY 3.0 (see [included notice](CHAIZI-LICENSE.txt))
- Copyright holder: kfcd (開放詞典)

Notes:

- They give the decompositions of the component tables
  (`data/generated/shape_input_{sc,tc}.txt`). A decomposition is kept only
  where every component can be typed by a reading; the rows are otherwise
  unchanged.
- The source files are downloaded at a fixed commit and checked against their
  SHA-256; they are not committed in this repository.

## BabelStone IDS

- Name: Ideographic Description Sequences for CJK Unified Ideographs (`IDS.TXT`, file date 2025-06-27)
- Homepage: https://www.babelstone.co.uk/CJK/IDS.HTML
- Download: https://www.babelstone.co.uk/CJK/IDS.TXT
- License: free use; the author, Andrew West, states that IDS sequences are
  facts not eligible for copyright and waives any copyright claims to the
  file's presentation format (see the file's header)
- Copyright holder: none claimed

Notes:

- The first level of each character's description (its mainland description
  for the simplified table, its Taiwan description for the traditional one)
  adds decompositions to the component tables, and a character of the
  simplified table that the Wiktionary appendix lacks takes its stroke order
  composed from its parts (side by side or stacked) where the appendix holds
  every part.
- The source file is downloaded and checked against its SHA-256; it is not
  committed in this repository.

## Unicode CLDR annotations and emoji-test.txt

- Name: Unicode Common Locale Data Repository, release 49: the Chinese emoji
  annotations (`common/annotations/zh.xml`, `zh_Hant.xml` and
  `common/annotationsDerived/zh.xml`, `zh_Hant.xml`), and `emoji-test.txt` of
  Emoji 18.0 as CLDR's tools carry it
- Homepage: https://cldr.unicode.org/
- Download: https://raw.githubusercontent.com/unicode-org/cldr/release-49/
- License: Unicode-3.0 (see [included notice](UNICODE-LICENSE.txt))
- Copyright holder: Unicode, Inc.

Notes:

- They give the emoji tables (`data/generated/emoji_{sc,tc}.txt`): the emoji
  whose Chinese name a word is, or whose keywords hold it, with the Emoji
  version of each; the words typed most take the emoji of a reviewed list
  (`manifests/emoji_words.tsv`) instead.
- The source files are downloaded at a fixed release and checked against their
  SHA-256; they are not committed in this repository.
