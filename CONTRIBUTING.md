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

## 3. Külliyat CLI Komutları ve Gönderim (Pull Request) Öncesi Kontrol

Değişikliklerinizi göndermeden önce yerel ortamınızda Python CLI aracımızı ve test paketini çalıştırarak bütün kontrollerin geçtiğinden emin olun:

```bash
python tools/kulliyat_cli.py export-data
python tools/kulliyat_cli.py audit
python tools/kulliyat_cli.py export-data --check
python tools/kulliyat_cli.py stats
python -m unittest discover -s tests -v
```

### Sık Kullanılan ve Yeni CLI Komutları

| Komut | Açıklama |
| :--- | :--- |
| `python tools/kulliyat_cli.py havzalar [--kanat mavi\|yesil\|tumu] [--json]` | 10 jeopolitik-medeniyet havzasını (**Mavi Zırh** & **Yeşil Ruh**) ve 4 halkalı Kademeli Şûra mimarisini listeler. |
| `python tools/kulliyat_cli.py validate-model-card <dosya>` | Bir AI Model Kartı JSON dosyasını [templates/model-card.schema.json](templates/model-card.schema.json) şemasına ve 0–20 etik eşiklerine göre doğrular (`--help` ile tüm seçenekleri görebilirsiniz). |
| `python tools/kulliyat_cli.py init-charter` | Yeni açık kaynak veya kurumsal projeler için [templates/CHARTER.md](templates/CHARTER.md) temelinde özelleştirilmiş bir **Şûra & Yönetişim Tüzüğü** üretir (`--help` ile parametreleri görebilirsiniz). |
| `python tools/kulliyat_cli.py init-rfc --no 1 --title "<başlık>" [--domain <alan>]` | Büyük mimari, lisans veya hazine değişiklikleri için [templates/RFC_SABLONU.md](templates/RFC_SABLONU.md) temelinde 14 gün istişare süreli bir **Şûra RFC** teklifi üretir. |
| `python tools/kulliyat_cli.py seminar [--week 1-12] [--projects] [--json]` | 12 haftalık Kâinat Okulu seminer föylerini ve 8 bitirme projesinin kabul kapılarını gösterir. |
| `python tools/kulliyat_cli.py site-check` | Statik web portalı dağıtım öncesi bütünlüğünü (`docs/index.html`, `kulliyat-data.js`, görseller, SEO dosyaları) doğrular. |
| `python tools/kulliyat_cli.py sitemap [--write\|--check]` | `docs/sitemap.xml` dosyasını üretir veya tüm varlıklarla tutarlılığını denetler. |
| `python tools/kulliyat_cli.py links-report [--top N] [--orphans]` | Göreli bağlantı yoğunluğunu raporlar ve bağlantısız yetim modül dosyalarını kontrol eder. |
| `python tools/kulliyat_cli.py export-data --check` | `docs/kulliyat-data.json` ve `docs/kulliyat-data.js` dosyalarının güncel külliyat metinleriyle bire bir senkronize olduğunu doğrular (güncellemek için `--check` olmadan çalıştırın). |

Yeni bir yapay zekâ aracı veya açık kaynak yönetişim belgesi eklerken [templates/](templates/) altındaki [MODEL_KARTI.md](templates/MODEL_KARTI.md), [model-card.schema.json](templates/model-card.schema.json), [CHARTER.md](templates/CHARTER.md), [RFC_SABLONU.md](templates/RFC_SABLONU.md) ve [SEMINER_KATILIM_FORMU.md](templates/SEMINER_KATILIM_FORMU.md) şablonlarından yararlanabilirsiniz. Yeni bir monografi eklerken en az bir `assets/` bannerı bağlamanız gerekir; `audit` komutu bannersız çalışmaları hata olarak raporlar. Çekme isteği (Pull Request) açarken [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) şablonunu doldurun; GitHub Actions CI hattı otomatik olarak `audit`, `export-data --check`, `site-check`, `sitemap --check`, `stats` ve birim test adımlarını doğrulayacaktır. Topluluk adabı için [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), güvenlik bildirimleri için [SECURITY.md](SECURITY.md) ve sürüm geçmişi için [CHANGELOG.md](CHANGELOG.md) belgelerini inceleyebilirsiniz.
