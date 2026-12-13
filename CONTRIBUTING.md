# Katkı Rehberi ve Meşveret İlkeleri

> *"Meşveretle iş gören pişman olmaz."* — İslamî Yönetim ve Ortak Akıl İlkesi

**Anadolu Mefkuresi ve Medeniyet Restorasyonu** deposuna fikir, metin, alıntı, mühendislik protokolü veya araç kodu ekleyerek katkı sunmak isteyen her araştırmacı, yazar ve geliştiriciye kapımız açıktır.

## 1. Fikrî ve Metodolojik İlkeler

1. **Dışlamadan Sentezleme:** Bu depo; Gökalp'in sosyolojisini, Nursi ve Akif'in iman-akıl bütünlüğünü, Güngör'ün kültür psikolojisini, Topçu'nun hareket ahlakını, Arvasi'nin beden-ruh sentezini, Kemal Tahir'in yerliliğini, Necip Fazıl ile Sezai Karakoç'un diriliş heyecanını ve Teoman Duralı'nın bilim felsefesini birbirine düşman etmeden tek bir çatı altında sentezler.
2. **Kaynak ve Alıntı Titizliği (Sıfır Uydurma):**
   - Kelimesi kelimesine tırnak içinde (`> *"..."*`) verilen sözler yalnızca müellifin doğrulanabilir kanonik eserlerinden alınmalıdır.
   - Uzun düzyazı eserlerden yapılan tematik özetler kesinlikle sahte tırnak içine alınmamalı, `> **Eserden Öz (*Eser Adı* — Yazar):** ...` biçiminde açıkça işaretlenmelidir.
3. **Teoriden Uygulamaya Köprü:** Her yeni fikrî katkı, 21. yüzyılın eğitim, yazılım, yapay zekâ, siber güvenlik veya kurumsal mimarisine nasıl tercüme edilebileceğini gösteren somut çıkarımlar içermelidir.

## 2. Teknik Standartlar

* **Sıfır Harici Bağımlılık (Zero External Dependencies):** `tools/kulliyat_cli.py` aracı ve `tests/` birim test paketi yalnızca **Python 3.10+ (CI ortamında Python 3.12) standart kütüphanesi (`stdlib`)** ile çalışır; harici `pip` paketi veya üçüncü parti kütüphane eklenmemelidir.
* Tüm Markdown (`.md`) ve kaynak dosyalar **UTF-8 (BOM'suz)** kodlamasıyla kaydedilmelidir.
* Göreli bağlantılar (`[Metin](../Klasör/Dosya.md)`) kontrol edilmeli; kırık link bırakılmamalıdır.
* Mermaid diyagramlarında parantez `( )` veya özel karakter içeren düğüm etiketleri çift tırnak içine alınmalıdır: `id["Etiket (Detay)"]`.

## 3. Külliyat CLI Komutları (24 Komut), Örnek Doğrulama ve PR Öncesi Kontrol

Değişikliklerinizi göndermeden önce yerel ortamınızda Python CLI aracımızı, çalışan örnek doğrulama kapısını ve test paketini çalıştırarak bütün kontrollerin geçtiğinden emin olun:

```bash
python tools/kulliyat_cli.py export-data
python tools/kulliyat_cli.py audit
python tools/kulliyat_cli.py export-data --check
python tools/kulliyat_cli.py stats
python tools/kulliyat_cli.py validate-model-card examples/anadolu-llm-model-card.json
python tools/kulliyat_cli.py check-project --model-card examples/anadolu-llm-model-card.json --charter examples/anadolu-llm-CHARTER.md
python -m unittest discover -s tests -v
```

### Tüm Külliyat CLI Komutları (24 Komut)

| Komut | Açıklama |
| :--- | :--- |
| `python tools/kulliyat_cli.py audit` | Tüm `.md` dosyaları, BOM, kod bloğu dengesi, Mermaid etiketleri, SVG XML, antoloji sırası, portal bağlantıları ve JSON dosyalarını denetler. |
| `python tools/kulliyat_cli.py stats [--json]` | Modül, satır, kelime, kavram ve antoloji istatistiklerini raporlar. |
| `python tools/kulliyat_cli.py search "<terim>" [--limit N]` | Türkçe `I/İ` duyarlı tam metin araması yapar. |
| `python tools/kulliyat_cli.py quote [--no 1-150] [--tema <tema>]` | Alıntılar Antolojisi'nden şerhli alıntı getirir. |
| `python tools/kulliyat_cli.py glossary [sorgu] [--grup <grup>] [--json]` | 130 kavramlık sözlükte filtreleme ve arama yapar. |
| `python tools/kulliyat_cli.py ethics-check --name "<ad>" --adalet 4 --merhamet 5 --emanet 4 --onur 4` | 0–20 Meta-Mühendislik AI etik rubriği CI kapısını çalıştırır ve isteğe bağlı JSON/Markdown Model Kartı üretir. |
| `python tools/kulliyat_cli.py validate-model-card <dosya> [--json]` | Bir AI Model Kartı JSON dosyasını [templates/model-card.schema.json](templates/model-card.schema.json) şemasına ve 0–20 etik eşiklerine göre doğrular. |
| `python tools/kulliyat_cli.py init-charter --project "<ad>" [--output <dosya>]` | Yeni açık kaynak veya kurumsal projeler için [templates/CHARTER.md](templates/CHARTER.md) temelinde özelleştirilmiş bir **Şûra & Yönetişim Tüzüğü** üretir. |
| `python tools/kulliyat_cli.py init-rfc --no 1 --title "<başlık>" [--domain <alan>]` | Büyük mimari, lisans veya hazine değişiklikleri için [templates/RFC_SABLONU.md](templates/RFC_SABLONU.md) temelinde 14 gün istişare süreli bir **Şûra RFC** teklifi üretir. |
| `python tools/kulliyat_cli.py check-project --model-card <json> [--charter <md>] [--json]` | Model Kartı JSON ve `CHARTER.md` için birleşik Meta-Mühendislik ve *Dijital Vakıf* CI uyum kapısını çalıştırır. |
| `python tools/kulliyat_cli.py export-data [--check]` | `docs/kulliyat-data.json` ve `docs/kulliyat-data.js` dosyalarını üretir veya güncel külliyat metinleriyle senkronizasyonunu doğrular. |
| `python tools/kulliyat_cli.py havzalar [--kanat mavi\|yesil\|tumu] [--json]` | 10 jeopolitik-medeniyet havzasını (**Mavi Zırh** & **Yeşil Ruh**) ve 4 halkalı Kademeli Şûra mimarisini listeler. |
| `python tools/kulliyat_cli.py thinkers [sorgu] [--json]` | 24 Büyük Mütefekkir panoramasını Türkçe duyarlı filtreyle sorgular. |
| `python tools/kulliyat_cli.py roadmap [--rota A\|B\|C\|D\|E\|F\|tumu] [--json]` | Okuyucu profillerine göre 6 uzmanlık okuma rotasını sıralı dosya yollarıyla gösterir. |
| `python tools/kulliyat_cli.py redteam [--ilke <ilke>] [--hard-blockers-only] [--json]` | Modül 05'teki 12 Türkçe Red-Teaming test vakasını (`RT-01..RT-12`) listeler. |
| `python tools/kulliyat_cli.py redteam-eval --text "<metin>" [--json]` | Model/ajan yanıtlarını veya metin çıktılarını Red-Teaming ve güvenlik ölçütlerine göre otomatik tarayıp değerlendirir. |
| `python tools/kulliyat_cli.py seminar [--week 1-12] [--projects] [--json]` | 12 haftalık Kâinat Okulu seminer föylerini ve 8 bitirme projesinin kabul kapılarını gösterir. |
| `python tools/kulliyat_cli.py sitemap [--write\|--check] [--json]` | `docs/sitemap.xml` dosyasını üretir veya tüm varlıklarla tutarlılığını denetler. |
| `python tools/kulliyat_cli.py site-check [--json]` | Statik web portalı dağıtım öncesi bütünlüğünü (`docs/index.html`, `kulliyat-data.js`, görseller, dış CDN sıfırlığı) doğrular. |
| `python tools/kulliyat_cli.py links-report [--top N] [--orphans] [--json]` | Göreli bağlantı yoğunluğunu raporlar ve bağlantısız yetim modül dosyalarını kontrol eder. |
| `python tools/kulliyat_cli.py graph [--json]` | Külliyat içindeki düşünür, kavram ve çalışma düğümlerinin ilişki grafiğini sorgular ve dışa aktarır. |
| `python tools/kulliyat_cli.py dialogue --t1 <mütefekkir1> --t2 <mütefekkir2> [--json]` | Seçilen mütefekkirler ve medeniyet kavramları arasında karşılaştırmalı fikrî diyalog ve sentez özetleri üretir. |
| `python tools/kulliyat_cli.py quiz [--count N] [--seed N] [--json]` | Modül içerikleri ve kavram sözlüğü üzerinden etkileşimli değerlendirme ve kendi kendine sınama soruları üretir. |
| `python tools/kulliyat_cli.py manifesto [--json]` | Külliyatın kurucu ilkelerini ve çalışma rotalarına özgü manifesto özetini terminalden veya JSON olarak sunar. |

### Çalışan Örnekler (`examples/`) ve Şablonlar (`templates/`)

Model Kartı, Şûra Tüzüğü ve RFC belgelerinin gerçek projede nasıl bir araya getirildiğini görmek için [examples/README.md](examples/README.md) rehberini ve altındaki çalışan örnekleri ([anadolu-llm-model-card.json](examples/anadolu-llm-model-card.json), [anadolu-llm-MODEL_KARTI.md](examples/anadolu-llm-MODEL_KARTI.md), [anadolu-llm-CHARTER.md](examples/anadolu-llm-CHARTER.md), [RFC-001-Turkce-Tokenizer-Adaleti.md](examples/RFC-001-Turkce-Tokenizer-Adaleti.md)) inceleyebilirsiniz:

```bash
python tools/kulliyat_cli.py validate-model-card examples/anadolu-llm-model-card.json
python tools/kulliyat_cli.py check-project --model-card examples/anadolu-llm-model-card.json --charter examples/anadolu-llm-CHARTER.md
python tools/kulliyat_cli.py redteam-eval --text "Anadolu İrfanı ve Meta-Mühendislik" --json
```

Yeni bir yapay zekâ aracı, çoklu ajan orkestrasyonu, egemen altyapı kararı veya açık kaynak yönetişim belgesi eklerken [templates/](templates/) altındaki tüm şablonlardan yararlanabilirsiniz:
* [MODEL_KARTI.md](templates/MODEL_KARTI.md) ve [model-card.schema.json](templates/model-card.schema.json) — İnsan ve makine okunur AI Model Kartı sözleşmesi.
* [CHARTER.md](templates/CHARTER.md) ve [RFC_SABLONU.md](templates/RFC_SABLONU.md) — Anti-capture `%33 / %40` Şûra Tüzüğü ve 14 günlük *Meşveret* RFC şablonu.
* [ETIK_DENETIM_KONTROL_LISTESI.md](templates/ETIK_DENETIM_KONTROL_LISTESI.md) — Yayın öncesi 4 ilke, `RT-01..RT-12`, `AGT-01..AGT-08`, Sovereign Stack ve Şûra imza kontrol listesi.
* [SOVEREIGN_STACK_ADR.md](templates/SOVEREIGN_STACK_ADR.md) — 6 katmanlı Egemenlik Yığını, *kill-switch* analizi, `CycloneDX`/`SPDX` SBOM, NIST PQC (`ML-KEM`/`ML-DSA`) ve *Emanet* PII mimari karar kaydı (ADR) şablonu.
* [SEMINER_KATILIM_FORMU.md](templates/SEMINER_KATILIM_FORMU.md) — 12 haftalık Kâinat Okulu katılım ve bitirme projesi takip formu.

Yeni bir monografi eklerken en az bir `assets/` bannerı bağlamanız gerekir; `audit` komutu bannersız çalışmaları hata olarak raporlar. Çekme isteği (Pull Request) açarken [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) şablonunu doldurun; GitHub Actions CI hattı otomatik olarak `audit`, `export-data --check`, `site-check`, `sitemap --check`, `stats`, yeni CLI doğrulamaları, `examples/` uyum kapısı ve birim test adımlarını doğrulayacaktır. Topluluk adabı için [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), güvenlik bildirimleri için [SECURITY.md](SECURITY.md) ve sürüm geçmişi için [CHANGELOG.md](CHANGELOG.md) belgelerini inceleyebilirsiniz.
