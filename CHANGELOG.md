# Değişiklik Günlüğü (CHANGELOG)

Bu dosya, **Anadolu Mefkuresi ve Medeniyet Restorasyonu** külliyatındaki kayda değer tüm değişiklikleri kronolojik olarak belgeler.

Biçim, [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) ilkelerini esas alır ve bu deponun `git log` geçmişine bire bir sadık kalır.

## [Yayınlanmamış]

### Eklendi
- Güvenlik politikası ([SECURITY.md](SECURITY.md)), akademik atıf üstverisi (`CITATION.cff`) ve değişiklik günlüğü (`CHANGELOG.md`).
- Haftalık GitHub Actions bağımlılık takibi (`.github/dependabot.yml`) ve haftalık bağlantı/portal bütünlük iş akışı (`.github/workflows/link-check.yml`).
- Görsel/banner önerisi (`.github/ISSUE_TEMPLATE/yeni-banner-veya-gorsel.md`) ve çok dilli çeviri talebi (`.github/ISSUE_TEMPLATE/ceviri-talebi.md`) şablonları.
- 12 haftalık Kâinat Okulu katılım, okuma teemmülü ve bitirme projesi takip şablonu (`templates/SEMINER_KATILIM_FORMU.md`).

## [2026-12-05] — Seminer, RFC Şablonu ve 16 Görsellik Külliyat Genişlemesi

### Eklendi
- 3 yeni tematik banner eklenerek monografiler, [README.md](README.md) ve web portal galerisi toplam 16 görselle güncellendi (`18a00f1`).
- `tools/kulliyat_cli.py` aracına `seminar` ve `init-rfc` komutları ile [templates/RFC_SABLONU.md](templates/RFC_SABLONU.md) şablonu eklendi (`a992b2b`).
- Web portalına ([docs/index.html](docs/index.html)) etkileşimli Red-Teaming ve Kâinat Okulu Seminer gezginleri eklendi (`a992b2b`).

### Değiştirildi
- 2 monografi akademik ve mühendislik derinliğiyle genişletildi (`a992b2b`).
- [CONTRIBUTING.md](CONTRIBUTING.md) rehberine `init-rfc`, `seminar` komutları ve yeni monografiler için banner zorunluluğu eklendi; portal veri seti eşitlendi (`832b822`).

## [2026-12-04] — Aliya İzzetbegoviç, Siber-Uzay-Kuantum Egemenliği ve Portal Arama Paleti

### Eklendi
- Web portalına `Ctrl+K` evrensel arama paleti eklendi (`820bc53`).
- `tools/kulliyat_cli.py` aracına `redteam` ve `check-project` uyum kapıları ile genişletilmiş CI/birim test paketi eklendi (`820bc53`).
- 2 yeni monografi (*Aliya İzzetbegoviç* ve *Siber, Uzay ve Kuantum Egemenliği*) ile 4 yeni bölümle genişletilmiş [README.md](README.md) sunumu eklenerek külliyat 81.500+ kelimeye ulaştı (`cbb579e`).

### Değiştirildi
- [README.en.md](README.en.md) ve ana hero banner istatistikleri 29 monografi ve 81.500+ kelime verisiyle eşitlendi (`98cafb1`).

## [2026-12-03] — 10 Havza, 4 Halkalı Şûra Mimarisi, İngilizce Sunum ve GitHub Pages

### Eklendi
- 10 jeopolitik-medeniyet havzası (**Mavi Zırh & Yeşil Ruh**), 4 halkalı Kademeli Şûra diyagram bannerı, CLI `havzalar` komutu ve etkileşimli portal gezgini eklendi (`edda926`).
- [README.en.md](README.en.md), `validate-model-card` ve `init-charter` CLI komutları ile GitHub Pages dağıtım hattı (`.github/workflows/pages.yml`) eklendi (`90acf73`).
- `thinkers` ve `roadmap` CLI komutları ile web portalı 20 Mütefekkir gezgini eklendi (`1343375`).

### Değiştirildi
- Kıtalararası Mavi Zırh & Yeşil Ruh haritası büyütülüp detaylandırıldı; ana hero banner ve tüm külliyat/portal uyarlandı (`dfcb2c7`).
- 5 tematik banner 4K çözünürlükle yenilendi (`90acf73`).
- Yeni 4K hibrit ana hero banner ve kapsamlı [README.md](README.md) / [README.en.md](README.en.md) üst sunumu devreye alındı (`1343375`).

## [2026-12-02] — Modül 4–5, Python CLI, Web Portalı, CI Hattı ve 12+ Banner

### Eklendi
- [README.md](README.md) kapak görseli (`08e03c2`) ve *İttihad-ı İslâm ve Altın Çağ* medeniyet haritası çalışması (`7933643`).
- Modül bannerları ve `04-Referans-ve-Kulliyat` referans külliyatı (`04c139b`).
- 2 yeni çalışma ve 62 alıntılık başlangıç antolojisi (`3d8007b`).
- `05-Uygulama-ve-Meta-Muhendislik-Atolyesi` uygulama atölyesi, Python CLI aracı (`tools/kulliyat_cli.py`), etkileşimli web portalı (`docs/`), GitHub Actions CI hattı (`.github/workflows/ci.yml`) ve yeni yapay zekâ bannerları (`e07e253`).
- 7 yeni çalışma ve 100 alıntı/kavram ile külliyat genişletildi; 12 banner yenilendi/eklendi (`24af04b`).

### Değiştirildi
- Ana hero banner ve [README.md](README.md) mimarisi yüksek çözünürlüklü sinematik tasarımla yenilendi (`34f383f`, `b00fd47`).

## [2026-12-01] — İlk Kuruluş ve Çekirdek 3 Modül

### Eklendi
- Depo ilk commit ile başlatıldı (`474a1d4`).
- [README.md](README.md) ana yapısı tamamlandı ve ilk 3 modüldeki (`01-Fay-Hatti-ve-Kriz`, `02-Anadolu-Sentezi-ve-Restorasyon`, `03-Gelecek-Projeksiyonu-ve-Teknoloji`) 10 çekirdek çalışma oluşturuldu (`740c3b4`).
