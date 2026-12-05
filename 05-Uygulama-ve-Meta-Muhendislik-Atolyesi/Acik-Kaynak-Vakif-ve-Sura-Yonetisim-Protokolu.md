[← Ana Sayfa](../README.md) | [Modül 5 Dizini](README.md)

# Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü

![Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](../assets/modul-05-uygulama-ve-kod.jpg)

> *"Girmeden tefrika bir millete düşman giremez; / Toplu vurdukça yürekler, onu top sindiremez."* — Mehmet Akif Ersoy (*Safahat*)  
> **Eserden Öz (*Münazarat* — Bediüzzaman Said Nursi):** Asya'nın ve İslam âleminin kurtuluşu, keyfî tek adam istibdadını yıkıp *meşveret-i şer'iye* (şûra) ve kolektif *Şahs-ı Manevî* aklını kurmaktan geçer.

> [!NOTE]
> **Odak ve Anahtar Kavramlar:** `Dijital Vakıf Mütevellisi` • `Ahîlik Liyakat Düzeni` • `Şûra Meclisi (Anti-Capture)` • `RFC Yaşam Döngüsü` • `Etik Lisanslama ve Müşterekler` • `Şeffaf Hazine Yönetimi` • `CHARTER.md ve RFC Şablonları`

Açık kaynak yazılım ve açık ağırlıklı yapay zekâ projeleri, doğru kurumsal zırh kurulmadığında iki uç arasında savrulur: ya tek bir kurucunun yorulmasıyla terk edilen kırılgan bir hobi deposuna dönüşür ya da küresel sermaye ve büyük bulut şirketleri tarafından sessizce "ele geçirilip" (*corporate capture*) kapatılır. Bu protokol; Anadolu medeniyetinin **Vakıf**, **Ahîlik** ve **Meşveret / Şûra** kurumlarını modern açık kaynak toplulukları ve teknoloji vakıfları için doğrudan uygulanabilir bir **yönetişim, lisanslama ve hazine standardına** dönüştürür.

---

## 1. Kadim Kurumlardan Açık Kaynak Yönetişimine Üçlü Aktarım

| Kadim Kurum | Temel Medeniyet İlkesi | Açık Kaynak Mühendisliğindeki Karşılığı | Önlediği Yapısal Kriz |
| :--- | :--- | :--- | :--- |
| **Vakıf** | Malı özel mülkiyetten çıkarıp *vakfiye* şartıyla ebedî kamu/ümmet yararına kilitleme | Alan adları, marka, imzalama anahtarları ve çekirdek depoların tek şirkete değil kâr amacı gütmeyen *Vakıf Emanetine* bağlanması | Kurumsal satın alma, ani lisans kapatma (*rug-pull*) ve tek merkezli kilitleme |
| **Ahîlik** | Usta–kalfa–çırak liyakati, kalite denetimi (*pabuç dama atma*), tekel karşıtı kardeşlik | Sürüm kalitesi kapıları, kod inceleme (*code review*) ahlakı, katkı merdiveni (*Contributor → Committer → Maintainer*) ve *Mentorship* | Düşük kaliteli acele yamalar, emek sömürüsü ve "yıldız geliştirici" kibri |
| **Meşveret / Şûra** | İstişare, şahs-ı manevî aklı, tek adam istibdadının reddi | RFC temelli şeffaf karar mekanizması, rotasyonlu **Şûra Meclisi** ve azınlık teknik şerhinin kayda geçirilmesi | "Hayırsever Diktatör" (BDFL) tıkanıklığı ve keyfî yol haritası dayatması |

> **Eserden Öz (*Devlet Ana* — Kemal Tahir):** Osmanlı'yı büyüten maya, kargaşaya karşı Ahîlik dürüstlüğünü ve zayıfı koruyan şefkati birleştiren *Kerim Devlet* aklıdır.

---

## 2. RFC (Request for Comments) Karar Yaşam Döngüsü

Mimari değişiklikler, API kırılımları, etik politika güncellemeleri ve hazine harcamaları kapalı sohbet odalarında değil, herkesin izleyebileceği **RFC Yaşam Döngüsü** içinde karara bağlanır.

```mermaid
flowchart TD
    A["1. Taslak / Fikir Halkası (Sorun ve Gerekçe Tanımı)"] --> B["2. Meşveret Penceresi (En Az 14 Gün Açık İstişare)"]
    B --> C["3. Teknik ve Etik Süzgeç (Güvenlik, Performans, Emanet Denetimi)"]
    C --> D{"Şûra Meclisi Konsensüsü Sağlandı mı?"}
    D -->|"Revizyon Gerekli"| B
    D -->|"Reddedildi"| R["Gerekçeli Arşivleme (Öğrenilmiş Ders Kaydı)"]
    D -->|"Kabul / Şerhli Kabul"| E["4. Uygulama, Referans PR ve Geri Dönüş Planı"]
    E --> F["5. Sürüm Notu ve Vakıf Defterine İşleme"]
```

### Aşama Kuralları ve İstisnalar

1. **Taslak (*Draft*):** Herhangi bir topluluk üyesi `RFC-TEMPLATE.md` formatını doldurarak öneri açabilir; yalnızca çekirdek ekibin öneri sunma tekeli yoktur.
2. **Meşveret Penceresi:** Küçük iyileştirmeler için asgarî **7 gün**, mimari veya lisans etkileyen kararlar için asgarî **14 gün** açık yorum süresi tanınır.
3. **Şerhli Kabul Hakkı:** Oylamada azınlıkta kalan teknik veya etik itirazlar silinmez; RFC metninin **"Azınlık Şerhi ve Risk Notu"** bölümüne eklenir ve ileride geri dönüş (*rollback*) tetikleyicisi olarak saklanır.
4. **Acil Güvenlik İstisnası (*Fast-Track Advisory*):** Kritik sıfır-gün (*zero-day*) açığı veya veri sızıntısı hâlinde Güvenlik Ekibi yamayı derhâl yayınlar, ancak **72 saat içinde** gerekçesini geriye dönük RFC kaydıyla Şûra'ya sunar.

---

## 3. Ele Geçirmeye Dayanıklı Sürdürücü Konseyi Tüzüğü (*Şûra Meclisi*)

Büyük açık kaynak projelerinin en büyük kırılganlığı, zamanla tek bir sponsor şirketin mühendislerinin konseyde çoğunluğu ele geçirip yol haritasını kendi ticari bulut çıkarlarına göre eğmesidir (*corporate capture*). **Şûra Meclisi** bu riski yapısal tüzük kurallarıyla engeller:

### 3.1. Anti-Capture (Ele Geçirme Karşıtı) Kurallar

* **Kurumsal Tavan Kuralı (`%33` Sınırı):** Aynı şirketten, holdingden veya doğrudan fonlanan alt kuruluştan gelen üyeler, toplam Şûra Meclisi oylarının **en fazla üçte birini (`<= %33`)** oluşturabilir. Bir şirketten yeni üye seçildiğinde veya bir üye o şirkete transfer olduğunda tavan aşılırsa, en yeni üyenin oy hakkı bağımsız kota açılana kadar askıya alınır.
* **Kademeli Görev Süresi ve Rotasyon:** Konsey üyeleri **2 yıllık** dönemler için seçilir; her yıl koltukların yarısı yenilenir. Bir üye üst üste en fazla **2 dönem (4 yıl)** görev yapabilir; ardından en az 1 yıl dinlenme (*cooling-off*) süresi uygular.
* **Çıkar Çatışması (*COI*) Şeffaflığı:** Her üye ücretli çalıştığı kurumları ve danışmanlık bağlarını kamuya açık `CONFLICTS.md` dosyasında bildirir; doğrudan kendi şirketini ilgilendiren ticari/entegrasyon oylamalarında çekimser kalır.
* **Çok-İmzalı (*M-of-N*) Kritik Varlık Emaneti:** Paket deposu yayın anahtarları (PyPI/npm/OCI), alan adları, GitHub/GitLab organizasyon sahipliği ve TLS kök yetkileri tek kişinin hesabında tutulmaz; en az `3-of-5` farklı kurumdan gelen mütevelli/sürdürücü imzası gerektirir.
* **Çatallanma Hakkı (*Right to Fork*) Garantisi:** Vakıf tüzüğü, topluluğun mutabakatının bozulması hâlinde kodun ve açık verilerin meşru biçimde çatallanmasını teknik veya hukukî pürüzlerle engellemeyeceğini garanti eder.

### 3.2. Ahîlik Katkı Merdiveni

| Kademe | Yetki ve Sorumluluk | Yükselme Ölçütü (Liyakat) |
| :--- | :--- | :--- |
| **Çırak (*Contributor*)** | Hata bildirimi, belge düzeltme, ilk Pull Request katkıları | Topluluk davranış kurallarına uyum ve ilk birleştirilmiş katkı |
| **Kalfa (*Reviewer / Triage*)** | Sorun etiketleme, yeni gelenlere rehberlik, ilk kod/etik incelemeleri | En az 3 ay düzenli katkı ve 2 Usta'nın olumlu referansı |
| **Usta (*Maintainer*)** | Çekirdek modüllere birleştirme (*merge*) yetkisi, sürüm imzalama | İlgili alt sistemde kanıtlanmış mimari sahiplik, güvenlik bilinci ve ahîlik ahlakı |
| **Şûra Üyesi (*Council*)** | RFC nihai onayı, hazine tahsisi denetimi, anlaşmazlık hakemliği | Topluluk + Usta meclisi karma seçimi; `%33` kurumsal tavan denetimi |

---

## 4. Etik Lisanslama Analizi ve Müştereklerin Korunması

Lisans seçimi yalnızca hukukî bir formalite değildir; emeğin hangi ekonomik düzen içinde dolaşıma gireceğini belirleyen **vakfiye şartıdır**.

| Lisans / Çerçeve | Güçlü Yönü | Zayıf Yönü / Sömürü Riski | Ne Zaman Seçilmeli? |
| :--- | :--- | :--- | :--- |
| **MIT / BSD** | En düşük sürtünme, hızlı benimseme | Patent güvencesi zayıf; büyük şirketler kapatıp geri vermeyebilir | Küçük yardımcı araçlar, şablonlar ve standart protokol bağlayıcıları |
| **Apache-2.0** | Açık patent lisansı ve misilleme koruması (*patent retaliation*) | SaaS devleri kodu bulutta çalıştırıp geliştirmelerini kapalı tutabilir | Temel kütüphaneler, SDK'lar ve kamuya açık altyapı standartları |
| **AGPL-3.0** | Ağ üzerinden hizmet verenleri de kaynak kodunu paylaşmaya zorlar (*SaaS loophole* kapatır) | Bazı kurumsal hukuk birimleri çekinir; entegrasyon alanı daralabilir | Son kullanıcı platformları, devlet/belediye hizmetleri, tekelleşmeye açık arka uçlar |
| **Açık Ağırlık + Sorumlu Kullanım (OpenRAIL vb.)** | Model ağırlıklarını açarken zararlı kullanım alanları için etik sınır koyar | OSI "Açık Kaynak Tanımı" ile tam örtüşmez (kullanım kısıtı içerir) | Yerli LLM ağırlıkları ve hassas eğitim külliyatı sürümleri |
| **Çift Lisanslama (*Dual Licensing*)** | Çekirdeği AGPL ile açıp kurumsal müşteriye ticari lisans satarak gelir üretir | **Tuzak:** Tüm katkıların telif hakkı tek bir şirkete (*CLA*) devredilirse şirket projeyi tek taraflı kapatabilir (*rug-pull*) | Yalnızca telif hakkı kâr amacı gütmeyen **Vakıf** elindeyse güvenli; özel şirkette risklidir |

**Vakıf İlkesi (CLA / DCO Dengesi):** Katkıcılardan tek bir ticari şirkete sınırsız telif devri (*Corporate CLA*) istenmez. Bunun yerine geliştiricinin kendi telifini koruduğu **Developer Certificate of Origin (`DCO — Signed-off-by`)** veya yalnızca kâr amacı gütmeyen Vakıf adına sınırlı **Vakfiye Lisans Yetkisi (FLA)** kullanılır.

---

## 5. Şeffaf Hazine ve Hibe Tahsisi (*Dijital Vakıf Mütevellisi*)

Teknik bağımsızlık ekonomik bağımsızlıkla ayakta durur. Dijital Vakıf hazinesi şu beş kuralla işletilir:

1. **Gelir Çeşitliliği ve Tavanı:** Tek bir bağışçı veya şirket yıllık bütçenin `%25`'inden fazlasını sağlayamaz; bağış yapmak Şûra koltuğu, yol haritası önceliği veya veto hakkı satın almaz.
2. **Çok-İmzalı Kasa ve Açık Defter:** Tüm bağışlar ve harcamalar (sunucu/GPU kirası, güvenlik denetimi, geliştirici bursu) çeyreklik dönemlerde kalem kalem `TRANSPARENCY_LEDGER.md` dosyasında yayımlanır.
3. **Liyakat Odaklı Mikro-Hibe (*Ahî Bursu*):** Finansal destek, soyut vaatlere değil somut çıktılara (*RFC uygulaması, Türkçe test kümesi, güvenlik yaması, dokümantasyon*) bağlanır.
4. **Çırak–Kalfa Destek Payı:** Bütçenin en az `%20`'si üniversite kulüplerinden veya yeni geliştiricilerden gelen çıraklık/staj katkılarının desteklenmesine ayrılır.
5. **Zorunlu Güvenlik ve Altyapı Rezervi:** Kasada asgarî 6 aylık çekirdek sunucu, alan adı ve CI altyapı gideri dokunulmaz ihtiyat akçesi olarak tutulur.

---

## 6. Dört Halkalı Kademeli Şûra Birliği ile Federe Yönetişim Hizalaması

Tek bir depo veya ulusal vakıf ölçeğinde kurulan *Şûra Meclisi* ve *Dijital Vakıf* protokolü, [İttihad-ı İslâm ve Altın Çağ Medeniyet Haritası](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) vizyonundaki **4 Halkalı Kademeli Şûra Birliği** ile birebir hizalanarak çok ülkeli açık kaynak müştereklerine ölçeklenir:

| Şûra Birliği Halkası | Açık Kaynak ve Dijital Vakıf Karşılığı | Sorumlu Federe Yapı |
| :--- | :--- | :--- |
| **1. Halka — İlim ve Dil Birliği** | Çok dilli medeniyet külliyatı, ortak tokenizer standartları, açık ders ve *Kâinat Okulu* müfredat depoları | Çok dilli Külliyat ve Bilim *Usta* Kurulları |
| **2. Halka — Teknoloji ve Standart Birliği** | Federe *Sovereign Stack*, PQC/RISC-V referans uygulamaları, ortak SBOM ve CERT güvenlik yamaları | Çok Ülkeli Çekirdek Sürdürücüler (*Federated Maintainers*) |
| **3. Halka — İktisat ve Dijital Vakıf Birliği** | Sınır ötesi faizsiz Ar-Ge hibeleri, *Ahî Bursu* programları, açık donanım/yazılım ödül (*bounty*) havuzları | Çok-İmzalı Federe *Dijital Vakıf* Hazinesi |
| **4. Halka — Stratejik Eşgüdüm ve Şûra Tahkim Birliği** | Üst tüzük (`CHARTER`) değişiklikleri, sınır ötesi lisans/veri uyuşmazlıkları ve ele geçirme karşıtı hakemlik | Üst *Şûra Meclisi* ve Bağımsız Tahkim Heyeti |

### 6.1. Çok Ülkeli Federe Sürdürücüler, Çift Nisap ve Sınır Ötesi Hazine

1. **Çok Ülkeli Federe Sürdürücü Ağı (*Subsidiarite*):** Çekirdek standartlar ortak RFC ile belirlenirken yerel dil modülleri, hukukî uyarlamalar ve bölgesel yansılar (Anadolu/İslambol, Kafkasya–Türkistan, Balkanlar, Orta Doğu–Mağrip, Güney ve Güneydoğu Asya) ilgili bölge *Usta* (*Maintainer*) halkalarının özerk yetkisinde yürütülür.
2. **Ele Geçirme Karşıtı Çift Nisap (*Anti-Capture Quorum*):**
   * **Kurumsal ve Coğrafî Çift Tavan:** Federe Şûra Meclisinde tek bir şirket/kuruluş toplam oyların en fazla **`%33`**'üne, tek bir ülke/yargı alanı ise en fazla **`%40`**'ına sahip olabilir.
   * **Nitelikli Çoğunluk ve Çok-Bölgeli Onay:** Çekirdek mimari, lisans veya tüzük değişikliği içeren RFC'ler için toplam oyların en az **`2/3`**'ü ve **en az 3 farklı ülke/bölge temsilcisinin** olumlu oyu şarttır.
   * **Coğrafî Dağıtık Çoklu İmza:** Kök yayın anahtarları, alan adları ve kritik hazine yetkileri en az 4 farklı yargı alanına dağıtılmış **`5-of-9` HSM çoklu imzasıyla** korunur; tek bir ülkenin veya şirketin yaptırım/müdahale baskısıyla projeyi kilitlemesi engellenir.
3. **Sınır Ötesi Burs ve Ödül Hazinesi (*Cross-Border Scholarship & Bounty Treasury*):**
   * *Dijital Vakıf*, farklı ülkelerdeki öğrenci, araştırmacı ve bağımsız geliştiricilere yerel para veya faizsiz çok taraflı takas mekanizması üzerinden doğrudan **miltaşı odaklı *Ahî Bursu*** ve güvenlik/RFC ödülü (*bounty*) aktarır.
   * Tek bir bağışçı veya devlet fonunun yıllık hazine payı **`%25`** tavanını geçemez; tüm sınır ötesi hibe kalemleri alıcı mahremiyetini koruyarak çeyreklik `TRANSPARENCY_LEDGER.md` defterinde kriptografik özetle yayımlanır.

---

## 7. Çatışma Çözümü ve Davranış Kuralları Protokolü

[Seminer ve Fikir Halkası El Kitabı](Seminer-ve-Fikir-Halkasi-El-Kitabi.md) içinde tanımlanan **Müsbet Hareket** ilkesi gereği toplulukta eleştiri kişiliğe değil *koda, veriye ve argümana* yönelir:

1. **Gizli ve Emanetli Bildirim:** Taciz, tehdit veya çıkar çatışması bildirimleri kamuya ifşa edilmeden doğrudan 3 kişilik bağımsız **Hakem Heyeti**'ne iletilir; tarafların mahremiyeti *emanet* sayılır.
2. **Kademeli Islah Merdiveni:**
   * *Adım 1 — Özel Uyarı ve Diyalog:* İlk ihlalde niyet okunmadan somut davranış açıklanır ve düzeltme istenir.
   * *Adım 2 — Geçici Soğutma (7–30 Gün):* Tekrarında tartışma kanallarına geçici yazma kısıtı uygulanır.
   * *Adım 3 — Yetki Askısı / İhraç:* Kasıtlı sabotaj, veri sızıntısı veya ağır ihlalde Şûra onayıyla sürdürme yetkisi kaldırılır.
3. **İtiraz Hakkı:** Hakkında karar verilen her kişi, karara katılmamış iki yedek hakem nezdinde **14 gün içinde** gerekçeli itiraz hakkına sahiptir.

---

## 8. Doğrudan Kullanıma Hazır Yönetişim Şablonları

Yeni bir açık kaynak proje veya teknoloji vakfı başlatırken aşağıdaki iki şablonu doğrudan deponuzun kök dizinine kopyalayarak kullanabilirsiniz.

### 8.1. `CHARTER.md` Şablonu

```markdown
# Proje Yönetişim Tüzüğü (CHARTER)

## 1. Misyon ve Vakfiye Şartı
Bu proje, [Proje Adı] yazılım ve açık bilgi müştereklerini hiçbir kişi veya kurumun tekeline bırakmadan kamu yararına geliştirmek amacıyla kurulmuştur. Kod tabanı [Apache-2.0 / AGPL-3.0] lisansı altında korunur; katkılar `Signed-off-by` (DCO) beyanı ile kabul edilir.

## 2. Sürdürücü Konseyi (Şûra Meclisi)
- **Üye Sayısı:** [5 veya 7] seçilmiş üye.
- **Görev Süresi:** 2 yıl (her yıl yarısı yenilenir; üst üste azamî 2 dönem).
- **Ele Geçirme Karşıtı Tavan:** Aynı kurum/şirketten gelen üyeler toplam oyların `%33`'ünü geçemez.
- **Çıkar Çatışması:** Üyeler bağlı oldukları kurumları `CONFLICTS.md` dosyasında beyan eder ve ilgili ticari kararlarda çekimser kalır.

## 3. Karar Alma Usulü
- **Gündelik Bakım:** İlgili alt sistemin en az 2 Usta (Maintainer) onayı ile yürür.
- **Mimari, Lisans ve Bütçe Kararları:** En az 14 günlük açık `RFC` istişaresi ve Şûra salt çoğunluğu gerektirir. Azınlık teknik şerhleri karar metnine eklenir.

## 4. Hazine ve Kritik Altyapı Emaneti
- Alan adları, yayın anahtarları ve bütçe en az `3-of-5` çoklu imza ile yönetilir.
- Hiçbir bağışçı bütçenin `%25`'inden fazlasını sağlayamaz ve yol haritası üzerinde veto hakkı kazanamaz.
- Harcamalar her çeyrek sonunda kamuya açık defterde yayımlanır.

## 5. Davranış ve Çatışma Çözümü
Tartışmalar şahıslar üzerinden değil teknik kanıt ve metin üzerinden yürütülür. İhlal bildirimleri [iletisim@ornek-vakif.org] adresindeki Hakem Heyeti'ne gizli olarak iletilir.
```

### 8.2. `RFC-TEMPLATE.md` Şablonu

```markdown
# RFC-[NUMARA]: [Kısa ve Açıklayıcı Başlık]

- **Yazar(lar):** [Ad Soyad / GitHub Kullanıcı Adı]
- **Durum:** Taslak | İstişarede | Kabul Edildi | Şerhli Kabul | Reddedildi
- **Oluşturulma Tarihi:** YYYY-AA-GG
- **İstişare Bitiş Tarihi:** YYYY-AA-GG (Asgarî +14 gün)
- **İlgili Alanlar:** Mimari | Veri | Güvenlik | Lisans | Hazine

## 1. Özet
Önerilen değişikliği 3–5 cümlede net biçimde özetleyin.

## 2. Gerekçe ve Çözülen Sorun
Mevcut yapıdaki eksiklik veya risk nedir? Neden şimdi müdahale edilmelidir?

## 3. Teknik ve Mimari Tasarım
- Etkilenen bileşenler ve arayüz değişiklikleri
- Geriye dönük uyumluluk etkisi (Breaking changes)
- Geri dönüş (Rollback) planı

## 4. Etik, Güvenlik ve Egemenlik Etkisi
- **Emanet ve Mahremiyet:** Kişisel veri veya gizlilik sınırını etkiliyor mu?
- **Adalet ve Erişilebilirlik:** Küçük toplulukları veya Türkçe/yerel desteği dışlıyor mu?
- **Bağımlılık Riski:** Yeni bir kapalı kaynak veya dış *kill-switch* bağımlılığı ekliyor mu?

## 5. Alternatifler ve Dışlanan Seçenekler
Değerlendirilen diğer yaklaşımlar neden tercih edilmedi?

## 6. Şûra Kararı ve Azınlık Şerhi
- **Oylama Sonucu:** [Lehte / Aleyhte / Çekimser]
- **Azınlık Şerhi / Risk Notu:** (Varsa çekinceler ve izlenecek eşikler buraya işlenir.)
```

---

## 9. Genişletilmiş RFC Durum Yaşam Döngüsü ve `CONFLICTS.md` Örneği

Büyük ve çok kurumlu açık kaynak topluluklarında yalnızca teklifin nasıl açılacağı değil; **acil güvenlik yamalarının geriye dönük denetimi**, **çıkar çatışması (*COI*) nedeniyle çekimser kalma kuralı** ve **yürürlükteki bir kararın geri alınması (*rollback / superseded*)** da net durum geçişleriyle tanımlanmalıdır.

### 9.1. Uçtan Uca RFC Durum Geçiş Diyagramı (Acil Güvenlik ve Geri Dönüş Dâhil)

```mermaid
flowchart TD
    S0["Başlangıç: Sorun veya Mimari İhtiyaç"] --> S1["Taslak (Draft: RFC-TEMPLATE Dolduruldu)"]
    S0 -->|"Kritik Zero-Day Açığı"| F1["Acil Güvenlik Yaması (Fast-Track Advisory)"]
    F1 -->|"72 Saat İçinde Geriye Dönük Kayıt"| S2

    S1 --> S2["Açık İstişare (Meşveret Penceresi: 7-14 Gün)"]
    S2 --> S3["Teknik, Güvenlik ve Emanet Süzgeci"]
    S3 -->|"Eksik Kanıt veya Tasarım Revizyonu"| S2
    S3 --> S4["Çıkar Çatışması Kontrolü (CONFLICTS.md ve %33 Tavan)"]
    S4 --> S5{"Şûra Oylaması (Çift Nisap Sağlandı mı?)"}

    S5 -->|"Reddedildi"| R1["Gerekçeli Arşiv (Rejected: Ders Kaydı)"]
    S5 -->|"Kabul veya Şerhli Kabul"| S6["Aktif Uygulama (Referans PR ve Test Kapısı)"]
    S6 --> S7["Yürürlükte (Active: Vakıf Defterine İşlendi)"]
    S7 -->|"Yeni Mimari RFC İle Değiştirildi"| S8["Hükümsüz (Superseded: Tarihsel Arşiv)"]
    S7 -->|"Azınlık Şerhi Risk Eşiği Tetiklendi"| S9["Geri Dönüş (Rollback: Acil İade ve Yeni İstişare)"]
    S9 --> S2
```

### 9.2. Doğrudan Kullanıma Hazır `CONFLICTS.md` Örneği

`CHARTER.md` içinde zorunlu kılınan **`%33` kurumsal tavan** ve **çıkar çatışması şeffaflığı**, ancak kamuya açık, sürüm kontrollü ve düzenli güncellenen bir `CONFLICTS.md` dosyasıyla denetlenebilir. Üyeler iş değişikliği, yeni danışmanlık sözleşmesi veya doğrudan fonlama ilişkisini **en geç 14 gün içinde** Pull Request ile beyan eder:

```markdown
# Çıkar Çatışması ve Kurumsal Bağlılık Beyanı (CONFLICTS)

Son Güncelleme: 2026-03-15 | Denetim Dönemi: 2026 Q1
Geçerli Tavan Kuralları: Tek Kurum <= %33 | Tek Ülke/Yargı Alanı (Federe) <= %40

## 1. Şûra Meclisi Üyeleri Bağlılık Tablosu (Örnek 7 Üyeli Konsey)

| Üye (GitHub) | Görev Dönemi | Birincil İşveren / Kurum | Ek Danışmanlık veya Hibe Bağı | Çekimser Kalınacak Oylama Alanları |
| :--- | :---: | :--- | :--- | :--- |
| `@ornek-uye-1` | 2025–2027 | Anadolu Açık Teknoloji A.Ş. | Yok | Anadolu Açık Teknoloji ticari entegrasyonları |
| `@ornek-uye-2` | 2025–2027 | Anadolu Açık Teknoloji A.Ş. | Yok | Anadolu Açık Teknoloji ticari entegrasyonları |
| `@ornek-uye-3` | 2026–2028 | Bağımsız Araştırmacı | Üniversite Ar-Ge Bursu | İlgili üniversite doğrudan hibe başvuruları |
| `@ornek-uye-4` | 2026–2028 | İslambol Bulut Vakfı | Yok | Vakıf içi altyapı kiralama ihaleleri |
| `@ornek-uye-5` | 2025–2027 | Türkistan Siber Enstitüsü | Açık Donanım Çalışma Grubu | Donanım tedarikçi seçimi |
| `@ornek-uye-6` | 2026–2028 | Bağımsız Geliştirici | Çeyreklik Ahî Bursu (Sona Erdi) | Kendi sunduğu mikro-hibe önerileri |
| `@ornek-uye-7` | 2025–2027 | Rumeli Yazılım Kooperatifi | Yok | Kooperatif ortak hizmet anlaşmaları |

## 2. Kurumsal Tavan Denetim Özeti
- **En Yüksek Kurumsal Pay:** Anadolu Açık Teknoloji A.Ş. (`2 / 7 = %28.5 <= %33` — **UYGUN**).
- **Transfer Uyarısı:** Üçüncü bir üye aynı kuruma geçerse en yeni üyenin oy hakkı bağımsız kota açılana kadar otomatik askıya alınır.

## 3. Oylama Çekimserlik (Recusal) Kayıt Formatı
- `RFC-042` (2026-02-18): `@ornek-uye-1` ve `@ornek-uye-2`, önerilen bulut bağlayıcısının kendi işverenlerinin ticari ürünüyle doğrudan ilişkili olması nedeniyle oylamada **Çekimser (COI)** kaldı; karar kalan 5 bağımsız üyenin salt çoğunluğuyla alındı.
```

Bu mekanizma, çıkar çatışmasını gizli bir utanç konusu olmaktan çıkarıp **şeffaf ve kurala bağlı bir emanet prosedürüne** dönüştürür; böylece topluluk hem sektör mühendislerinin tecrübesinden yararlanır hem de projenin tek bir şirketin uzantısına dönüşmesini yapısal olarak engeller.

---

## 💡 Uygulama Görevi

Yürüttüğünüz veya katkıda bulunduğunuz bir açık kaynak projenin mevcut yönetişimini inceleyin; **"Tek bir şirket desteğini çekse veya tek bir ana geliştirici projeden ayrılsa bu depo 6 ay sonra ayakta kalabilir mi?"** sorusunu yanıtlayarak yukarıdaki `CHARTER.md` şablonunu projenize uyarlayın.

---

## 📚 İlgili Çalışmalar ve Kaynakça

* [Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) — Dış bağımlılık ve *kill-switch* risklerine karşı teknik mimari
* [Türkçe Veri Egemenliği ve Külliyat LLM Rehberi](Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md) — Açık Türkçe veri ve model standartları
* [Seminer ve Fikir Halkası El Kitabı](Seminer-ve-Fikir-Halkasi-El-Kitabi.md) — *Meşveret* ve *Şahs-ı Manevî* topluluk uygulama kuralları
* [Kemal Tahir: Kerim Devlet ve Yerlilik](../02-Anadolu-Sentezi-ve-Restorasyon/Kemal-Tahir-Kerim-Devlet-ve-Yerlilik.md) — *Ahîlik* ve *Kerim Devlet* hukukî zemini
* [İttihad-ı İslâm ve Altın Çağ Haritası](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) — Kurumsal *Şûra* ve federatif yönetim vizyonu

---

[← Önceki: Türkçe Veri Egemenliği ve Külliyat LLM Rehberi](Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md) | [Modül 5 Dizini](README.md) | [Ana Sayfa →](../README.md)
