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

* Tüm Markdown (`.md`) ve kaynak dosyalar **UTF-8 (BOM'suz)** kodlamasıyla kaydedilmelidir.
* Göreli bağlantılar (`[Metin](../Klasör/Dosya.md)`) kontrol edilmeli; kırık link bırakılmamalıdır.
* Mermaid diyagramlarında parantez `( )` veya özel karakter içeren düğüm etiketleri çift tırnak içine alınmalıdır: `id["Etiket (Detay)"]`.

## 3. Gönderim (Pull Request) Öncesi Kontrol

Değişikliklerinizi göndermeden önce yerel ortamınızda Python CLI aracımızı ve test paketini çalıştırarak bütün kontrollerin geçtiğinden emin olun:

```bash
python tools/kulliyat_cli.py export-data
python tools/kulliyat_cli.py audit
python tools/kulliyat_cli.py export-data --check
python tools/kulliyat_cli.py stats
python -m unittest discover -s tests -v
```

Yeni bir yapay zekâ aracı veya açık kaynak yönetişim belgesi eklerken [templates/](templates/) altındaki `MODEL_KARTI.md`, `model-card.schema.json` ve `CHARTER.md` şablonlarından yararlanabilirsiniz. Çekme isteği (Pull Request) açarken `.github/PULL_REQUEST_TEMPLATE.md` şablonunu doldurun; GitHub Actions CI hattı otomatik olarak `audit`, `export-data --check`, `stats` ve birim test adımlarını doğrulayacaktır.
