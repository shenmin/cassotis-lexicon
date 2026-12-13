"""The completion prior of a curated supplement word comes from the lexicon's counts alone (2026-12-12): the general
text's and conversation's counts on jieba's scale (build_external_cedict.completion_count_prior_row), one source, no
curated usage, no curated sources and no floor. The supplement had given each of its words two sources and a floor of
200, which put it above the commoner words of its prefix in the one-key choice, while a lexicon batch's rows of the same
words had 80: a batch word then took the immediate choice as soon as its weight passed the tail of 20, whatever its
use. The rows a full build writes and the rows a batch writes (tools/lexicon_batch/delta.py and count_prior.py of the
IME, which call the same function) are one row."""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_external_cedict as builder

GENERAL = {"一批人": 1215, "一屁股": 1146, "准备好": 26208, "热门词": 50000}
CONVERSATION = {"一批人": 126, "准备好": 7185, "热门词": 9000}
SCALE = 7.0


def count_row(text, traditional=False, layer_kind=0, path_score=0):
    return builder.completion_count_prior_row(
        text, traditional=traditional, general_counts=GENERAL, conversation_counts=CONVERSATION,
        conversation_scale=SCALE, layer_kind=layer_kind, path_score=path_score)


_COUNTS = []
_GENERATED = {}


def lexicon_counts():
    """The lexicon's counts as the build reads them: general text, conversation, and conversation's scale."""
    if not _COUNTS:
        tables = []
        for name in ("general_word_counts.tsv", "conversation_word_counts.tsv"):
            table = {}
            for line in (ROOT / "manifests" / name).read_text(encoding="utf-8-sig").splitlines():
                if line and not line.startswith("#"):
                    fields = line.split("\t")
                    table[fields[0]] = int(fields[1])
            tables.append(table)
        general, conversation = tables
        _COUNTS.extend((general, conversation, sum(general.values()) / max(1, sum(conversation.values()))))
    return _COUNTS


def curated_terms(name):
    """The texts of a curated manifest as the build's term sets hold them: (simplified, traditional)."""
    sc, tc = set(), set()
    for line in (ROOT / "manifests" / name).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(builder._split_text_units(fields[0].strip())) < 2:
            continue
        sc.add(fields[0].strip())
        tc.add(fields[1].strip() if len(fields) > 1 and fields[1].strip() else fields[0].strip())
    return sc, tc


def count_prior(variant, key, strings=False):
    """The generated prior row a word of an earlier batch has since the count rule (2026-12-12): a curated supplement
    word (not a hot term, not a specialist row) the rule's row, its layer and path score as generated and the rest
    from the lexicon's counts; any other the bare row (80, 0, ...) the earlier batches' tests asserted, which ask this
    now."""
    if variant not in _GENERATED:
        rows = {}
        with (ROOT / f"data/generated/dict_completion_prior_{variant}.txt").open(encoding="utf-8") as stream:
            for line in stream:
                fields = line.rstrip("\n").split("\t")
                if len(fields) == 9 and not line.startswith("#"):
                    rows[(fields[0], fields[1])] = tuple(map(int, fields[2:]))
        index = 0 if variant == "sc" else 1
        _GENERATED[variant] = (rows, curated_terms("curated_daily_supplement_phrases.tsv")[index],
                               curated_terms("curated_daily_phrases.tsv")[index])
    rows, supplement, hot = _GENERATED[variant]
    row = rows.get(tuple(key))
    out = (80, 0, 0, 0, 0, 0, 0)
    if key[1] in supplement and key[1] not in hot and not (row and row[5] == 4):
        general, conversation, scale = lexicon_counts()
        layer_kind, path_score = (row[5], row[6]) if row else (0, 0)
        out = builder.completion_count_prior_row(
            key[1], traditional=variant == "tc", general_counts=general, conversation_counts=conversation,
            conversation_scale=scale, layer_kind=layer_kind, path_score=path_score)
    return [str(value) for value in out] if strings else out


def build(rows, traditional=False, **maps):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "dict.txt"
        path.write_text("".join(f"{pinyin}\t{text}\t{weight}\n" for pinyin, text, weight in rows), encoding="utf-8")
        arguments = dict(usage_score_map={}, corpus_frequency_map={}, document_frequency_map={}, persistence_map={},
                         source_hits_map={}, vertical_layer_map={}, curated_hot_terms=set(),
                         curated_low_terms=set(), path_score_map={}, stats_prefix="t",
                         completion_counts=(GENERAL, CONVERSATION, SCALE), traditional=traditional)
        arguments.update(maps)
        prior, _ = builder._build_completion_popularity_prior(path, **arguments)
    return prior


class CountPriorTests(unittest.TestCase):
    def test_a_supplement_word_takes_the_count_row_whatever_the_maps_say(self):
        prior = build([("yipiren", "一批人", 10), ("yipigu", "一屁股", 500)],
                      usage_score_map={"一批人": 0.6, "一屁股": 0.02}, source_hits_map={"一批人": 2, "一屁股": 2},
                      corpus_frequency_map={"一批人": 0.3}, path_score_map={"一屁股": 498},
                      curated_low_terms={"一批人", "一屁股"})
        self.assertEqual(count_row("一批人"), prior[("yipiren", "一批人")])
        self.assertEqual(count_row("一屁股", path_score=498), prior[("yipigu", "一屁股")])
        # Conversation's count on the general text's scale: 126 * 7 is less than 1215, so the general count decides.
        self.assertEqual(prior[("yipiren", "一批人")][1], count_row("一批人")[1])

    def test_no_floor_for_a_word_the_counts_lack(self):
        prior = build([("chashuibiao", "查水表", 600)], usage_score_map={"查水表": 0.02},
                      source_hits_map={"查水表": 2}, curated_low_terms={"查水表"})
        self.assertEqual((80, 0, 0, 0, 0, 0, 0), prior[("chashuibiao", "查水表")])

    def test_more_use_more_popularity(self):
        rows = [("yipigu", "一屁股", 500), ("zhunbeihao", "准备好", 500), ("remenci", "热门词", 500)]
        prior = build(rows, curated_low_terms={text for _, text, _ in rows})
        values = [prior[(pinyin, text)][0] for pinyin, text, _ in rows]
        self.assertEqual(sorted(values), values)
        self.assertLess(values[0], values[1])

    def test_a_hot_term_and_a_specialist_term_keep_their_rules(self):
        prior = build([("yipiren", "一批人", 900), ("yipigu", "一屁股", 500)],
                      usage_score_map={"一批人": 0.95}, source_hits_map={"一批人": 4},
                      curated_hot_terms={"一批人"}, curated_low_terms={"一批人", "一屁股"},
                      exact_only_keys={("yipigu", "一屁股")})
        self.assertNotEqual(count_row("一批人"), prior[("yipiren", "一批人")])
        self.assertGreaterEqual(prior[("yipiren", "一批人")][0], 450)
        self.assertEqual(builder._specialist_completion_prior("一屁股"), prior[("yipigu", "一屁股")])

    def test_a_layer_keeps_its_penalty(self):
        prior = build([("zhunbeihao", "准备好", 500)], vertical_layer_map={"准备好": 2},
                      curated_low_terms={"准备好"})
        row = prior[("zhunbeihao", "准备好")]
        self.assertEqual(count_row("准备好", layer_kind=2), row)
        self.assertGreater(row[4], 0)
        self.assertEqual(2, row[5])

    def test_a_traditional_word_takes_the_counts_of_its_simplified_form(self):
        prior = build([("zhunbeihao", "準備好", 500)], traditional=True, curated_low_terms={"準備好"})
        self.assertEqual(count_row("准备好")[:2], prior[("zhunbeihao", "準備好")][:2])

    def test_the_supplement_needs_the_counts(self):
        with self.assertRaises(ValueError):
            build([("yipigu", "一屁股", 500)], curated_low_terms={"一屁股"}, completion_counts=None)

    def test_the_generated_rows_of_the_supplement_follow_the_rule(self):
        """Every prior row of a supplement word in the generated files is the row a full build gives it now: no
        floor, no row of a batch's own making."""
        general, conversation, scale = builder.load_completion_counts(ROOT)
        common = {}
        for line in (ROOT / "manifests/specialist_common_terms.tsv").read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                word, value = line.split("\t")
                common[word] = int(value)
        terms = ([], [])
        hot = (set(), set())
        for name, sets in (("curated_daily_supplement_phrases.tsv", terms), ("curated_daily_phrases.tsv", hot)):
            for line in (ROOT / "manifests" / name).read_text(encoding="utf-8").splitlines():
                if not line.strip() or line.startswith("#"):
                    continue
                fields = line.split("\t")
                if len(builder._split_text_units(fields[0].strip())) < 2:
                    continue
                for index, text in enumerate((fields[0].strip(), fields[1].strip() or fields[0].strip())):
                    if isinstance(sets[index], set):
                        sets[index].add(text)
                    else:
                        sets[index].append(text)
        import opencc
        tw2s = opencc.OpenCC("tw2s")
        for index, variant in enumerate(("sc", "tc")):
            supplement = set(terms[index]) - hot[index]
            paths = builder._build_completion_path_score_map(builder._load_query_path_prior(
                ROOT / f"data/generated/dict_lm_transition_{variant}.txt"))
            wrong = []
            for line in (ROOT / f"data/generated/dict_completion_prior_{variant}.txt").read_text(
                    encoding="utf-8").splitlines():
                if not line or line.startswith("#"):
                    continue
                fields = line.split("\t")
                text, value = fields[1], tuple(map(int, fields[2:]))
                if text not in supplement or value[5] == 4:
                    continue
                word = tw2s.convert(text) if variant == "tc" else text
                if word in common and value == (113 + common[word] // 10, 0, 0, 1, 0, 0, 0):
                    continue
                row = builder.completion_count_prior_row(
                    text, traditional=variant == "tc", general_counts=general, conversation_counts=conversation,
                    conversation_scale=scale, layer_kind=value[5], path_score=paths.get(text, 0))
                if row != value:
                    wrong.append((fields[0], text, value, row))
            self.assertEqual([], wrong[:10], (variant, len(wrong)))


if __name__ == "__main__":
    unittest.main()
