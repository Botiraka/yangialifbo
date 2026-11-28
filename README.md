# yangialifbo — `ozbek-imlo` skilli

Янги ўзбек тили алифбоси ва имло учун SKILL.

O‘zbek tilidagi matnlarni imlo qoidalari bo‘yicha tekshirish va lotin, kirill hamda yangi lotin alifbosi o‘rtasida o‘girish uchun Claude skilli.

## Tarkibi
- `SKILL.md` — Claude uchun yo‘riqnoma
- `references/imlo-qoidalari.md` — VM 339 (24.08.1995) asosiy imlo qoidalarining qisqa bayoni
- `references/yangi-alifbo.md` — O‘RQ-1184 (21.10.2026) bo‘yicha yangi alifbo va harflar mosligi
- `scripts/translit.py` — alifbo o‘girish skripti (txt, docx)

## Skriptdan foydalanish
```bash
pip install python-docx   # faqat .docx uchun
python scripts/translit.py --to new_latin "O‘zbekiston Respublikasi"
python scripts/translit.py --to cyrillic -i matn.txt -o natija.txt
python scripts/translit.py --to latin --docx hujjat.docx -o natija.docx
```

## Claude'ga o‘rnatish
**Claude (claude.ai / desktop):** «Code → Download ZIP» orqali yuklab oling, arxivni oching, papka nomini `ozbek-imlo` deb o‘zgartirib qayta zip qiling va Claude → Customize → Skills bo‘limida yuklang.

**Claude Code:**
```bash
git clone https://github.com/Botiraka/yangialifbo ~/.claude/skills/ozbek-imlo
```

## Litsenziya
MIT — har kim bepul ishlatishi, o‘zgartirishi va tarqatishi mumkin.

## Manbalar
- O‘zbek tilining asosiy imlo qoidalari, VM 24.08.1995 yildagi 339-son qarori: https://lex.uz/docs/1625271
- O‘RQ-1184-son Qonun, 21.10.2026
