# Açık Kaynak Vakıf ve Şûra Yönetişim Tüzüğü (`CHARTER.md` Şablonu)

> Bu tüzük şablonu, [Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md) uyarınca hazırlanmıştır.

## 1. Vakfiye Amacı ve Kamu Yararı Kilidi

Bu proje, Anadolu İrfanı ve açık bilim ilkeleri doğrultusunda **kalıcı kamusal dijital mal** üretmek amacıyla kurulmuştur. Çekirdek kod tabanı, veri setleri, imzalama anahtarları ve marka hakları tek bir ticari şirketin keyfî tasarrufuna devredilemez; **Dijital Vakıf Mütevellisi** emanetinde tutulur.

## 2. Şûra Meclisi (Anti-Capture Yönetişim)

- **Üye Sayısı ve Görev Süresi:** Tek sayıda (`5` veya `7`) seçilmiş kıdemli geliştirici/araştırmacıdan oluşur; görev süresi `2` yıldır ve kademeli yenilenir.
- **Kurumsal Temsil Tavanı:** Aynı şirket, üniversite veya kamu kurumundan gelen üyelerin toplam oy ağırlığı hiçbir zaman **`%33` sınırını aşamaz**.
- **Çıkar Çatışması Beyanı:** Her üye, projeyle ilişkili maddî veya kurumsal bağlarını açıkça beyan eder ve ilgili oylamalardan çekilir.
- **Çoklu İmza (Multi-Sig) Güvenliği:** Kritik depo izinleri, alan adları ve hazine transferleri en az **`3/5`** Şûra imzasıyla yürürlüğe girer.

## 3. Ahîlik Katkı Merdiveni ve Karar Süreci (RFC)

1. **Çırak (*Contributor*):** İlk onaylı PR/belge katkısı; kod kalitesi ve kaynak doğruluğu gözetilir.
2. **Kalfa (*Reviewer / Triager*):** İnceleme, test doğrulama ve yeni katkıcılara rehberlik sorumluluğu.
3. **Usta (*Maintainer*):** Mimari bakım, güvenlik sürümü ve Şûra seçme/seçilme ehliyeti.
4. **RFC İstişare Süreci:** Tüm köklü mimari veya lisans değişiklikleri en az `14 gün` açık istişareye (*meşveret*) sunulur; teknik azınlık şerhi resmî kayda geçirilir.

## 4. Etik Lisanslama ve Çatallama (*Fork*) Hakkı

- Vakıf varlıklarında ani lisans kapatma (*rug-pull*) yapılamaz; topluluk çıkarı ihlal edildiğinde kaynak kod ve açık ağırlıkların meşru biçimde çatallanması (*right to fork*) tüzük güvencesi altındadır.
- Hazine ve bağış gelirlerinin en az **`%20` oranındaki payı** yeni yetişen çırak/kalfa araştırmacı burslarına ve açık Türkçe veri seti üretimine ayrılır.
