#!/usr/bin/env python3
"""O'zbek matnini alifbolar o'rtasida o'giruvchi skript.

Yo'nalishlar:
  latin      -> joriy lotin (1995): o‘, g‘, sh, ch
  new_latin  -> yangi lotin (O‘RQ-1184, 21.10.2026): ö, ğ, ş, ç
  cyrillic   -> kirill (ўзбекча)

Manba alifbo avtomatik aniqlanadi.

Foydalanish:
  python translit.py --to new_latin "O‘zbekiston"         # matn argument
  python translit.py --to cyrillic -i kirish.txt -o chiqish.txt
  python translit.py --to latin --docx hujjat.docx -o natija.docx

Eslatma: kirill -> lotin qoidaviy o'girish. Ruschadan o'zlashgan ayrim
so'zlar (sentyabr -> sentabr kabi) lug'atsiz to'g'ri chiqmasligi mumkin.
"""
import argparse
import re
import sys

APOS = "’"  # tutuq belgisi (yagona shakl)
# o‘ va g‘ dagi belgining barcha uchraydigan variantlari
OKINA = "‘ʻ'`ʼ’"
# tutuq belgisining uchraydigan variantlari
TUTUQ = "’ʼ'`"

VOWELS_LAT = set("aeiouAEIOUöÖ")


def detect(text: str) -> str:
    cyr = len(re.findall(r"[А-Яа-яЎўҚқҒғҲҳЁё]", text))
    new = len(re.findall(r"[ŞşÇçĞğÖö]", text))
    lat = len(re.findall(r"[A-Za-z]", text))
    if cyr > lat:
        return "cyrillic"
    if new > 0:
        return "new_latin"
    return "latin"


# ---------- lotin (eski) -> yangi lotin ----------
def latin_to_new(t: str) -> str:
    t = re.sub(rf"O[{OKINA}]", "Ö", t)
    t = re.sub(rf"o[{OKINA}]", "ö", t)
    t = re.sub(rf"G[{OKINA}]", "Ğ", t)
    t = re.sub(rf"g[{OKINA}]", "ğ", t)
    # s’h (Is’hoq) — ikki alohida tovush, tegilmaydi
    t = re.sub(r"SH", "Ş", t)
    t = re.sub(r"Sh", "Ş", t)
    t = re.sub(r"sh", "ş", t)
    t = re.sub(r"CH", "Ç", t)
    t = re.sub(r"Ch", "Ç", t)
    t = re.sub(r"ch", "ç", t)
    t = re.sub(rf"(?<=[A-Za-zÖöĞğŞşÇç])[{TUTUQ}](?=[A-Za-zÖöĞğŞşÇç])", APOS, t)
    return t


def new_to_latin(t: str) -> str:
    rep = {"Ö": "O‘", "ö": "o‘", "Ğ": "G‘", "ğ": "g‘", "Ş": "Sh", "ş": "sh", "Ç": "Ch", "ç": "ch"}
    out = "".join(rep.get(c, c) for c in t)
    # butunlay bosh harfli so'zlarda SH/CH
    out = re.sub(r"Sh(?=[A-Z])", "SH", out)
    out = re.sub(r"Ch(?=[A-Z])", "CH", out)
    out = re.sub(r"(?<=[A-Z‘])Sh(?![a-z])", "SH", out)
    out = re.sub(r"(?<=[A-Z‘])Ch(?![a-z])", "CH", out)
    return out


# ---------- kirill -> lotin ----------
CYR_BASE = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ж": "j", "з": "z",
    "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "x",
    "ч": "ch", "ш": "sh", "щ": "shch", "ы": "i", "э": "e", "ю": "yu",
    "я": "ya", "ё": "yo", "ў": "o‘", "қ": "q", "ғ": "g‘", "ҳ": "h",
    "ъ": APOS, "ь": "",
}
CYR_VOWELS = set("аеёиоуўэюяыАЕЁИОУЎЭЮЯЫ")


def _case(src: str, lat: str, nxt: str, prev: str = "") -> str:
    if not src.isupper():
        return lat
    if len(lat) == 1:
        return lat.upper()
    # ko'p harfli: SH yoki Sh — qo'shni harf ham bosh bo'lsa SH (AQSH, SHAHAR)
    if (nxt and nxt.isupper()) or (prev and prev.isupper() and not (nxt and nxt.isalpha())):
        return lat.upper()
    return lat[0].upper() + lat[1:]


def cyr_to_latin(t: str) -> str:
    out = []
    n = len(t)
    for i, ch in enumerate(t):
        low = ch.lower()
        prev = t[i - 1] if i > 0 else ""
        nxt = t[i + 1] if i + 1 < n else ""
        if low == "е":
            if not prev or not prev.isalpha() or prev in CYR_VOWELS or prev.lower() in "ъь":
                lat = "ye"
            else:
                lat = "e"
        elif low == "ц":
            if prev and prev.isalpha() and prev in CYR_VOWELS:
                lat = "ts"
            else:
                lat = "s"
        elif low in CYR_BASE:
            lat = CYR_BASE[low]
        else:
            out.append(ch)
            continue
        out.append(_case(ch, lat, nxt, prev))
    res = "".join(out)
    # oy nomlari: sentabr, oktabr (1995 qoidalari)
    res = re.sub(r"tyabr", "tabr", res)
    res = re.sub(r"TYABR", "TABR", res)
    return res


# ---------- lotin -> kirill ----------
LAT_MULTI = [
    ("o‘", "ў"), ("g‘", "ғ"), ("sh", "ш"), ("ch", "ч"), ("yo", "ё"),
    ("yu", "ю"), ("ya", "я"), ("ye", "е"), ("ts", "ц"),
]
LAT_SINGLE = {
    "a": "а", "b": "б", "d": "д", "e": "е", "f": "ф", "g": "г", "h": "ҳ",
    "i": "и", "j": "ж", "k": "к", "l": "л", "m": "м", "n": "н", "o": "о",
    "p": "п", "q": "қ", "r": "р", "s": "с", "t": "т", "u": "у", "v": "в",
    "x": "х", "y": "й", "z": "з", APOS: "ъ",
}


def latin_to_cyr(t: str) -> str:
    # avval normallashtirish: o‘, g‘ va tutuq
    t = re.sub(rf"([OoGg])[{OKINA}]", lambda m: m.group(1) + "‘", t)
    t = re.sub(rf"(?<=[A-Za-z])[{TUTUQ}](?=[A-Za-z])", APOS, t)
    out = []
    i, n = 0, len(t)
    while i < n:
        ch = t[i]
        prev = t[i - 1] if i > 0 else ""
        two = t[i:i + 2]
        # s’h -> сҳ (Isʼhoq)
        matched = False
        for lat, cyr in LAT_MULTI:
            if two.lower() == lat:
                if lat == "ts" and not (prev and prev.lower() in "aeiouo"):
                    break  # so'z boshida ts emas, s+t
                c = cyr.upper() if two[0].isupper() else cyr
                out.append(c)
                i += 2
                matched = True
                break
        if matched:
            continue
        low = ch.lower()
        if low == "e" and (not prev or not prev.isalpha()):
            out.append("Э" if ch.isupper() else "э")
        elif low in LAT_SINGLE:
            c = LAT_SINGLE[low]
            out.append(c.upper() if ch.isupper() else c)
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def convert(text: str, to: str) -> str:
    src = detect(text)
    if src == to:
        return text
    if src == "cyrillic":
        lat = cyr_to_latin(text)
        return lat if to == "latin" else latin_to_new(lat)
    if src == "new_latin":
        lat = new_to_latin(text)
        return lat if to == "latin" else latin_to_cyr(lat)
    # src == latin
    return latin_to_new(text) if to == "new_latin" else latin_to_cyr(text)


def convert_docx(src: str, dst: str, to: str) -> None:
    from docx import Document  # pip install python-docx

    doc = Document(src)

    def runs(container):
        for p in container.paragraphs:
            for r in p.runs:
                yield r
        for tbl in getattr(container, "tables", []):
            for row in tbl.rows:
                for cell in row.cells:
                    yield from runs(cell)

    for r in runs(doc):
        if r.text:
            r.text = convert(r.text, to)
    for s in doc.sections:
        for part in (s.header, s.footer):
            for r in runs(part):
                if r.text:
                    r.text = convert(r.text, to)
    doc.save(dst)


def main() -> None:
    ap = argparse.ArgumentParser(description="O'zbek alifbolari o'rtasida o'girish")
    ap.add_argument("text", nargs="?", help="o'giriladigan matn")
    ap.add_argument("--to", required=True, choices=["latin", "new_latin", "cyrillic"])
    ap.add_argument("-i", "--input", help="kirish .txt fayli")
    ap.add_argument("--docx", help="kirish .docx fayli (formatlash saqlanadi)")
    ap.add_argument("-o", "--output", help="chiqish fayli")
    a = ap.parse_args()

    if a.docx:
        if not a.output:
            sys.exit("--docx bilan -o chiqish fayli kerak")
        convert_docx(a.docx, a.output, a.to)
        return
    if a.input:
        with open(a.input, encoding="utf-8") as f:
            text = f.read()
    elif a.text is not None:
        text = a.text
    else:
        text = sys.stdin.read()
    res = convert(text, a.to)
    if a.output:
        with open(a.output, "w", encoding="utf-8") as f:
            f.write(res)
    else:
        sys.stdout.write(res + ("" if res.endswith("\n") else "\n"))


if __name__ == "__main__":
    main()
