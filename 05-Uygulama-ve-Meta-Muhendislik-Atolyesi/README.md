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

## ⚡ 5 Dakikada Hızlı Başlangıç: Etik Denetim & Dijital Vakıf Kurulumu

Hiçbir harici paket (`pip`) kurmadan, yalnızca Python 3.10+ standart kütüphanesiyle depo kök dizininden uçtan uca bir yapay zekâ etik kapısı ve *Dijital Vakıf* yönetişim kurulumu çalıştırabilirsiniz:

### 1. Etik Denetim Kapısını Çalıştır ve Model Kartı Üret (`ethics-check`)

Projenizi 4 medeniyet ilkesi (`adalet`, `merhamet`, `emanet`, `onur`) üzerinden `0–5` puanlayarak hem makine okunur JSON hem de Türkçe Markdown Model Kartı üretin (geçer eşik: toplam `>= 14/20` ve her ilke `>= 2`):

```bash
python tools/kulliyat_cli.py ethics-check \
  --name "Anadolu-LLM" \
  --adalet 4 --merhamet 5 --emanet 4 --onur 4 \
  --write-json build/model-card.json \
  --write-card build/MODEL_KARTI.md
```

### 2. Model Kartı JSON'unu CI Hattında Şemaya Göre Doğrula (`validate-model-card`)

Üretilen JSON çıktısının [model-card.schema.json](../templates/model-card.schema.json) sözleşmesine, toplam puan tutarlılığına ve sert taban kurallarına uyduğunu doğrulayın (`--json` ile makine okunur CI raporu alın):

```bash
python tools/kulliyat_cli.py validate-model-card build/model-card.json
python tools/kulliyat_cli.py validate-model-card build/model-card.json --json
```

### 3. Projenin Şûra & Dijital Vakıf Tüzüğünü Başlat (`init-charter`)

[CHARTER.md](../templates/CHARTER.md) şablonundan projenize özel anti-capture (`%33` kurumsal / `%40` coğrafî tavan) ve 4 halkalı *Dijital Vakıf* yönetişim tüzüğünü oluşturun (mevcut dosyanın üzerine yazmak için `--force` ekleyebilirsiniz):

```bash
python tools/kulliyat_cli.py init-charter \
  --project "Anadolu-LLM" \
  --maintainer "Dijital Vakıf Şûra Ekibi" \
  --output build/CHARTER.md
```

### 4. 10 Havza ve 4 Halkalı Şûra Mimarisini İncele (`havzalar`)

Projenizin hangi medeniyet havzası (*Mavi Zırh* / *Yeşil Ruh*) ve hangi kademeli Şûra halkasıyla (1. İlim–Dil, 2. İktisat–Dijital Vakıf, 3. Teknoloji–*Sovereign Stack*, 4. Meşveret–Tahkim) hizalandığını terminalden sorgulayın:

```bash
python tools/kulliyat_cli.py havzalar --kanat tumu
python tools/kulliyat_cli.py havzalar --kanat mavi --json
```

---

## ⚙️ Depodaki Çalışan Araçlar

* **Python Külliyat CLI Aracı ([kulliyat_cli.py](../tools/kulliyat_cli.py)):**
  - `python tools/kulliyat_cli.py audit` — Tüm `.md` dosyaları, BOM, kod bloğu dengesi, Mermaid etiketleri, antoloji sırası, portal bağlantıları ve JSON dosyalarını denetler.
  - `python tools/kulliyat_cli.py stats` — Modül, satır, kelime, kavram ve antoloji istatistiklerini raporlar.
  - `python tools/kulliyat_cli.py search "<terim>"` — Türkçe I/İ duyarlı tam metin araması yapar.
  - `python tools/kulliyat_cli.py quote` — Alıntılar Antolojisi'nden şerhli alıntı getirir (`--no 1-100`).
  - `python tools/kulliyat_cli.py glossary "<terim>"` — 100 kavramlık sözlükte filtreleme ve arama yapar.
  - `python tools/kulliyat_cli.py ethics-check --name "<ad>" --adalet 4 --merhamet 5 --emanet 4 --onur 4` — 0–20 etik denetim CI kapısını çalıştırır ve JSON/Markdown Model Kartı üretir.
  - `python tools/kulliyat_cli.py validate-model-card <dosya.json>` — Model Kartı JSON dosyasını `templates/model-card.schema.json` şemasına göre doğrular.
  - `python tools/kulliyat_cli.py init-charter --project "<ad>" --output CHARTER.md` — `templates/CHARTER.md` şablonundan projeye özel Şûra ve Dijital Vakıf tüzüğü üretir.
  - `python tools/kulliyat_cli.py init-rfc --no 1 --title "<başlık>" --domain "<alan>"` — `templates/RFC_SABLONU.md` şablonundan 14 günlük Şûra istişare teklifi (RFC) başlatır.
  - `python tools/kulliyat_cli.py seminar [--week 1..12] [--projects] [--json]` — 12 haftalık Kâinat Okulu seminer föylerini ve 8 bitirme projesinin kabul kapılarını sorgular.
  - `python tools/kulliyat_cli.py havzalar [--kanat tumu|mavi|yesil] [--json]` — 10 jeopolitik-medeniyet havzasını ve 4 halkalı Şûra Birliği mimarisini listeler.
  - `python tools/kulliyat_cli.py thinkers [sorgu] [--json]` — 20 Büyük Mütefekkir panoramasını Türkçe duyarlı filtreyle sorgular.
  - `python tools/kulliyat_cli.py roadmap [--rota A|B|C|D|E|tumu] [--json]` — 5 uzmanlık okuma rotasını sıralı dosya yollarıyla gösterir.
  - `python tools/kulliyat_cli.py redteam [--ilke <ilke>] [--hard-blockers-only] [--json]` — 12 Türkçe Red-Teaming test vakasını (`RT-01..RT-12`) listeler.
  - `python tools/kulliyat_cli.py check-project --model-card <json> [--charter <md>] [--json]` — Model Kartı ve `CHARTER.md` için tek komutlu Meta-Mühendislik CI uyum kapısı çalıştırır.
  - `python tools/kulliyat_cli.py export-data` — Web portalı için `docs/kulliyat-data.json` ve `docs/kulliyat-data.js` verisini üretir (`--check` ile doğrular).
  - `python tools/kulliyat_cli.py sitemap [--write|--check] [--json]` — `docs/sitemap.xml` dosyasını üretir veya tüm görsel varlıklarla uyumluluğunu doğrular.
  - `python tools/kulliyat_cli.py site-check [--json]` — Canlı dağıtım öncesi statik portal bütünlüğünü, BOM/JSON geçerliliğini ve dış CDN sıfırlığını denetler.
  - `python tools/kulliyat_cli.py links-report [--top N] [--orphans] [--json]` — Göreli Markdown bağlantı yoğunluğunu raporlar ve yetim modül dosyalarını tespit eder.
* **Hazır Şablonlar ([templates/](../templates/)):** [model-card.schema.json](../templates/model-card.schema.json), [MODEL_KARTI.md](../templates/MODEL_KARTI.md), [CHARTER.md](../templates/CHARTER.md), [RFC_SABLONU.md](../templates/RFC_SABLONU.md) ve [SEMINER_KATILIM_FORMU.md](../templates/SEMINER_KATILIM_FORMU.md) şablonları.
* **Etkileşimli Web Portalı ([Canlı Site](https://anadolu-mefkuresi.netlify.app) · [docs/index.html](../docs/index.html)):** Tarayıcı üzerinden `Ctrl+K` evrensel arama, Light/Dark tema, yıldızlı Okuma Listem, 29 çalışma keşfi, 100 alıntı + 100 kavram sözlüğü arama, 5 okuma rotası + 12 haftalık seminer ilerleme takibi, 12 vakalı Red-Teaming matrisi ve JSON/Markdown dışa aktarımlı **0–20 Meta-Mühendislik Hesaplayıcısı** sunar.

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
