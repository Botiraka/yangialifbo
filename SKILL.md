---
name: ozbek-imlo
description: O‘zbek matnini imlo qoidalari (VM 339, 1995) bo‘yicha tekshirish va tuzatish, hamda lotin, kirill va yangi lotin alifbosi (ş, ç, ö, ğ — O‘RQ-1184, 2026) o‘rtasida o‘girish. O‘zbekcha справка, xat, hujjat yoki jadvalni tekshirish, imlosini tuzatish yoki alifbosini o‘zgartirish so‘ralganda ishlating.
---

# O‘zbek imlosi va alifbolari

Bu skill o‘zbek tilidagi matnni rasmiy qoidalar bo‘yicha tekshiradi va alifbolar o‘rtasida o‘giradi. Tashqi xizmat kerak emas: qoidalar `references/` papkasida, o‘girish skripti `scripts/translit.py` faylida.

## Qachon ishlatiladi
- «Imlosini tekshir», «xatolarini tuzat», «orfografiya» deb so‘ralganda.
- «Kirillga o‘gir», «lotinga o‘gir», «yangi alifboga o‘tkaz» deb so‘ralganda.
- O‘zbekcha rasmiy hujjat (справка, xizmat xati, taklif) tayyorlab bo‘lingach, yakuniy tekshiruv sifatida.

## 1. Imlo tekshiruvi

1. Avval `references/imlo-qoidalari.md` ni o‘qing (10-bo‘limdagi «tez-tez uchraydigan xatolar» jadvali alohida muhim).
2. Matnni quyidagi tartibda ko‘rib chiqing:
   - **Harf belgilari:** o‘/g‘ da `‘` (U+2018) yoki `ʻ`, tutuqda `’` (U+2019). Apostrof `'` va `` ` `` belgilari to‘g‘rilanadi. Bir hujjatda bitta shakl ishlatiladi.
   - **h / x, q / k, o / a** aralashuvi (xamkorlik → hamkorlik, xudud → hudud).
   - **Tutuq belgisi:** ta’sir, e’lon, ma’lumot, san’at, mas’ul.
   - **Sana va tartib sonlar:** 2026-yil 21-oktabr, 1-ilova, 3-band. Rim raqamidan keyin chiziqcha yo‘q.
   - **Oy nomlari:** sentabr, oktabr (sentyabr, oktyabr emas).
   - **Qo‘shib / ajratib / chiziqcha bilan yozish** (5–7-bo‘limlar): ishlab chiqarish, sotib olish, qabul qilish — ajratib; qabulxona, ommabop — qo‘shib; el-yurt, sen-chi — chiziqcha.
   - **Bosh harflar** (8-bo‘lim): davlat oliy organlarida har bir so‘z, vazirlik va idoralarda faqat birinchi so‘z bosh harf bilan.
   - **Qo‘shimchalar** (4-bo‘lim): tilagim, tayog‘i; tokka, chopiqqa; unda, bundan.
3. **Natijani bering:** tuzatilgan matn va undan keyin o‘zgarishlar ro‘yxati («nima → nimaga, qaysi qoida»). Hujjat foydalanuvchiniki bo‘lsa, faylni o‘z formatida (.docx → .docx) qaytaring.
4. **Ehtiyot bo‘ling:**
   - Ma’no, raqamlar, nomlar va iqtiboslarni o‘zgartirmang.
   - Rasmiy hujjatlardagi qonun va qaror nomlarini aynan qoldiring.
   - Shubhali holatda tuzatishni «taklif» deb belgilang, majburiy deb emas. To‘liq qoida matni: https://lex.uz/docs/1625271

## 2. Alifbo o‘girish

Skript manba alifboni o‘zi aniqlaydi:

```bash
python scripts/translit.py --to new_latin "O‘zbekiston"            # -> Özbekiston
python scripts/translit.py --to cyrillic -i matn.txt -o matn_kir.txt
python scripts/translit.py --to latin --docx hujjat.docx -o hujjat_lot.docx   # formatlash saqlanadi
```

`--to` qiymatlari: `latin` (amaldagi, o‘ g‘ sh ch), `new_latin` (ş ç ö ğ), `cyrillic`.

- Yangi alifbo bo‘yicha harflar mosligi va nozikliklar `references/yangi-alifbo.md` faylida.
- **Muhim:** yangi alifbo qonuni (O‘RQ-1184, 21.10.2026) imzolangandan **olti oy o‘tib** kuchga kiradi. Shu sanagacha rasmiy hujjatlar amaldagi lotin yoki kirill yozuvida tayyorlanadi. Foydalanuvchi aniq so‘ramasa, rasmiy hujjatni yangi alifboga o‘tkazmang.
- **Skriptning cheklovlari (kirill → lotin):** ruschadan o‘zlashgan ayrim so‘zlarda yumshatish belgisi tushib qoladi (мебель → mebel, kirillga qaytarganda «мебел»). *ц* so‘z boshida va undoshdan keyin *s*, unlidan keyin *ts* bo‘ladi. O‘girishdan keyin atoqli otlar va o‘zlashmalarni ko‘z bilan tekshiring.
- Tilmoch kabi tashqi xizmat ulangan bo‘lsa, natijani u bilan solishtirish mumkin, lekin bu skillning o‘zi yetarli.
