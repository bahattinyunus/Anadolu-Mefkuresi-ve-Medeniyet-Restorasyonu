# Güvenlik Politikası ve Sorumlu Bildirim Rehberi

> *"Emaneti ehline vermek ve insan onurunu korumak, yalnızca hukukî bir yükümlülük değil; mühendislik ahlakının temel şartıdır."*

**Anadolu Mefkuresi ve Medeniyet Restorasyonu** külliyatı; statik web portalı (`docs/`), sıfır harici bağımlılıklı Python CLI aracı (`tools/kulliyat_cli.py`) ve yapay zekâ etik/yönetişim şablonları (`templates/`) ile açık kaynak olarak geliştirilmektedir. Bu belge, depodaki teknik bileşenler için güvenlik kapsamını ve sorumlu zafiyet bildirimi (*responsible disclosure*) sürecini tanımlar.

## 1. Kapsam ve Desteklenen Sürümler

Bu depo sürekli entegrasyon (*trunk-based development*) modeliyle `main` dalı üzerinden güncellenir. Güvenlik yamaları doğrudan `main` dalına uygulanır ve GitHub Pages dağıtımı otomatik olarak yenilenir.

| Bileşen | Konum | Durum |
| :--- | :--- | :--- |
| Statik Külliyat Web Portalı | `docs/` | Destekleniyor (`main`) |
| Külliyat Denetim ve Üretim CLI'ı | `tools/kulliyat_cli.py` | Destekleniyor (`main`, Python 3.10–3.12 stdlib) |
| AI Etik & Yönetişim Şablonları / JSON Şeması | `templates/` | Destekleniyor (`main`) |
| CI/CD ve Dağıtım İş Akışları | `.github/workflows/` | Destekleniyor (`main`) |

## 2. Güvenlik Mimarisi İlkeleri

1. **Sıfır Harici Bağımlılık (*Zero External Dependencies*):** `tools/kulliyat_cli.py` ve `tests/` yalnızca Python standart kütüphanesi (`stdlib`) kullanır; tedarik zinciri (*supply-chain*) saldırı yüzeyi asgari düzeydedir.
2. **İstemci Tarafı Statik Portal:** `docs/` altındaki web portalı herhangi bir sunucu taraflı oturum, veritabanı veya kullanıcı takip betiği (*telemetry/analytics*) çalıştırmaz; kişisel veri (PII) toplamaz.
3. **Otomatik Bütünlük Kapıları:** GitHub Actions iş akışları her değişiklikte BOM, kırık bağlantı, kod bloğu dengesi, portal veri eşitlemesi ve birim testlerini denetler.
4. **Etik ve Kırmızı Takım (*Red-Teaming*) Çerçevesi:** Yapay zekâ model kartları ve proje uyum kapıları, [AI Hizalama ve Etik Denetim Çerçevesi](05-Uygulama-ve-Meta-Muhendislik-Atolyesi/AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) ve [Egemenlik Yığını Mimarisi](05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) ilkelerine uygun olarak tasarlanır.

## 3. Kapsam İçi ve Kapsam Dışı Bildirimler

### Kapsam İçi (Güvenlik Bildirimi Gerektiren Durumlar)

- **Statik Portal (`docs/`):** DOM tabanlı XSS, HTML/Markdown enjeksiyonu, güvenli olmayan `innerHTML` kullanımı, CSP veya harici kaynak yükleme ihlalleri.
- **Python CLI (`tools/kulliyat_cli.py`):** Yol geçişi (*path traversal*), güvensiz dosya yazımı, komut/kabuk enjeksiyonu, düzenli ifade hizmet engelleme (*ReDoS*) veya hatalı JSON ayrıştırma kaynaklı çökme/atlatma.
- **AI Etik ve Şema Doğrulama (`templates/`):** `model-card.schema.json` veya `validate-model-card` / `check-project` kapılarında zorunlu güvenlik/etik eşiklerinin (`13/20` veya *hard-blocker* kurallarının) atlatılmasına yol açan mantık açıkları.
- **CI/CD İş Akışları (`.github/workflows/`):** Aşırı yetkili `GITHUB_TOKEN` izinleri, çekme isteği (*pull_request_target*) enjeksiyonu veya güvenilmeyen eylem sürümü riskleri.

### Kapsam Dışı (Standart Issue ile Bildirilecek Durumlar)

- Metinlerdeki yazım, imla, kaynak veya kırık bağlantı hataları (lütfen [.github/ISSUE_TEMPLATE/hata-veya-duzeltme.md](.github/ISSUE_TEMPLATE/hata-veya-duzeltme.md) şablonunu kullanın).
- Fikrî/akademik tartışmalar veya yeni içerik önerileri (lütfen [.github/ISSUE_TEMPLATE/yeni-calisma.md](.github/ISSUE_TEMPLATE/yeni-calisma.md) şablonunu kullanın).
- Yalnızca kullanıcının kendi yerel ortamında tam yetkiyle çalıştırdığı kasıtlı dosya değişiklikleri.

## 4. Sorumlu Bildirim Süreci (*Responsible Disclosure*)

Bir güvenlik açığı tespit ettiğinizde lütfen **herkese açık bir GitHub Issue veya Pull Request açmayın**. Bunun yerine aşağıdaki adımları izleyin:

1. **Özel Güvenlik Bildirimi (Önerilen):** GitHub deposundaki **Security → Advisories → Report a vulnerability** (*Private Vulnerability Reporting*) ekranını kullanarak ayrıntılı bir rapor gönderin.
2. **Rapor İçeriği:** Mümkünse aşağıdaki bilgileri ekleyin:
   - Etkilenen dosya(lar) ve satır aralığı
   - Zafiyetin türü ve potansiyel etkisi
   - Yeniden üretme adımları (*Proof of Concept* / minimal örnek)
   - Varsa önerilen düzeltme yaklaşımı
3. **Beklenen Yanıt Süreleri:**
   - **İlk Alındı Teyidi:** En geç **72 saat** içinde.
   - **İlk Değerlendirme ve Önceliklendirme:** En geç **7 gün** içinde.
   - **Yama ve Bilgilendirme:** Kritik/Yüksek bulgular için hedef **14 gün**, Orta/Düşük bulgular için **30 gün** içinde çözüm sağlanır ve bildiren kişinin onayıyla teşekkür notu paylaşılır.

## 5. Topluluk ve İlgili Belgeler

- Katkı ve doğrulama standartları: [CONTRIBUTING.md](CONTRIBUTING.md)
- Topluluk ilim ve müzakere adabı: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- AI Hizalama ve Kırmızı Takım protokolleri: [AI-Hizalama-ve-Etik-Denetim-Cercevesi.md](05-Uygulama-ve-Meta-Muhendislik-Atolyesi/AI-Hizalama-ve-Etik-Denetim-Cercevesi.md)
- Çevrimdışı ve egemen yazılım altyapı ilkeleri: [Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md](05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md)
