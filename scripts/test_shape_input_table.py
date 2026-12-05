"""The tables for typing a character by its strokes or its components (scripts/build_shape_input_table.py): every
character of the lexicon that has a stroke order or a decomposition is there, the common ones with both; the
mainland order in the simplified table and Taiwan's in the traditional one; every component typable by a reading."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_shape_input_table as builder


def read_table(variant):
    chars, components = {}, {}
    for line in (ROOT / "data" / "generated" / f"shape_input_{variant}.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        fields = line.split("\t")
        if fields[0] == "C":
            # A character without decompositions has no field for them.
            chars[fields[1]] = (fields[2:] + [""] * 5)[:5]
        else:
            components[fields[1]] = fields[2].split()
    return chars, components


def read_singles(variant):
    weights = {}
    for line in (ROOT / "data" / "generated" / f"dict_unihan_{variant}.txt").read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        if len(fields) >= 3 and len(fields[1]) == 1 and fields[2].lstrip("-").isdigit():
            weights[fields[1]] = max(int(fields[2]), weights.get(fields[1], -1))
    return weights


class ShapeInputTableTests(unittest.TestCase):
    def test_rows_are_well_formed(self):
        for variant in ("sc", "tc"):
            chars, components = read_table(variant)
            for ch, (weight, readings, strokes, origin, decompositions) in chars.items():
                self.assertEqual(1, len(ch), ch)
                self.assertTrue(weight.lstrip("-").isdigit(), ch)
                self.assertRegex(readings, r"^[a-z]+( [a-z]+){0,2}$", ch)
                self.assertRegex(strokes, r"^[1-5]*$", ch)
                self.assertIn(origin, ("Y", "C", "M", ""), ch)
                self.assertTrue(strokes or decompositions, ch)
                for parts in filter(None, decompositions.split("|")):
                    for part in parts.split(" "):
                        self.assertTrue(components.get(part), (variant, ch, part))
            for component, readings in components.items():
                self.assertTrue(all(re.fullmatch("[a-z]+", r) for r in readings), component)

    def test_every_character_of_the_lexicon_is_there(self):
        for variant in ("sc", "tc"):
            chars, _ = read_table(variant)
            singles = read_singles(variant)
            missing = [ch for ch, weight in singles.items() if ch not in chars]
            self.assertLessEqual(len(missing), 2, (variant, missing[:10]))
            common = [ch for ch, weight in singles.items() if weight >= 100 and ch in chars]
            self.assertEqual([], [ch for ch in common if not chars[ch][2]], variant)
            decomposed = sum(1 for ch in common if chars[ch][4])
            self.assertGreaterEqual(decomposed / len(common), 0.97, variant)
            rare = [ch for ch, weight in singles.items() if 1 <= weight < 100 and ch in chars]
            self.assertGreaterEqual(sum(1 for ch in rare if chars[ch][2]) / len(rare), 0.999, variant)
            self.assertGreaterEqual(sum(1 for ch in rare if chars[ch][4]) / len(rare), 0.94, variant)

    def test_the_simplified_table_takes_the_mainland_order(self):
        chars, _ = read_table("sc")
        for ch, strokes in {"丁": "12", "札": "12345", "雨": "12524444", "再": "125211", "这": "4134454",
                            "以": "5434", "必": "45434", "门": "425", "气": "3115", "风": "3534"}.items():
            self.assertEqual(strokes, chars[ch][2], ch)
            self.assertEqual("Y", chars[ch][3], ch)
        # Composed from its parts where the appendix lacks the character (沝 沝).
        self.assertEqual(("2534" * 4, "M"), tuple(chars["㵘"][2:4]))

    def test_the_traditional_table_takes_taiwans_order(self):
        chars, _ = read_table("tc")
        self.assertEqual(("41112514554", "C"), tuple(chars["這"][2:4]))
        self.assertEqual("C", chars["說"][3])

    def test_components_are_typed_by_their_usual_names(self):
        for variant in ("sc", "tc"):
            chars, components = read_table(variant)
            for component, name in {"辶": "zou", "阝": "er", "灬": "huo", "攵": "wen", "疒": "bing", "𥫗": "zhu",
                                    "𧾷": "zu", "氵": "shui", "亻": "ren", "扌": "shou"}.items():
                self.assertIn(name, components.get(component, []), (variant, component))
            for ch, parts in {"犇": "牛 牛 牛", "垚": "土 土 土", "囧": "囗 儿 冂"}.items():
                self.assertIn(parts, chars[ch][4].split("|"), (variant, ch))
        self.assertIn("龙 天", read_table("sc")[0]["䶮"][4].split("|"))

    def test_readings_show_the_heavier_ones(self):
        self.assertEqual(["xing", "hang"], builder.shown_readings([("xing", 525), ("hang", 378), ("heng", 1)]))
        self.assertEqual(["lv"], builder.shown_readings([("lv", 435), ("lu", 1)]))
        self.assertEqual(["a", "b", "c"], builder.shown_readings([("a", 1), ("b", 1), ("c", 1), ("d", 1)]))

    def test_composition_places_the_parts_one_after_another(self):
        ids = {"X": {"G": "⿰AB", "T": "⿰AB"}, "Y": {"G": "⿱XA", "T": "⿱XA"}, "Z": {"G": "⿴AB", "T": "⿴AB"}}
        order = builder.composer({"A": "12", "B": "345"}, {}, ids, "G")
        self.assertEqual("12345", order("X"))
        self.assertEqual("1234512", order("Y"))
        self.assertIsNone(order("Z"))
        self.assertEqual(["⿰AB", "C"], builder.ids_parts("⿱⿰ABC"))


if __name__ == "__main__":
    unittest.main()
