# Anadolu-LLM-7B-Sovereign — Açık Kaynak Vakıf ve Şûra Yönetişim Tüzüğü

> Bu tüzük, [Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md) ve [templates/CHARTER.md](../templates/CHARTER.md) esas alınarak **Anadolu-LLM-7B-Sovereign** projesi için yürürlüğe konulmuş örnek *Dijital Vakıf* yönetişim belgesidir.

- **Proje:** `Anadolu-LLM-7B-Sovereign`
- **Kurucu Usta / Bakımcı (*Maintainer*):** Anadolu Açık Bilim ve Dijital Vakıf Mütevellisi
- **Yürürlük Tarihi:** `2026-12-08`
- **Model Kartı Sözleşmesi:** [anadolu-llm-model-card.json](anadolu-llm-model-card.json) | [anadolu-llm-MODEL_KARTI.md](anadolu-llm-MODEL_KARTI.md)

## 1. Vakfiye Amacı ve Kamu Yararı Kilidi

**Anadolu-LLM-7B-Sovereign** projesi, Anadolu İrfanı ve açık bilim ilkeleri doğrultusunda **kalıcı kamusal dijital mal** üretmek amacıyla kurulmuştur. Çekirdek kod tabanı (`Apache-2.0` + `OpenRAIL-M` etik kullanım şerhi), temizlenmiş Türkçe külliyat veri setleri, açık model ağırlıkları (`.safetensors`), imzalama anahtarları (`ML-DSA-65`) ve proje marka hakları tek bir ticari şirketin keyfî tasarrufuna devredilemez; **Dijital Vakıf Mütevellisi** emanetinde tutulur.

## 2. Şûra Meclisi (Anti-Capture Yönetişim)

- **Üye Sayısı ve Görev Süresi:** `7` seçilmiş kıdemli geliştirici, Türkçe NLP araştırmacısı ve etik denetçiden oluşur; görev süresi `2` yıldır, her yıl yarısı kademeli yenilenir ve üst üste azamî `2` dönem görev yapılır.
- **Kurumsal ve Coğrafî Temsil Tavanı:** Aynı şirket, üniversite veya kamu kurumundan gelen üyelerin toplam oy ağırlığı hiçbir zaman **`%33`** sınırını; çok ülkeli federe yapılarda (10 Medeniyet Havzası ortaklığı) tek bir yargı alanının ağırlığı **`%40`** sınırını aşamaz.
- **Çıkar Çatışması ve Hakem Heyeti:** Her üye, projeyle ilişkili maddî veya kurumsal bağlarını kamuya açık `CONFLICTS.md` dosyasında beyan eder ve ilgili oylamalardan çekilir. İhlal ve tahkim bildirimleri `hakem-sura@anadolu-vakif.example.org` adresindeki bağımsız Hakem Heyetine gizli olarak iletilir.
- **Çoklu İmza (Multi-Sig) Güvenliği:** Kritik depo izinleri, alan adları, yerel Harbor imzalama kökleri ve hazine transferleri bu projede en az **`5/7`** Şûra imzasıyla; çok ülkeli federe düğüm güncellemelerinde en az **`5/9`** dağıtık HSM imzasıyla yürürlüğe girer.

## 3. Ahîlik Katkı Merdiveni ve Karar Süreci (RFC)

1. **Çırak (*Contributor*):** İlk onaylı PR, veri temizliği veya dokümantasyon katkısı; kod kalitesi, DCO (`Signed-off-by`) ve birincil kaynak doğruluğu gözetilir.
2. **Kalfa (*Reviewer / Triager*):** İnceleme, Türkçe morfoloji ve Red-Teaming test doğrulaması ile yeni katkıcılara rehberlik sorumluluğu.
3. **Usta (*Maintainer*):** Mimari bakım, `DRILL-01..DRILL-05` dayanıklılık tatbikatları, güvenlik sürümü ve Şûra seçme/seçilme ehliyeti.
4. **RFC İstişare Süreci:** Tüm köklü mimari, tokenizer, bütçe veya lisans değişiklikleri en az `14 gün` açık istişareye (*Meşveret*) sunulur; teknik azınlık şerhi resmî kayda geçirilir (bkz. ilk kabul edilen teklif: [RFC-001-Turkce-Tokenizer-Adaleti.md](RFC-001-Turkce-Tokenizer-Adaleti.md)).

## 4. Etik Lisanslama, Hazine ve Çatallama (*Fork*) Hakkı

- Vakıf varlıklarında ani lisans kapatma (*rug-pull*) yapılamaz; topluluk çıkarı ihlal edildiğinde kaynak kod ve açık ağırlıkların meşru biçimde çatallanması (*right to fork*) tüzük güvencesi altındadır.
- Tek bir bağışçı veya sponsor yıllık hazine gelirinin **`%25`** tavanını aşamaz ve yol haritası üzerinde veto hakkı kazanamaz; tüm gelir-giderler çeyreklik `TRANSPARENCY_LEDGER.md` defterinde yayımlanır.
- Hazine ve bağış gelirlerinin en az **`%20`** oranındaki payı yeni yetişen çırak/kalfa araştırmacıların **Ahî Bursu** desteklerine ve açık Türkçe/kardeş diller veri seti üretimine ayrılır.

## 5. Dört Halkalı *Dijital Vakıf* ve Kademeli Şûra Hizalaması

| Şûra Halkası | Anadolu-LLM-7B-Sovereign Karşılığı | Sorumlu Yapı |
| :--- | :--- | :--- |
| **1. Halka — İlim, Dil ve Eğitim** | Açık Türkçe ve kardeş Türkî/İslam dilleri külliyatı, `<= 1.4x` tokenizer standardı ([RFC-001](RFC-001-Turkce-Tokenizer-Adaleti.md)) ve *Kâinat Okulu* sokratik asistanlığı | Külliyat ve Dil *Usta* Kurulları |
| **2. Halka — İktisat ve *Dijital Vakıf*** | Şeffaf hazine (`TRANSPARENCY_LEDGER.md`), tek bağışçı `%25` tavanı ve `%22` *Ahî Bursu* tahsisi | `5/7` Çok-İmzalı *Dijital Vakıf* Mütevellisi |
| **3. Halka — Teknoloji ve *Sovereign Stack*** | `TR-Ankara-AirGapped-Sovereign-DC` *kill-switch* bağımsızlığı, `CycloneDX` SBOM / `ML-DSA-65` PQC uyumu ve ortak CERT eşgüdümü | Federe Sürdürücüler (*Federated Maintainers*) |
| **4. Halka — Meşveret ve Tahkim Şûrası** | Tüzük (`CHARTER.md`) değişikliklerinde `2/3` nitelikli çoğunluk, `%33 / %40` çift tavan ve bağımsız hakemlik | Üst *Şûra Meclisi* ve Bağımsız Hakem Heyeti |
