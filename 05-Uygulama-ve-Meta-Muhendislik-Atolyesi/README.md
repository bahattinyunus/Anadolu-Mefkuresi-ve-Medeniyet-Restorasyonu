[← Ana Sayfa](../README.md) | [← Modül 4: Referans ve Külliyat](../04-Referans-ve-Kulliyat/README.md)

# Modül 05 — Uygulama ve Meta-Mühendislik Atölyesi

![Modül 05: Uygulama ve Meta-Mühendislik Atölyesi](../assets/modul-05-uygulama-ve-kod.jpg)

> **Modülün Ana Sorusu:** *"Teorik medeniyet tasavvurunu, Anadolu İrfanı'nı ve ahlak ölçülerini yazılımda, yapay zekâ hizalamasında, egemen sistem mimarisinde ve haftalık fikir halkalarında nasıl somut protokollere ve çalışan araçlara dönüştürürüz?"*

---

## 🛠️ Atölyenin Amacı: Fikirden Koda Köprü

Ana manifestomuzun son cümlesi nettir: *"Bu kod, sadece sosyal bilimlerde değil; yazılımda, yapay zekada ve uzay teknolojilerinde ete kemiğe bürünecektir."* Modül 05, ilk dört modülde kurulan felsefî ve tarihî omurgayı **mühendislerin, araştırmacıların ve topluluk liderlerinin doğrudan uygulayabileceği teknik şartnamelere ve müfredat araçlarına** dönüştürür.

---

## 📚 Uygulama Kılavuzları

| Sıra | Protokol / Kılavuz | Somut Çıktılar | Hedef Kitle |
| :---: | :--- | :--- | :--- |
| **23** | [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) | 0–5 puanlı rubrik, YAML/JSON Model Kartı, 12 Türkçe Red-Teaming vakası ve 3 alan denetimi | AI/ML mühendisleri, ürün yöneticileri, veri bilimciler |
| **24** | [Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) | 6 katmanlı açık kaynak referans yığını, *air-gapped* bulut, SBOM, NIST PQC göçü ve tatbikatlar | Sistem mimarları, siber güvenlik uzmanları, Ar-Ge ekipleri |
| **25** | [Seminer ve Fikir Halkası El Kitabı](Seminer-ve-Fikir-Halkasi-El-Kitabi.md) | 12 haftalık kolaylaştırıcı föyleri, *Meşveret* moderasyon kuralları, 8 bitirme projesi ve rubriği | Üniversite toplulukları, öğretmenler, fikir halkaları |
| **26** | [Türkçe Veri Egemenliği ve Külliyat LLM Rehberi](Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md) | Türkçe morfoloji ve tokenizer vergisi, OCR/normalizasyon, MinHash/PII temizliği ve atıf doğrulamalı RAG | NLP/LLM mühendisleri, veri küratörleri, kütüphaneciler |
| **27** | [Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md) | RFC yaşam döngüsü, *Şûra Meclisi* tüzüğü, etik lisanslama, şeffaf hazine ve hazır şablonlar | Açık kaynak liderleri, teknoloji vakıfları, yazılım toplulukları |

---

## ⚙️ Depodaki Çalışan Araçlar

* **Python Külliyat CLI Aracı ([kulliyat_cli.py](../tools/kulliyat_cli.py)):**
  - `python tools/kulliyat_cli.py audit` — Tüm `.md` dosyaları, BOM, kod bloğu dengesi, Mermaid etiketleri, antoloji sırası, portal bağlantıları ve JSON dosyalarını denetler.
  - `python tools/kulliyat_cli.py stats` — Modül, satır, kelime, kavram ve antoloji istatistiklerini raporlar.
  - `python tools/kulliyat_cli.py search "<terim>"` — Türkçe I/İ duyarlı tam metin araması yapar.
  - `python tools/kulliyat_cli.py quote` — Alıntılar Antolojisi'nden şerhli alıntı getirir (`--no 1-100`).
  - `python tools/kulliyat_cli.py glossary "<terim>"` — 100 kavramlık sözlükte filtreleme ve arama yapar.
  - `python tools/kulliyat_cli.py ethics-check --name "<ad>" --adalet 4 --merhamet 5 --emanet 4 --onur 4` — 0–20 etik denetim CI kapısını çalıştırır ve Model Kartı üretir.
  - `python tools/kulliyat_cli.py export-data` — Web portalı için `docs/kulliyat-data.json` ve `docs/kulliyat-data.js` verisini üretir (`--check` ile doğrular).
* **Hazır Şablonlar ([templates/](../templates/)):** `model-card.schema.json`, `MODEL_KARTI.md` ve `CHARTER.md` şablonları.
* **Etkileşimli Web Portalı ([docs/index.html](../docs/index.html)):** Tarayıcı üzerinden 27 çalışma keşfi, 100 alıntı + 100 kavram sözlüğü arama, 5 okuma rotası ilerleme takibi ve JSON/Markdown dışa aktarımlı **0–20 Meta-Mühendislik Hesaplayıcısı** sunar.

---

## 🔄 Fikirden Üretime İş Akışı

```mermaid
flowchart LR
    A["Modül 1-3: Medeniyet İlkeleri (Adalet, Merhamet, Emanet, İnsan Onuru)"] --> B["Etik Denetim Rubriği ve Model Kartı"]
    B --> C["6 Katmanlı Egemenlik Yığını ve Türkçe LLM Hattı"]
    C --> D["Red-Teaming, PQC Tatbikatları ve Sürekli CLI/CI Denetimi"]
    D --> E["Vakıf & Şûra Yönetişimi ve 12 Haftalık Seminer Üretimi"]
```

---

[← Önceki Modül: Referans ve Külliyat](../04-Referans-ve-Kulliyat/README.md) | [Ana Sayfa](../README.md) | [İlk Kılavuz: AI Hizalama ve Etik Denetim Çerçevesi →](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md)
