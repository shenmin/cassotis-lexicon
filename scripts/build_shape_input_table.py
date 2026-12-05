#!/usr/bin/env python3
"""Write the tables for typing a character without its reading: by its strokes (笔画) and by its components (拆字).

Cassotis IME types such a character after u: u and the strokes as h s p n z (横 竖 撇 点 折), or u and the readings of
its components (u niu niu niu for 犇). The tables hold the lexicon's single characters (dict_unihan_{sc,tc}.txt) and
are kept apart from the pinyin dictionaries: nothing of the pinyin build reads them.

Strokes are the five classes of the GB stroke order standard, 1 to 5 for 横 竖 撇 点 折 (提 is 横, 竖钩 竖, 捺 点,
every turning stroke 折).
- Simplified: the Wiktionary appendix "Stroke orders of CJK Unified Ideographs in YES order" (mainland order, CC
  BY-SA 4.0), read at fixed revisions. A character it lacks takes the order composed from its parts (BabelStone's
  IDS, its mainland description, ⿰ ⿱ ⿲ ⿳ of parts the appendix holds), else the order of CNS11643 (Taiwan's).
- Traditional: CNS11643's stroke order (全字庫, 數位發展部, 政府資料開放授權條款第1版), else the appendix, else
  the composed order (the IDS's Taiwan description).
Components: kfcd/chaizi (CC BY 3.0), the variant's file first, then the first level of BabelStone's IDS (the
variant's description; the author waives his rights). A decomposition is kept where every component has a reading:
the lexicon's readings of the component in either variant, and the names of manifests/shape_component_names.tsv.

Lines of a table (tab-separated, after the # header):
- C, the character, its weight (its heaviest reading's), its readings (keys as the dictionary writes them, v for ü;
  the heaviest first, each other one at a fifth of it or more, three at most), its strokes, the source of its
  strokes (Y the appendix, C CNS11643, M composed from its parts), its decompositions (| between them, a space
  between components; a character without any ends with the source of its strokes, no empty field after a tab).
- P, a component and every reading it is typed by.

The sources are downloaded into data/cache/shape_input and checked against their SHA-256 (the appendix at fixed
revisions, chaizi at a fixed commit). A source that changed makes the build stop; the committed tables stay.

usage: build_shape_input_table.py --chars-sc data/generated/dict_unihan_sc.txt
           --chars-tc data/generated/dict_unihan_tc.txt --names manifests/shape_component_names.tsv
           --output-dir data/generated [--cache data/cache/shape_input]
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import io
import pathlib
import re
import time
import urllib.request
import zipfile

YES_TITLE = "Appendix:Stroke_orders_of_CJK_Unified_Ideographs_in_YES_order,_part_{}_of_4"
YES_REVISIONS = {1: 80463142, 2: 86791900, 3: 86791907, 4: 86791917}
CHAIZI_COMMIT = "e177ab54ce4edf255315a60593ffecbd8167e96b"
CHAIZI_URL = f"https://raw.githubusercontent.com/kfcd/chaizi/{CHAIZI_COMMIT}/"
SOURCES = {
    "yes_part1.wiki": (None, "642a37ef6a8ce625a2c1677ce1df3e641434662ba9f4a1cc8428b7b1620ac2d6"),
    "yes_part2.wiki": (None, "28e8fe6d74afd1e59085fa2719c61387d3fdfd50f54f689e46cb01f34a472beb"),
    "yes_part3.wiki": (None, "69f47e993d1178fb3f8b1940d9dacfcf27c59cd98ba0a65aeb04a90adc3bf853"),
    "yes_part4.wiki": (None, "24a65a4ea1c25dff514d121af13022224c6669eeece8ddecb29fa04daca95294"),
    "chaizi-jt.txt": (CHAIZI_URL + "chaizi-jt.txt", "c341a99fc6a4a4f3169279c451ca55057a22603a5d7a520094378f65e817ad26"),
    "chaizi-ft.txt": (CHAIZI_URL + "chaizi-ft.txt", "474659d99bd43573f24c62cc5c4b19b67169f4e1647ebf0249b0762a59f4d2b7"),
    "chaizi-LICENSE": (CHAIZI_URL + "LICENSE", "243ce65e3a5a24669b08b5b6d25e82e961dfc747f841f04f199126a218968100"),
    "IDS.TXT": ("https://www.babelstone.co.uk/CJK/IDS.TXT",
                "cc2a0a97e6a51ed6ebe59870ef2af66e83f3c3c27387d79b4441bb2d791d78b1"),
    "Properties.zip": ("https://data.cns11643.gov.tw/opendata/Properties.zip",
                       "dd5275cbb7a75a4f3211623f47c2e5f90c0bc9f312d0513711a8cc00bdfc62bb"),
    "MapingTables.zip": ("https://data.cns11643.gov.tw/opendata/MapingTables.zip",
                         "605cadc2074cb5399bf03a268ab1f66a52384f08acb27021178c13d041cb87d2"),
}
for _part, _revision in YES_REVISIONS.items():
    SOURCES[f"yes_part{_part}.wiki"] = (
        "https://en.wiktionary.org/w/index.php?title=" + YES_TITLE.format(_part) + f"&oldid={_revision}&action=raw",
        SOURCES[f"yes_part{_part}.wiki"][1])
USER_AGENT = "cassotis-lexicon-build/1.0 (shape input tables)"

# The appendix's stroke symbols in the five classes; every other symbol (the turning strokes) is 折.
STROKE_CLASS = {**{s: "1" for s in "㇐㇀"}, **{s: "2" for s in "㇑㇚丨"}, **{s: "3" for s in "㇒㇓"},
                **{s: "4" for s in "㇔㇏㇝"}}
TURNING = set("㇕㇅㇎㇡㇋㇊㇍㇈㇆㇇㇌㇗㇞㇉ㄣ㇙㇄㇟㇜㇛㇢㇂㇁㇃㇖㇠㇣")
HPJ_IMAGE = "[[File:Cjk m str hpj.svg|15px]]"  # 横撇弯钩 drawn as an image; its rows count 30 more strokes
PUA_TURNING = ""  # 横折折撇 of 专 in a private-use code point
# Rows the appendix gets wrong: 气 writes its last stroke twice.
YES_CORRECTIONS = {"气": "3115"}
# The GB standard's own examples and orders checked by hand: the build stops if the appendix moved away from them.
YES_CHECKS = {"丁": "12", "札": "12345", "雨": "12524444", "门": "425", "这": "4134454", "必": "45434",
              "再": "125211", "以": "5434", "比": "1535", "戈": "1534", "女": "531", "心": "4544", "风": "3534",
              "气": "3115"}
IDC_ARITY = {chr(c): 2 for c in range(0x2FF0, 0x3000)}
IDC_ARITY.update({"⿲": 3, "⿳": 3, "〾": 1, "㇯": 2})
LINEAR = {"⿰": 2, "⿱": 2, "⿲": 3, "⿳": 3}
ROW = re.compile(r"\[\[wikt:([^|\]]+)\|[^\]]*\]\]\s*\|\|(.*?)\|\|\s*(\d+)\s*\|\|\s*([0-9A-Fa-f]+)")


def fetch(cache: pathlib.Path) -> None:
    cache.mkdir(parents=True, exist_ok=True)
    for name, (url, digest) in SOURCES.items():
        path = cache / name
        if path.exists() and (not digest or hashlib.sha256(path.read_bytes()).hexdigest() == digest):
            continue
        for attempt in range(5):
            try:
                request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(request, timeout=120) as response:
                    data = response.read()
                if not digest or hashlib.sha256(data).hexdigest() == digest:
                    path.write_bytes(data)
                    break
            except OSError:
                pass
            time.sleep(2 + 3 * attempt)
        if not path.exists() or (digest and hashlib.sha256(path.read_bytes()).hexdigest() != digest):
            raise SystemExit(f"{name}: not downloaded, or its SHA-256 is no longer {digest} ({url})")


def read_yes(cache: pathlib.Path) -> dict[str, str]:
    orders: dict[str, str] = {}
    for part in YES_REVISIONS:
        for line in (cache / f"yes_part{part}.wiki").read_text(encoding="utf-8").splitlines():
            match = ROW.search(line)
            if not match:
                continue
            ch, symbols, count, code = match.group(1), match.group(2).strip(), int(match.group(3)), match.group(4)
            if len(ch) != 1 or chr(int(code, 16)) != ch or ch in orders:
                continue  # a compatibility ideograph, or a second row of the character
            images = symbols.count(HPJ_IMAGE)
            symbols = symbols.replace(HPJ_IMAGE, "㇈").replace(PUA_TURNING, "㇋")
            if any(s not in STROKE_CLASS and s not in TURNING for s in symbols):
                continue  # an unknown symbol or an alternative ('/'): left to the other sources
            if ch not in YES_CORRECTIONS and len(symbols) != count - 30 * images:
                continue
            orders[ch] = YES_CORRECTIONS.get(ch) or "".join(STROKE_CLASS.get(s, "5") for s in symbols)
    for ch, expected in YES_CHECKS.items():
        if orders.get(ch) != expected:
            raise SystemExit(f"the appendix gives {ch} {orders.get(ch)}, not {expected}")
    return orders


def read_cns(cache: pathlib.Path) -> dict[str, str]:
    to_unicode: dict[str, str] = {}
    with zipfile.ZipFile(cache / "MapingTables.zip") as archive:
        for info in archive.infolist():
            name = info.filename.replace("\\", "/")
            if "/Unicode/" not in "/" + name or not name.lower().endswith(".txt"):
                continue
            for line in io.TextIOWrapper(archive.open(info), encoding="utf-8", errors="replace"):
                fields = line.rstrip("\r\n").split("\t")
                if len(fields) >= 2:
                    try:
                        to_unicode.setdefault(fields[0], chr(int(fields[1], 16)))
                    except ValueError:
                        pass
    orders: dict[str, str] = {}
    with zipfile.ZipFile(cache / "Properties.zip") as archive:
        info = next(i for i in archive.infolist() if i.filename.replace("\\", "/").endswith("CNS_strokes_sequence.txt"))
        for line in io.TextIOWrapper(archive.open(info), encoding="utf-8", errors="replace"):
            fields = line.rstrip("\r\n").split("\t")
            if len(fields) >= 2 and fields[0] in to_unicode and re.fullmatch("[1-5]+", fields[1]):
                orders.setdefault(to_unicode[fields[0]], fields[1])
    return orders


def read_ids(cache: pathlib.Path) -> dict[str, dict[str, str]]:
    """The IDS of each character by source: 'G' (mainland) and 'T' (Taiwan), each the first description that
    names the source, else the first description."""
    out: dict[str, dict[str, str]] = {}
    for line in (cache / "IDS.TXT").read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) < 3 or len(fields[1]) != 1:
            continue
        descriptions = [(d.lstrip("^").split("$")[0], d[d.rfind("(") + 1:]) for d in fields[2:] if d.startswith("^")]
        if not descriptions:
            continue
        out[fields[1]] = {source: next((body for body, tags in descriptions if source in tags), descriptions[0][0])
                          for source in ("G", "T")}
    return out


def ids_parts(body: str) -> list[str] | None:
    """The parts of an IDS at its top operator, each a character or a nested description."""
    if not body or body[0] not in IDC_ARITY:
        return None
    parts, at = [], 1
    for _ in range(IDC_ARITY[body[0]]):
        if at >= len(body):
            return None
        start, need = at, 1
        while need and at < len(body):
            need -= 1
            need += IDC_ARITY.get(body[at], 0)
            at += 1
        parts.append(body[start:at])
    return parts if at == len(body) else None


def composer(primary: dict[str, str], secondary: dict[str, str], ids: dict[str, dict[str, str]], source: str):
    """A character's order from its parts placed one after the other (⿰ ⿱ ⿲ ⿳), each part by its own order."""
    cache: dict[str, str | None] = {}

    def order(ch: str, depth: int = 0) -> str | None:
        if depth > 0 and ch in primary:
            return primary[ch]
        if depth > 0 and ch in secondary:
            return secondary[ch]
        if ch in cache:
            return cache[ch]
        cache[ch] = None
        body = ids.get(ch, {}).get(source, "")
        if len(body) < 3 or body[0] not in LINEAR or len(body) != LINEAR[body[0]] + 1 or depth > 6:
            return None
        pieces = [order(part, depth + 1) for part in body[1:]]
        cache[ch] = None if None in pieces else "".join(pieces)
        return cache[ch]

    return order


def read_chaizi(cache: pathlib.Path, name: str) -> dict[str, list[tuple[str, ...]]]:
    out: dict[str, list[tuple[str, ...]]] = collections.defaultdict(list)
    for line in (cache / name).read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        for description in fields[1:]:
            parts = tuple(description.split())
            if parts not in out[fields[0]]:
                out[fields[0]].append(parts)
    return out


def read_chars(path: pathlib.Path) -> dict[str, list[tuple[str, int]]]:
    """Each single character with its readings and their weights, the heaviest first."""
    readings: dict[str, dict[str, int]] = collections.defaultdict(dict)
    for line in path.read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        if len(fields) < 3 or len(fields[1]) != 1 or not re.fullmatch("[a-z]+", fields[0]):
            continue
        try:
            weight = int(fields[2])
        except ValueError:
            continue
        readings[fields[1]][fields[0]] = max(weight, readings[fields[1]].get(fields[0], -1))
    return {ch: sorted(found.items(), key=lambda item: (-item[1], item[0])) for ch, found in readings.items()}


def shown_readings(readings: list[tuple[str, int]]) -> list[str]:
    top = readings[0][1]
    shown = [reading for reading, weight in readings if weight * 5 >= top and (weight >= 2 or top <= 1)]
    return (shown or [readings[0][0]])[:3]


def read_names(path: pathlib.Path) -> dict[str, list[str]]:
    names: dict[str, list[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split("\t")
        names[fields[0]] = fields[1].split()
    return names


def build(variant: str, chars: dict[str, list[tuple[str, int]]], readings_of: dict[str, list[str]],
          yes: dict[str, str], cns: dict[str, str], ids: dict[str, dict[str, str]],
          chaizi: dict[str, dict[str, list[tuple[str, ...]]]]) -> tuple[list[str], collections.Counter]:
    if variant == "sc":
        first, second, source, own, other = yes, cns, "G", chaizi["jt"], chaizi["ft"]
        compose = composer(yes, {}, ids, "G")
        sources = ((yes, "Y"), (None, "M"), (cns, "C"))
    else:
        first, second, source, own, other = cns, yes, "T", chaizi["ft"], chaizi["jt"]
        compose = composer(cns, yes, ids, "T")
        sources = ((cns, "C"), (yes, "Y"), (None, "M"))
    stats: collections.Counter = collections.Counter()
    used: set[str] = set()
    lines = []
    for ch in sorted(chars, key=lambda c: (-chars[c][0][1], ord(c))):
        strokes, origin = "", ""
        for table, tag in sources:
            found = compose(ch) if table is None else table.get(ch)
            if found:
                strokes, origin = found, tag
                break
        decompositions: list[tuple[str, ...]] = []
        candidates = own.get(ch, []) + other.get(ch, [])
        parts = ids_parts(ids.get(ch, {}).get(source, ""))
        if parts and all(len(p) == 1 for p in parts):
            candidates.append(tuple(parts))
        for parts in candidates:
            if (len(parts) >= 2 and ch not in parts and all(p in readings_of for p in parts)
                    and parts not in decompositions):
                decompositions.append(parts)
        if not strokes and not decompositions:
            stats["left out"] += 1
            continue  # nothing to type it by (a compatibility ideograph of the lexicon)
        used.update(p for parts in decompositions for p in parts)
        stats["chars"] += 1
        stats["strokes " + (origin or "none")] += 1
        stats["decomposed" if decompositions else "not decomposed"] += 1
        # A character without decompositions ends with its stroke source: no empty field after a tab.
        lines.append("\t".join(["C", ch, str(chars[ch][0][1]), " ".join(shown_readings(chars[ch])), strokes,
                                origin, "|".join(" ".join(p) for p in decompositions)]).rstrip("\t"))
    for component in sorted(used, key=ord):
        lines.append("\t".join(["P", component, " ".join(readings_of[component])]))
    stats["components"] = len(used)
    return lines, stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--chars-sc", required=True, type=pathlib.Path)
    parser.add_argument("--chars-tc", required=True, type=pathlib.Path)
    parser.add_argument("--names", required=True, type=pathlib.Path)
    parser.add_argument("--output-dir", required=True, type=pathlib.Path)
    parser.add_argument("--cache", type=pathlib.Path,
                        default=pathlib.Path(__file__).resolve().parent.parent / "data/cache/shape_input")
    args = parser.parse_args()
    fetch(args.cache)
    yes, cns, ids = read_yes(args.cache), read_cns(args.cache), read_ids(args.cache)
    chaizi = {"jt": read_chaizi(args.cache, "chaizi-jt.txt"), "ft": read_chaizi(args.cache, "chaizi-ft.txt")}
    chars = {"sc": read_chars(args.chars_sc), "tc": read_chars(args.chars_tc)}
    readings_of: dict[str, list[str]] = collections.defaultdict(list)
    for variant in ("sc", "tc"):
        for ch, found in chars[variant].items():
            for reading, _weight in found:
                if reading not in readings_of[ch]:
                    readings_of[ch].append(reading)
    for component, names in read_names(args.names).items():
        for name in names:
            if name not in readings_of[component]:
                readings_of[component].append(name)
    readings_of = dict(readings_of)
    for variant in ("sc", "tc"):
        lines, stats = build(variant, chars[variant], readings_of, yes, cns, ids, chaizi)
        header = [
            f"# Strokes and components of the lexicon's {'simplified' if variant == 'sc' else 'traditional'} "
            "single characters: scripts/build_shape_input_table.py.",
            "# C, character, weight, readings, strokes (1-5: 横竖撇点折), stroke source (Y Wiktionary YES order, "
            "C CNS11643, M composed), decompositions (left out where none)",
            "# P, component, readings",
        ]
        path = args.output_dir / f"shape_input_{variant}.txt"
        path.write_text("\n".join(header + lines) + "\n", encoding="utf-8", newline="\n")
        print(variant, dict(stats))


if __name__ == "__main__":
    main()
