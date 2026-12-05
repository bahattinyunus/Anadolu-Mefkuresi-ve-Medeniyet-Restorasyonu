---
name: Yeni Banner veya Görsel İyileştirme Önerisi
about: Monografiler, modüller veya web portalı için yeni bir tematik banner ya da mevcut görselde iyileştirme önerin.
title: "[Görsel] "
labels: enhancement, design
---

## 1. Hedef Modül veya Bileşen

- [ ] Ana Kapak / Hero Banner (`README.md` / `README.en.md` / `docs/`)
- [ ] `01-Fay-Hatti-ve-Kriz`
- [ ] `02-Anadolu-Sentezi-ve-Restorasyon`
- [ ] `03-Gelecek-Projeksiyonu-ve-Teknoloji`
- [ ] `04-Referans-ve-Kulliyat`
- [ ] `05-Uygulama-ve-Meta-Muhendislik-Atolyesi`
- [ ] Mimari Diyagram / Harita / Portal Galerisi

## 2. Öneri Türü

- [ ] Yeni tematik banner ekleme (`assets/<ad>-banner.jpg` veya `.png`)
- [ ] Mevcut bannerı yüksek çözünürlük / tipografi / kompozisyon açısından yenileme
- [ ] Yeni mimari şema, harita veya kavramsal infografik önerisi

## 3. İlgili Dosyalar

Görselin bağlanacağı monografi, modül README'si veya mevcut `assets/` dosya adını yazın:

- Hedef metin dosyası: `...`
- Yenilenecek mevcut görsel (varsa): `assets/...`

## 4. Kavramsal ve Estetik Tarif

Anadolu Mefkuresi'nin estetik diline (Selçuklu/Osmanlı geometrisi, hat/tezhip dengesi, mimari derinlik ve çağdaş mühendislik çizgisi) uygun kompozisyonu, ana sembolleri, renk paletini ve verilmek istenen ana mesajı açıklayın:

- **Ana Tema ve Semboller:**
- **Renk Paleti / Atmosfer:**
- **Görsel Üzerinde Metin (Varsa):** *(Mümkünse hatasız Türkçe karakterli, kısa ve okunaklı başlık önerin.)*

## 5. Teknik Özellikler ve Erişilebilirlik

- **Önerilen Dosya Adı:** `assets/<kucuk-harf-tireli-ad>.jpg`
- **En-Boy Oranı ve Çözünürlük:** *(Örn. 16:9 geniş yatay banner, 1920x1080 veya 4K)*
- **Erişilebilir `alt` Metni Önerisi:** *(Ekran okuyucular için görseli özetleyen 1–2 cümle)*

## 6. Telif, Lisans ve Doğrulama Kontrol Listesi

- [ ] Önerilen/eklenecek görsel özgün üretimdir veya MIT lisansı ile uyumlu açık kaynaklı bir varlıktır.
- [ ] Görselin ekleneceği monografi ve portal galerisi (`docs/`) için `python tools/kulliyat_cli.py audit` ve `export-data` adımları göz önünde bulundurulmuştur (bkz. [CONTRIBUTING.md](../../CONTRIBUTING.md)).
