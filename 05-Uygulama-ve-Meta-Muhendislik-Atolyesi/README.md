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
| **18** | [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) | 0–5 puanlı 4 ilkeli etik rubrik, Türkçe Model Kartı şablonu, Red-Teaming test tablosu | AI/ML mühendisleri, ürün yöneticileri, veri bilimciler |
| **19** | [Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) | Çipten uyduya 6 katmanlı mimari, tehdit modeli (*kill-switch*, veri sömürüsü) ve kontrol listesi | Sistem mimarları, siber güvenlik uzmanları, Ar-Ge ekipleri |
| **20** | [Seminer ve Fikir Halkası El Kitabı](Seminer-ve-Fikir-Halkasi-El-Kitabi.md) | 12 haftalık Kâinat Okulu müfredatı, *Meşveret* moderasyon kuralları, 4 hackathon/bitirme projesi | Üniversite toplulukları, öğretmenler, fikir halkaları |

---

## ⚙️ Depodaki Çalışan Araçlar

* **Python Külliyat CLI Aracı ([kulliyat_cli.py](../tools/kulliyat_cli.py)):**
  - `python tools/kulliyat_cli.py audit` — Tüm `.md` dosyalarında BOM, kod bloğu dengesi, Mermaid etiketleri ve göreli link denetimi yapar.
  - `python tools/kulliyat_cli.py stats` — Modül, satır, kelime, kavram ve antoloji istatistiklerini raporlar.
  - `python tools/kulliyat_cli.py search "<terim>"` — Türkçe I/İ duyarlı tam metin araması yapar.
  - `python tools/kulliyat_cli.py quote` — Alıntılar Antolojisi'nden şerhli alıntı getirir.
* **Etkileşimli Web Portalı ([docs/index.html](../docs/index.html)):** Tarayıcı üzerinden modül keşfi, alıntı arama ve **0–20 Puanlı Meta-Mühendislik Etik Öz-Değerlendirme Hesaplayıcısı** sunar.

---

## 🔄 Fikirden Üretime İş Akışı

```mermaid
flowchart LR
    A["Modül 1-3: Medeniyet İlkeleri (Adalet, Merhamet, Emanet, İnsan Onuru)"] --> B["Etik Denetim Rubriği ve Model Kartı"]
    B --> C["6 Katmanlı Egemenlik Yığını (Sovereign Stack)"]
    C --> D["Red-Teaming ve Sürekli CLI/CI Denetimi"]
    D --> E["12 Haftalık Seminer ve Açık Kaynak Proje Üretimi"]
```

---

[← Önceki Modül: Referans ve Külliyat](../04-Referans-ve-Kulliyat/README.md) | [Ana Sayfa](../README.md) | [İlk Kılavuz: AI Hizalama ve Etik Denetim Çerçevesi →](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md)
