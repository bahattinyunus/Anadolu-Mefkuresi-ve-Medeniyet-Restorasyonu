# Açık Kaynak Vakıf ve Şûra Yönetişim Tüzüğü (`CHARTER.md` Şablonu)

> Bu tüzük şablonu, [Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md) uyarınca hazırlanmıştır. Yeni bir projede doğrudan başlatmak için `python tools/kulliyat_cli.py init-charter` komutunu kullanabilirsiniz.

## 1. Vakfiye Amacı ve Kamu Yararı Kilidi

Bu proje, Anadolu İrfanı ve açık bilim ilkeleri doğrultusunda **kalıcı kamusal dijital mal** üretmek amacıyla kurulmuştur. Çekirdek kod tabanı (`<Apache-2.0 / AGPL-3.0 / OpenRAIL>`), veri setleri, imzalama anahtarları ve marka hakları tek bir ticari şirketin keyfî tasarrufuna devredilemez; **Dijital Vakıf Mütevellisi** emanetinde tutulur.

## 2. Şûra Meclisi (Anti-Capture Yönetişim)

- **Üye Sayısı ve Görev Süresi:** Tek sayıda (`5` veya `7`) seçilmiş kıdemli geliştirici/araştırmacıdan oluşur; görev süresi `2` yıldır, her yıl yarısı kademeli yenilenir ve üst üste azamî `2` dönem görev yapılır.
- **Kurumsal ve Coğrafî Temsil Tavanı:** Aynı şirket, üniversite veya kamu kurumundan gelen üyelerin toplam oy ağırlığı hiçbir zaman **`%33`** sınırını; çok ülkeli federe yapılarda tek bir yargı alanının ağırlığı **`%40`** sınırını aşamaz.
- **Çıkar Çatışması ve Hakem Heyeti:** Her üye, projeyle ilişkili maddî veya kurumsal bağlarını kamuya açık `CONFLICTS.md` dosyasında beyan eder ve ilgili oylamalardan çekilir. İhlal ve tahkim bildirimleri `<sura@ornek-vakif.org>` adresindeki bağımsız Hakem Heyetine gizli olarak iletilir.
- **Çoklu İmza (Multi-Sig) Güvenliği:** Kritik depo izinleri, alan adları ve hazine transferleri tek projede en az **`3/5`** Şûra imzasıyla, çok ülkeli federe yapılarda en az **`5/9`** dağıtık HSM imzasıyla yürürlüğe girer.

## 3. Ahîlik Katkı Merdiveni ve Karar Süreci (RFC)

1. **Çırak (*Contributor*):** İlk onaylı PR/belge katkısı; kod kalitesi, DCO (`Signed-off-by`) ve kaynak doğruluğu gözetilir.
2. **Kalfa (*Reviewer / Triager*):** İnceleme, test doğrulama ve yeni katkıcılara rehberlik sorumluluğu.
3. **Usta (*Maintainer*):** Mimari bakım, güvenlik sürümü ve Şûra seçme/seçilme ehliyeti.
4. **RFC İstişare Süreci:** Tüm köklü mimari, bütçe veya lisans değişiklikleri en az `14 gün` açık istişareye (*meşveret*) sunulur; teknik azınlık şerhi resmî kayda geçirilir.

## 4. Etik Lisanslama, Hazine ve Çatallama (*Fork*) Hakkı

- Vakıf varlıklarında ani lisans kapatma (*rug-pull*) yapılamaz; topluluk çıkarı ihlal edildiğinde kaynak kod ve açık ağırlıkların meşru biçimde çatallanması (*right to fork*) tüzük güvencesi altındadır.
- Tek bir bağışçı veya sponsor yıllık hazine gelirinin **`%25`** tavanını aşamaz ve yol haritası üzerinde veto hakkı kazanamaz; tüm gelir-giderler çeyreklik `TRANSPARENCY_LEDGER.md` defterinde yayımlanır.
- Hazine ve bağış gelirlerinin en az **`%20`** oranındaki payı yeni yetişen çırak/kalfa araştırmacıların **Ahî Bursu** desteklerine ve açık Türkçe veri seti üretimine ayrılır.

## 5. Dört Halkalı *Dijital Vakıf* ve Kademeli Şûra Hizalaması

| Şûra Halkası | Proje / Vakıf Karşılığı | Sorumlu Yapı |
| :--- | :--- | :--- |
| **1. Halka — İlim, Dil ve Eğitim** | Açık Türkçe/çok dilli külliyat, ortak tokenizer standartları ve *Kâinat Okulu* dokümantasyonu | Külliyat ve Bilim *Usta* Kurulları |
| **2. Halka — İktisat ve *Dijital Vakıf*** | Şeffaf hazine (`TRANSPARENCY_LEDGER.md`), tek bağışçı `%25` tavanı ve en az `%20` *Ahî Bursu* | Çok-İmzalı *Dijital Vakıf* Mütevellisi |
| **3. Halka — Teknoloji ve *Sovereign Stack*** | *Kill-switch* bağımsızlığı, SBOM/PQC uyumu ve ortak CERT güvenlik eşgüdümü | Federe Sürdürücüler (*Federated Maintainers*) |
| **4. Halka — Meşveret ve Tahkim Şûrası** | Tüzük (`CHARTER.md`) değişikliklerinde `2/3` nitelikli çoğunluk, `%33 / %40` çift tavan ve bağımsız hakemlik | Üst *Şûra Meclisi* ve Bağımsız Hakem Heyeti |
