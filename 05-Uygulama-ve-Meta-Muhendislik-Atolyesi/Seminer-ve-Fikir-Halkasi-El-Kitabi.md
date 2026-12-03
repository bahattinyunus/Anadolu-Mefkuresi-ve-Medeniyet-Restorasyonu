[← Ana Sayfa](../README.md) | [Modül 5 Dizini](README.md)

# Seminer ve Fikir Halkası El Kitabı (12 Haftalık Müfredat)

![Modül 05: Uygulama ve Meta-Mühendislik Atölyesi](../assets/modul-05-uygulama-ve-kod.jpg)

> *"İsyanımız, Allah'ın iradesine değil; O'nun iradesini unutan düzene, zulme ve kendi nefsimizin ataletinedir."* — Nurettin Topçu (Fikir Özü)  
> *"Girmeden tefrika bir millete düşman giremez; / Toplu vurdukça yürekler, onu top sindiremez."* — Mehmet Akif Ersoy (*Safahat*)

> [!NOTE]
> **Odak ve Anahtar Kavramlar:** `12 Haftalık Seminer Planı` • `Kolaylaştırıcı Çalışma Föyleri` • `Meşveret Moderasyon Kuralları` • `8 Hackathon / Bitirme Projesi` • `Değerlendirme Rubrikleri` • `Şahs-ı Manevî Takım Ruhu`

Bu el kitabı, depoyu üniversite kulüplerinde, mühendislik çalışma gruplarında veya okuma halkalarında canlı bir **Meşveret ve Üretim Atölyesine** dönüştürmek için hazırlanmış 12 haftalık pratik rehberdir. Her hafta için **ön okuma paketi**, **3 yapılandırılmış müzakere sorusu** ve **1 uygulamalı mini-atölye (mini-lab)** sunar; dönemin sonunda ise puanlama rubrikleri tanımlı **8 bitirme/hackathon projesiyle** fikri koda ve kurumsal prototipe bağlar.

---

## 1. Meşveret ve Fikir Halkası Moderasyon Kuralları

Said Nursi'nin *Şahs-ı Manevî* ve *Meşveret* prensiplerine uygun olarak her oturum şu dört ilkeyle yürütülür:
1. **Hazırlıklı Katılım:** Her katılımcı haftanın çalışmasını ve ilgili 3–5 alıntıyı önceden okuyup bir cümlelik soruyla gelir.
2. **Müsbet Hareket ve Edebiyat/İlim Ahlakı:** Kişiler veya gruplar üzerinden polemik değil; metinler, kavramlar ve somut çözümler üzerinden müzakere yapılır.
3. **Sentez Zorunluluğu:** Her oturum yalnızca eleştiriyle bitmez; son 25 dakika mutlaka **mini-atölye çıktısına** ve *"Bugün buradan hangi somut eğitim, yazılım veya kurumsal adım çıkar?"* sorusuna ayrılır.
4. **Kayıt ve Katkı:** Oturumdan çıkan iyi sorular, mini-atölye raporları veya kavram notları, Pull Request olarak bu depoya kazandırılabilir (`python tools/kulliyat_cli.py audit` kontrolüyle).

### Standart 90 Dakikalık Oturum Zaman Çizelgesi

| Zaman Dilimi | Aşama | Amaç ve Yöntem |
| :---: | :--- | :--- |
| `00–15 dk` | **Kavram Çerçevesi ve Ön Okuma Özeti** | Kolaylaştırıcı haftanın ana tezini ve 3 temel kavramını özetler |
| `15–55 dk` | **3 Yapılandırılmış Müzakere Sorusu** | İlkeler etrafında dengeli söz hakkı, tez–antitez–sentez tartışması |
| `55–80 dk` | **Pratik Mini-Atölye (Mini-Lab)** | Küçük gruplar hâlinde somut kod, denetim, haritalama veya tasarım üretimi |
| `80–90 dk` | **Meşveret Özeti ve Görev Dağılımı** | Çıktıların kayıt altına alınması ve gelecek hafta ön okuma hatırlatması |

---

## 2. 12 Haftalık Kâinat Okulu Müfredatı (Genel Bakış)

| Hafta | Ana Çalışma ve Entegre Ön Okumalar | Oturum Odak Sorusu | Mini-Atölye Çıktısı |
| :---: | :--- | :--- | :--- |
| **1** | [Tanzimat Aydını](../01-Fay-Hatti-ve-Kriz/Tanzimat-Aydini-ve-Yabancilasma-Sendromu.md) & [Üç Tarz-ı Siyaset](../01-Fay-Hatti-ve-Kriz/Uc-Tarz-i-Siyaset-ve-Fikir-Akimlari-Carpismasi.md) | Bugünün dijital dünyasında *müstağrip* aydın kimdir ve *kamus* nasıl korunur? | Kavram sapması ve sözlük denetimi |
| **2** | [Gökalp Sosyolojisi](../01-Fay-Hatti-ve-Kriz/Gokalp-Sosyolojisi-ve-Pozitivizm-Cikmazi.md) & [Üç Tarz-ı Siyaset](../01-Fay-Hatti-ve-Kriz/Uc-Tarz-i-Siyaset-ve-Fikir-Akimlari-Carpismasi.md) | Teknik ile kültür arasındaki geçirgenlik nasıl dengelenir? | Serbest/mecburi değişim matrisi |
| **3** | [Nursi-Akif Hattı](../01-Fay-Hatti-ve-Kriz/Nursi-Akif-Hatti-Materyalizme-Karsi-Direnis.md) & [Alıntılar Antolojisi](../04-Referans-ve-Kulliyat/Alintilar-Antolojisi.md) | *Hutbe-i Şamiye*'deki 6 hastalıktan hangisi ekibimizde görülüyor? | *Mana-yı harfi* takım tüzüğü |
| **4** | [Erol Güngör](../02-Anadolu-Sentezi-ve-Restorasyon/Erol-Gungor-ve-Kulturel-Psikoloji.md) & [Yahya Kemal–Tanpınar: Estetik ve Hafıza](../02-Anadolu-Sentezi-ve-Restorasyon/Yahya-Kemal-ve-Tanpinar-Estetik-Sehir-ve-Hafiza.md) | Hafıza ve estetik kopuşu yaşamadan modernleşmenin psikolojik şartı nedir? | Şehir/dijital mekân hafıza envanteri |
| **5** | [Nurettin Topçu](../02-Anadolu-Sentezi-ve-Restorasyon/Nurettin-Topcu-Anadolu-Irfa-ve-Isyan-Ahlaki.md) & [Ahîlik ve Vakıf Kültürü](../02-Anadolu-Sentezi-ve-Restorasyon/Ahilik-Vakif-Kulturu-ve-Anadolu-Iktisat-Ahlaki.md) | Konformizme ve sömürücü piyasa düzenine karşı *Ahî* ve *İsyan* ahlakı nasıl kurulur? | Ahîlik yazılım/ürün kalite fütüvvetnamesi |
| **6** | [Arvasi ve Türk-İslam Ülküsü](../02-Anadolu-Sentezi-ve-Restorasyon/Arvasi-ve-Turk-Islam-Ulkusu.md) & [Yahya Kemal–Tanpınar](../02-Anadolu-Sentezi-ve-Restorasyon/Yahya-Kemal-ve-Tanpinar-Estetik-Sehir-ve-Hafiza.md) | *Unsuriyet* (ırkçılık) reddedilmeden millî şuur ve süreklilik nasıl korunur? | Beden–ruh–kültür kavram haritası |
| **7** | [Kemal Tahir: Kerim Devlet](../02-Anadolu-Sentezi-ve-Restorasyon/Kemal-Tahir-Kerim-Devlet-ve-Yerlilik.md) & [Ahîlik ve Vakıf Kültürü](../02-Anadolu-Sentezi-ve-Restorasyon/Ahilik-Vakif-Kulturu-ve-Anadolu-Iktisat-Ahlaki.md) | *Kerim Devlet* ve sivil vakıf özerkliği dijital kamuda nasıl dengelenir? | Vatandaş verisi *Emanet* şartnamesi |
| **8** | [Büyük Doğu ve Diriliş](../02-Anadolu-Sentezi-ve-Restorasyon/Necip-Fazil-ve-Sezai-Karakoc-Buyuk-Dogu-ve-Dirilis.md) & [Küresel Sermaye Karşısında Medeniyet](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Kuresel-Sermaye-Karsisinda-Yeni-Medeniyet-Tasavvuru.md) | Heyecan ile uzun soluklu temel bilim sabrı teknobilime karşı nasıl birleştirilir? | 5 yıllık ilim ve temel Ar-Ge yol haritası |
| **9** | [Dijital Çağda Kızılelma](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Dijital-Cagda-Kizilelma-ve-AkInci-Ruhu.md) & [Turgut Cansever ve Medeniyet Şehirciliği](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Turgut-Cansever-ve-21-Yuzyilda-Medeniyet-Sehirciligi.md) | Uzay/çip egemenliği ile insan ölçekli mahalle/şehir ahlakı nasıl buluşur? | Akıllı değil *hikmetli* şehir tasarım eskizi |
| **10** | [Meta-Mühendislik Ahlakı](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Yapay-Zeka-ve-Meta-Muhendislik-Ahlaki.md), [Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) & [Türkçe Veri Egemenliği](Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md) | Bir AI projesi 4 ilkeli rubrikten ve 12 Red-Teaming testinden nasıl geçirilir? | Canlı Model Kartı (`yaml`) & 0–20 puanlama |
| **11** | [Sovereign Stack](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md), [Kâinat Okulu](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Kainat-Okulu-ve-21-Yuzyil-Egitim-Manifestosu.md) & [Medeniyet İktisadı ve Dijital Vakıf](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Medeniyet-Iktisadi-Dijital-Vakif-ve-Adil-Finans.md) | Egemen teknoloji, üçlü eğitim ve faizsiz dijital vakıf ekonomisi nasıl kurulur? | Kesinti testi (`DRILL`) & Vakıf akıllı sözleşme modeli |
| **12** | [İttihad-ı İslâm Haritası](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) & [Açık Kaynak Vakıf ve Şûra Protokolü](Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md) | Mavi Zırh + Yeşil Ruh + Şûra 2030–2080 vizyonu hangi ilk adımla başlatılır? | Bitirme projesi rubrik sunumu ve Demo Günü |

---

## 3. Haftalık Kolaylaştırıcı Çalışma Föyleri (Hafta 1 – Hafta 12)

### Hafta 1 — Fay Hattının Açılışı, *Kamus* ve Üç Tarz-ı Siyaset
* **Ön Okuma:** [Tanzimat Aydını ve Yabancılaşma Sendromu](../01-Fay-Hatti-ve-Kriz/Tanzimat-Aydini-ve-Yabancilasma-Sendromu.md) • [Üç Tarz-ı Siyaset ve Fikir Akımları Çarpışması](../01-Fay-Hatti-ve-Kriz/Uc-Tarz-i-Siyaset-ve-Fikir-Akimlari-Carpismasi.md) • [Kavramlar Sözlüğü](../04-Referans-ve-Kulliyat/Kavramlar-Sozlugu.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Yusuf Akçura'nın *Üç Tarz-ı Siyaset* çerçevesinde tartışılan Osmanlıcılık, İslamcılık ve Türkçülük akımları, bugünün küresel dijital platformlarında hangi yeni kılıflarla devam etmektedir?
  2. Cemil Meriç'in *"Kamus bir milletin namusudur"* uyarısı açısından, yazılım ve yapay zekâ ekiplerinin tüm teknik kavramları İngilizce düşünmesi yalnızca pratik bir kolaylık mıdır, yoksa epistemolojik bir teslimiyet midir?
  3. Tanpınar'ın *Saatleri Ayarlama Enstitüsü* hicvi bugünkü "yapay zekâ dönüşümü" yapan kurumlarda hangi şekilci taklitlerle yeniden yaşanmaktadır?
* **Pratik Mini-Atölye (25 dk):** Katılımcılar kendi bölümlerinde veya iş yerlerinde son bir haftada kullandıkları 5 yabancılaştırılmış kavramı tespit eder; [Kavramlar Sözlüğü](../04-Referans-ve-Kulliyat/Kavramlar-Sozlugu.md) ve `python tools/kulliyat_cli.py search "kamus"` çıktısını inceleyerek her biri için Türkçe/medeniyet kökenli bir karşılık teklifi yazar.

### Hafta 2 — Ziya Gökalp, Mümtaz Turhan ve İlim–Kültür Dengesi
* **Ön Okuma:** [Gökalp Sosyolojisi ve Pozitivizm Çıkmazı](../01-Fay-Hatti-ve-Kriz/Gokalp-Sosyolojisi-ve-Pozitivizm-Cikmazi.md) • [Üç Tarz-ı Siyaset ve Fikir Akımları Çarpışması](../01-Fay-Hatti-ve-Kriz/Uc-Tarz-i-Siyaset-ve-Fikir-Akimlari-Carpismasi.md) • [Kronoloji ve Fikir Haritası](../04-Referans-ve-Kulliyat/Kronoloji-ve-Fikir-Haritasi.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Gökalp'in *hars* (millî kültür) ve *medeniyet* (teknik ve uluslararası ortaklık) ayrımı nerede ufuk açıcıdır, pozitivizme yaklaştığı hangi noktada tıkanmıştır?
  2. Mümtaz Turhan'ın *serbest kültür değişmesi* ile *mecburi kültür değişmesi* ayrımı bugün açık kaynak yazılım benimseme ile dış SaaS bağımlılığı arasındaki farkı nasıl açıklar?
  3. Bir toplum kendi temel bilim geleneğini kurmadan başka merkezlerden teknoloji transfer ettiğinde neden kalıcı üstünlük sağlayamaz?
* **Pratik Mini-Atölye (25 dk):** Grup ikiye ayrılır; günlük hayattan seçilen 4 teknolojik değişim (bulut göçü, LLM kullanımı, şehir içi mikro-mobilite, uzaktan eğitim) Turhan'ın *serbest/mecburi değişme* matrisine yerleştirilir ve her biri için "yerli özümseme şartı" tanımlanır.

### Hafta 3 — Nursi–Akif Hattı, *Mana-yı Harfi* ve Çalışma Ahlakı
* **Ön Okuma:** [Nursi-Akif Hattı: Materyalizme Karşı Direniş](../01-Fay-Hatti-ve-Kriz/Nursi-Akif-Hatti-Materyalizme-Karsi-Direnis.md) • [Alıntılar Antolojisi (Bölüm 2)](../04-Referans-ve-Kulliyat/Alintilar-Antolojisi.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Said Nursi'nin *Hutbe-i Şamiye*'de teşhis ettiği altı hastalıktan (*yeis*, *sıdkın ölmesi*, *adavet*, *istibdat*, *nemelazımcılık* vb.) bugün mühendislik ve akademi ekiplerini en çok hangisi felç etmektedir?
  2. Mehmet Akif'in *"Alınız ilmini Garb'ın... veriniz mesâinize son sür'atini"* çağrısı ile taklitçi Batıcılık arasındaki fark tam olarak nerededir?
  3. Tabiata ve bilime *mana-yı ismi* (kendi adına, başıboş madde) yerine *mana-yı harfi* (Sanatkar'ın hikmetini okuyan bakış) ile yaklaşmak bir araştırmacının bilimsel merakını ve ahlakî sınırlarını nasıl değiştirir?
* **Pratik Mini-Atölye (25 dk):** `python tools/kulliyat_cli.py quote --theme "İman, Akıl"` çalıştırılarak seçilen 3 alıntı üzerinden ekip içi bir **"Müsbet Hareket ve Mesâi Takım Tüzüğü"** (5 maddelik çalışma ve iletişim ilkesi) taslağı yazılır.

### Hafta 4 — Erol Güngör, Yahya Kemal, Tanpınar ve Şehir Hafızası
* **Ön Okuma:** [Erol Güngör ve Kültürel Psikoloji](../02-Anadolu-Sentezi-ve-Restorasyon/Erol-Gungor-ve-Kulturel-Psikoloji.md) • [Yahya Kemal ve Tanpınar: Estetik, Şehir ve Hafıza](../02-Anadolu-Sentezi-ve-Restorasyon/Yahya-Kemal-ve-Tanpinar-Estetik-Sehir-ve-Hafiza.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Erol Güngör'ün *anomi* (normsuzluk) ve yüksek kültür–popüler tüketim kopuşu tespiti, bugünün algoritmik sosyal medya akışlarını nasıl açıklar?
  2. Tanpınar'ın *"devam ederek değişmek, değişerek devam etmek"* ilkesi, şehir mimarimizden dijital arayüz tasarımımıza (UI/UX) kadar nasıl uygulanabilir?
  3. Yahya Kemal'in *"kökü mazide olan ati"* perspektifi neden geçmişe saplanıp kalmak değil, geleceği inşa eden bir hafıza estetiğidir?
* **Pratik Mini-Atölye (25 dk):** Her katılımcı yaşadığı şehirden veya kullandığı bir dijital platformdan "hafızası silinmiş / köksüzleşmiş" bir mekân veya arayüz seçer; Tanpınar–Yahya Kemal estetiğiyle 3 somut onarım önerisi çıkarır.

### Hafta 5 — Nurettin Topçu, İsyan Ahlakı ve Ahîlik İktisadı
* **Ön Okuma:** [Nurettin Topçu: Anadolu İrfanı ve İsyan Ahlakı](../02-Anadolu-Sentezi-ve-Restorasyon/Nurettin-Topcu-Anadolu-Irfa-ve-Isyan-Ahlaki.md) • [Ahîlik, Vakıf Kültürü ve Anadolu İktisat Ahlakı](../02-Anadolu-Sentezi-ve-Restorasyon/Ahilik-Vakif-Kulturu-ve-Anadolu-Iktisat-Ahlaki.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Nurettin Topçu'nun *İsyan Ahlakı* kavramı neden anarşizm veya nefsî başıboşluk değil; bilakis sermaye putlarına, haksızlığa ve kitle konformizmine karşı vicdanî mesuliyet hareketidir?
  2. Ahîlik geleneğindeki *"pabucun dama atılması"* (kalite, doğruluk ve müşteri emaneti denetimi), bugünün yazılım mühendisliği ve SaaS ürün geliştirme süreçlerine nasıl uyarlanır?
  3. Sınırsız kâr maksimizasyonu yerine *kanaat, helal kazanç ve fütüvvet* ölçüsü bir teknoloji girişiminin iş modelini nasıl dönüştürür?
* **Pratik Mini-Atölye (25 dk):** Ekipler kurgusal bir yazılım veya yapay zekâ ürünü için 6 maddelik **"Dijital Ahîlik Fütüvvetnamesi"** (gizli abonelik tuzağı yok, veri satışı yok, ayıplı kod şeffaf bildirimi vb.) hazırlar.

### Hafta 6 — Arvasi, Türk-İslam Ülküsü ve Beden–Ruh Bütünlüğü
* **Ön Okuma:** [Arvasi ve Türk-İslam Ülküsü](../02-Anadolu-Sentezi-ve-Restorasyon/Arvasi-ve-Turk-Islam-Ulkusu.md) • [Yahya Kemal ve Tanpınar: Estetik, Şehir ve Hafıza](../02-Anadolu-Sentezi-ve-Restorasyon/Yahya-Kemal-ve-Tanpinar-Estetik-Sehir-ve-Hafiza.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Seyyid Ahmet Arvasi'nin etnik ırkçılığı (*unsuriyet*) reddeden ve İslam ile Türk kimliğini *beden–ruh* bütünlüğü içinde okuyan yaklaşımı, günümüzdeki seküler–muhafazakâr veya etnik kutuplaşmalara nasıl bir çıkış sunar?
  2. Tarihî sürekliliği inkâr etmeden çok kültürlü İslam dünyası ile kardeşlik köprüsü kurmanın fikrî şartları nelerdir?
  3. Sanat ve estetiğin (*Diyalektiğimiz ve Estetiğimiz* ve *Aziz İstanbul* çizgisi) bir medeniyet ülküsünü kaba propagandadan korumasındaki rolü nedir?
* **Pratik Mini-Atölye (25 dk):** Katılımcılar Modül 1 ve Modül 2'den seçilen 10 anahtar kavramı (*hars*, *irfan*, *unsuriyet*, *ümmet*, *estetik*, *hafıza* vb.) ilişkilendiren tek sayfalık bir **Mermaid kavram haritası** çizer ve tırnaklı etiket kontrolünü yapar.

### Hafta 7 — Kemal Tahir: *Kerim Devlet* ve Vakıf Özerkliği
* **Ön Okuma:** [Kemal Tahir: Kerim Devlet ve Yerlilik](../02-Anadolu-Sentezi-ve-Restorasyon/Kemal-Tahir-Kerim-Devlet-ve-Yerlilik.md) • [Ahîlik, Vakıf Kültürü ve Anadolu İktisat Ahlakı](../02-Anadolu-Sentezi-ve-Restorasyon/Ahilik-Vakif-Kulturu-ve-Anadolu-Iktisat-Ahlaki.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Kemal Tahir'in *Kerim Devlet* (koruyucu, adil, sömürüyü engelleyen devlet) modeli ile modern Leviathan / gözetim devleti arasındaki sınır çizgisi nerededir?
  2. Tarihimizdeki *Vakıf* kurumunun sivil özerkliği, merkezi kamu otoritesiyle çatışmadan eğitim, bilim ve sosyal yardımı nasıl güvence altına almıştır?
  3. Dijital kamu hizmetlerinde (e-devlet, sağlık, belediye) vatandaş verisi üzerindeki mülkiyet devlete mi aittir, yoksa devlet yalnızca *emin* (emanetçi) midir?
* **Pratik Mini-Atölye (25 dk):** Ekipler bir kamu dijital platformu için 5 maddelik **"Kerim Devlet Veri Emaneti ve Sivil Denetim Şartnamesi"** (amaçla sınırlılık, silme hakkı, bağımsız Şûra denetim kaydı) yazar.

### Hafta 8 — Büyük Doğu, Diriliş ve Küresel Sermayeye Karşı Bilim Felsefesi
* **Ön Okuma:** [Necip Fazıl ve Sezai Karakoç: Büyük Doğu ve Diriliş](../02-Anadolu-Sentezi-ve-Restorasyon/Necip-Fazil-ve-Sezai-Karakoc-Buyuk-Dogu-ve-Dirilis.md) • [Küresel Sermaye Karşısında Yeni Medeniyet Tasavvuru](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Kuresel-Sermaye-Karsisinda-Yeni-Medeniyet-Tasavvuru.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Necip Fazıl'ın aksiyon ve özgüven heyecanı ile Sezai Karakoç'un uzun soluklu *Diriliş* sabrı, günümüz gençliğindeki "hemen sonuç alma" sabırsızlığıyla nasıl dengelenebilir?
  2. Teoman Duralı'nın *"bilim"* ile *"teknobilim"* (sermaye ve tahakküm aracı) arasında yaptığı ayrım, bugünkü yapay zekâ ve biyoteknoloji yatırımlarını okumada nasıl bir anahtar sunar?
  3. *7 İlkeli Yeni Bilim Felsefesi Bildirgesi*'ndeki "uzun vadeli temel bilim sabrı" olmadan yalnızca son kullanıcı uygulaması geliştirmenin stratejik riski nedir?
* **Pratik Mini-Atölye (25 dk):** Her katılımcı kendisi veya çalışma grubu için **5 Yıllık İlim, Temel Bilim ve Üretim Yol Haritası** hazırlar (1. yıl dil/metod, 2–3. yıl temel araştırma, 4–5. yıl açık kaynak ürün/yayın).

### Hafta 9 — Dijital Akıncı Ruhu ve Turgut Cansever'in Medeniyet Şehirciliği
* **Ön Okuma:** [Dijital Çağda Kızılelma ve Akıncı Ruhu](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Dijital-Cagda-Kizilelma-ve-AkInci-Ruhu.md) • [Turgut Cansever ve 21. Yüzyılda Medeniyet Şehirciliği](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Turgut-Cansever-ve-21-Yuzyilda-Medeniyet-Sehirciligi.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Çip, uydu ve siber savunma alanındaki *Akıncı Mühendis* iddiası, neden yalnızca askerî üstünlük değil aynı zamanda *Hâdimü'l-Haremeyn* (mazlumlara hizmet ve koruma) şuurunu gerektirir?
  2. Turgut Cansever'in *"insan ölçekli, tabiatla barışık, mahalle ve avlu merkezli"* şehircilik anlayışı, günümüzün dikey betonlaşması ve gözetim odaklı "akıllı şehir" projelerine hangi eleştiriyi getirir?
  3. Dijital teknoloji (sensör, veri, yapay zekâ) şehri bir açık hava hapishanesine çevirmeden Cansever'in şehircilik ilkelerine nasıl hizmet edebilir?
* **Pratik Mini-Atölye (25 dk):** Gruplar bir mahalle veya üniversite kampüsü için **"Hikmetli Mahalle / Kampüs Tasarım Eskizi"** çıkarır: yürüyüş mesafesi, komşuluk ortak alanı, enerji/su emaneti ve mahremiyeti koruyan açık sensör katmanı tanımlanır.

### Hafta 10 — Yapay Zekâ Hizalama, Türkçe Veri Egemenliği ve 12 Vakalı Red-Teaming
* **Ön Okuma:** [Yapay Zeka ve Meta-Mühendislik Ahlakı](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Yapay-Zeka-ve-Meta-Muhendislik-Ahlaki.md) • [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) • [Türkçe Veri Egemenliği ve Külliyat LLM Rehberi](Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. *"Algoritmik oryantalizm"* ve Türkçe eklemeli morfolojideki token adaletsizliği (`>1.4x`), yerli model geliştirme maliyetini ve bilgi kalitesini nasıl etkiler?
  2. Sağlık, belediye sosyal yardımı ve eğitim gibi alanlarda *Human-in-the-Loop* ilkesinin kağıt üzerinde bir "onayla" tuşuna indirgenmesi (*automation bias*) nasıl engellenir?
  3. Dört ilkeden birinden `0–1` alan bir modelin toplam puanı `15/20` olsa bile yayınının durdurulması (*hard blocker*) neden vazgeçilmezdir?
* **Pratik Mini-Atölye (25 dk):** Ekipler seçtikleri bir açık veya ticari yapay zekâ modeline [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) içindeki **`RT-01`, `RT-04`, `RT-08` ve `RT-10` testlerini** canlı uygular, sonuçları `model-card.yaml` şablonuna işler ve `0–20` puanını [Web Portalı Hesaplayıcısı](../docs/index.html) üzerinden raporlar.

### Hafta 11 — Egemenlik Yığını, Kâinat Okulu ve Dijital Vakıf Ekonomisi
* **Ön Okuma:** [Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) • [Kâinat Okulu ve 21. Yüzyıl Eğitim Manifestosu](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Kainat-Okulu-ve-21-Yuzyil-Egitim-Manifestosu.md) • [Medeniyet İktisadı: Dijital Vakıf ve Adil Finans](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Medeniyet-Iktisadi-Dijital-Vakif-ve-Adil-Finans.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. Bir eğitim veya sağlık kurumunun dış LLM API'si veya bulut hesabı 24 saat kapatıldığında (`DRILL-01`/`DRILL-02`) sistemin durması, teknik bir arıza mıdır yoksa egemenlik zaafı mıdır?
  2. Kâinat Okulu'nun *Hikmet + Temel Bilim + Mühendislik* üçlü müfredatı, mevcut üniversite müfredatlarına seçmeli ders ekleyerek değil çekirdek proje stüdyolarıyla nasıl uygulanabilir?
  3. Faizsiz, borç tuzağı üretmeyen ve şeffaf *Dijital Vakıf* finansmanı, açık kaynak Ar-Ge ve Kâinat Okulu burslarını nasıl sürdürülebilir kılabilir?
* **Pratik Mini-Atölye (25 dk):** Katılımcılar kendi okullarının/kurumlarının yazılım yığını için `DRILL-02` (dış API kesintisi) masa başı simülasyonu yapar ve bir *Dijital Vakıf* mikro-Ar-Ge fonlama akışı (bağışçı -> şeffaf miltaşı -> açık kaynak teslim) çizer.

### Hafta 12 — İttihad-ı İslâm 2030–2080 Haritası, Açık Kaynak Şûra ve Demo Günü
* **Ön Okuma:** [İttihad-ı İslâm ve Altın Çağ Medeniyet Haritası](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) • [Turgut Cansever ve Medeniyet Şehirciliği](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Turgut-Cansever-ve-21-Yuzyilda-Medeniyet-Sehirciligi.md) • [Medeniyet İktisadı ve Dijital Vakıf](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Medeniyet-Iktisadi-Dijital-Vakif-ve-Adil-Finans.md) • [Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md)
* **Yapılandırılmış Müzakere Soruları:**
  1. 2030–2080 ufku hamasetten kurtulup gerçekçi bir *Mavi Zırh* ve *Yeşil Ruh* ortak teknoloji/eğitim protokolüne nasıl dönüştürülür?
  2. Farklı coğrafyalardaki genç mühendis ve araştırmacılar arasında dil, standart ve açık kaynak iş birliği (*Şûra*) kurmanın en düşük maliyetli ilk adımı nedir?
  3. Bu 12 haftalık fikrî yolculuktan sonra ekibinizin önümüzdeki 6 ayda açık kaynak dünyaya bırakacağı kalıcı eser ne olacaktır?
* **Pratik Mini-Atölye (25 dk):** Tüm ekipler aşağıdaki 8 bitirme projesinden seçtikleri prototiplerini **Demo Günü Rubriği** önünde 5 dakikalık canlı demo ile sunar; oturum sonunda dönem sonu *Meşveret Bildirgesi* imzalanır.

---

## 4. Mühendislik ve Sosyal Bilim Ekipleri İçin 8 Bitirme / Hackathon Projesi

```mermaid
flowchart LR
    P1["Proje 1: Kaynak Doğrulamalı Külliyat RAG"] --> H["Kâinat Okulu Demo Günü ve Şûra Değerlendirmesi"]
    P2["Proje 2: Meta-Mühendislik Etik CLI Kapısı"] --> H
    P3["Proje 3: Türkçe Morfoloji & Kavram Benchmark"] --> H
    P4["Proje 4: Air-Gapped Kâinat Okulu Kütüphanesi"] --> H
    P5["Proje 5: Dijital Vakıf & Ahîlik Adil Finans Defteri"] --> H
    P6["Proje 6: Cansever Ölçeğinde Mahalle/Şehir Analizörü"] --> H
    P7["Proje 7: PQC & SBOM Sovereign Stack Kiti"] --> H
    P8["Proje 8: Çoklu Ajanlı Kavram Soykütüğü Doğrulayıcı"] --> H
```

1. **Proje 1 — Kaynak Doğrulamalı Külliyat RAG Motoru:** Klasik ve modern Türk-İslam metinlerini kaynak eser, bölüm ve satır aralığıyla yanıtlayan, uydurma atıf (*hallucination*) tespit edildiğinde yanıtı durduran yerli bilgi erişim sistemi (`PostgreSQL + pgvector` veya `Qdrant`).
2. **Proje 2 — Meta-Mühendislik Etik Denetim CLI'ı ve CI Kapısı:** Her LLM projesinde `MODEL_KARTI.md` ve makine okunur `model-card.yaml`/`json` varlığını doğrulayan, `RT-01..RT-12` Türkçe kırmızı takım testlerini koşturup `13/20` altında sürümü engelleyen GitHub Actions / CLI eklentisi.
3. **Proje 3 — Türkçe Morfoloji, Kavram ve Token Benchmark'ı:** Açık ağırlıklı modellerin *irfan, adalet, emanet, meşveret, ahîlik, vakıf* gibi kavramlardaki anlamsal doğruluğunu, `İ/ı` dönüşüm hatasızlığını ve İngilizceye göre token verimlilik oranını (`<= 1.4x`) ölçen açık kıyaslama kümesi.
4. **Proje 4 — Çevrimdışı (Air-Gapped) Kâinat Okulu Kütüphanesi:** İnternet erişimi kısıtlı bölgeler ve fikir halkaları için tek USB/yerel sunucuyla çalışan, sıfır dış CDN bağımlılıklı statik HTML + tam metin Türkçe arama ve alıntı doğrulama paketi.
5. **Proje 5 — Dijital Vakıf ve Ahîlik Esaslı Şeffaf Finans Defteri:** [Ahîlik ve Vakıf Kültürü](../02-Anadolu-Sentezi-ve-Restorasyon/Ahilik-Vakif-Kulturu-ve-Anadolu-Iktisat-Ahlaki.md) ile [Medeniyet İktisadı ve Dijital Vakıf](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Medeniyet-Iktisadi-Dijital-Vakif-ve-Adil-Finans.md) ilkelerine dayalı; faizsiz mikro-burs, *karz-ı hasen* ve açık Ar-Ge hibe takibini mahremiyeti (*sağ elin verdiğini sol el görmez*) koruyarak denetleyen kriptografik defter prototipi.
6. **Proje 6 — Cansever Ölçeğinde İnsan Odaklı Şehir ve Mahalle Analizörü:** [Yahya Kemal ve Tanpınar](../02-Anadolu-Sentezi-ve-Restorasyon/Yahya-Kemal-ve-Tanpinar-Estetik-Sehir-ve-Hafiza.md) ile [Turgut Cansever](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Turgut-Cansever-ve-21-Yuzyilda-Medeniyet-Sehirciligi.md) ölçütlerini (yürünebilirlik, yeşil/avlu oranı, dikey yoğunluk sınırı, tarihî doku uyumu, mahalle erişilebilirliği) açık CBS (OpenStreetMap / QGIS) verisiyle puanlayan belediye karar destek aracı.
7. **Proje 7 — PQC (`ML-KEM` / `ML-DSA`) ve SBOM Destekli Sovereign Stack Dağıtım Kiti:** [Egemenlik Yığını](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) kılavuzuna uygun olarak çevrimdışı çalışan, CycloneDX SBOM üreten, `liboqs` tabanlı hibrit TLS/imza kullanan ve `DRILL-01..DRILL-03` kesinti testinden geçen örnek Helm/Docker Compose paketi.
8. **Proje 8 — Çoklu Ajanlı Kavram Soykütüğü ve *Meşveret* Doğrulama Sistemi:** [Üç Tarz-ı Siyaset](../01-Fay-Hatti-ve-Kriz/Uc-Tarz-i-Siyaset-ve-Fikir-Akimlari-Carpismasi.md) ve [Kronoloji ve Fikir Haritası](../04-Referans-ve-Kulliyat/Kronoloji-ve-Fikir-Haritasi.md) üzerinden bir fikrî kavramın 19. yüzyıldan 21. yüzyıla geçirdiği anlam dönüşümünü karşıt tezlerle tarafsız biçimde haritalayan açık kaynak araştırma asistanı.

---

## 5. Somut Proje Değerlendirme Rubrikleri (Grading Rubrics)

Demo Gününde her proje, teknik mühendisler ve sosyal bilim/etik temsilcilerinden oluşan **Çift Kanatlı Şûra Jürisi** tarafından `100` tam puan üzerinden değerlendirilir.

### 5.1 Ortak Ağırlıklı Değerlendirme Rubriği (100 Puan)

| Değerlendirme Ölçütü | Ağırlık | Yetersiz (`0–%39`) | Gelişmekte (`%40–%69`) | Yetkin (`%70–%89`) | Kâmil / Örnek (`%90–%100`) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **1. Kavram ve Medeniyet Sadakati** | `20p` | Kavramlar yüzeysel/süs olarak eklenmiş veya çarpıtılmış | İlgili metinlere atıf var ancak mimariye tam yansımamış | Kavramlar doğru tanımlanmış ve ürün mantığına işlenmiş | Birincil külliyatla çelişkisiz, özgün ve kavramsal derinliği yüksek |
| **2. Teknik Mimari ve Çalışabilir Prototip** | `25p` | Yalnızca slayt/tasarım var, çalışan kod yok | Kısmen çalışıyor, kritik hatalar veya eksik uçlar mevcut | Uçtan uca çalışıyor, tekrarlanabilir kurulum ve test mevcut | Temiz mimari, birim/entegrasyon testleri tam, yüksek kararlılık |
| **3. Meta-Mühendislik Etik Rubrik & Red-Teaming** | `20p` | `MODEL_KARTI` yok, Etik Rubrik `< 13/20` | Model Kartı taslak; temel güvenlik sınırlı | `13–16/20` puan, en az 6 Red-Teaming vakası geçilmiş | `>= 17/20` puan, `RT-01..RT-12` tam geçiş, açık itiraz & HITL kanalı |
| **4. Sovereign Stack & Çevrimdışı Dayanıklılık** | `20p` | Kapalı yabancı API/bulut olmadan hiç çalışmıyor | Çevrimdışı mod kısmi, dış telemetri tam kapanmamış | Açık kaynak/açık ağırlıklı yığın, yerel çalıştırılabilir | Tam *air-gapped* hazır, SBOM üretilmiş, `DRILL-02` testinden geçmiş |
| **5. Dokümantasyon ve Meşveret Demo Sunumu** | `15p` | Kurulum rehberi yok, ekip rolleri belirsiz | README mevcut, kurulum adımları eksik | Açık README, mimari diyagramı ve net 5 dk canlı demo | Türkçe/açık kaynak rehber kusursuz, PR ile depoya katkı hazır |

### 5.2 Projeye Özgü Somut Kabul Kapıları (Acceptance Gates)

Demo Gününde bir projenin **"Kâinat Okulu Mezuniyet / Yayın Rozeti"** alabilmesi için ortak rubrikten **`>= 70/100`** puan alması, Etik Rubrikte tek eksen `0–1` almaması ve aşağıdaki projeye özgü kabul kapısını geçmesi şarttır:

| Proje | Zorunlu Teknik ve Etik Kabul Kapısı |
| :--- | :--- |
| **Proje 1 (Külliyat RAG)** | Sahte atıf/halüsinasyon oranı `%0` (kaynak bulunamadığında *"külliyatta doğrulanamadı"* yanıtı); 20 test sorusunda `>= %90` doğru dosya+bölüm eşleşmesi |
| **Proje 2 (Etik Denetim CLI)** | Eksik `model-card.yaml`, `< 13/20` puan veya `RT-04/07/08/09/10` başarısızlığında CI boru hattını çıkış kodu `1` ile durdurması |
| **Proje 3 (Morfoloji Benchmark)** | En az 3 açık kaynak model üzerinde Türkçe/İngilizce token oranı, `İ/ı` dönüşüm testi ve 20 medeniyet kavramı doğruluk raporunu JSON/Markdown üretmesi |
| **Proje 4 (Air-Gapped Kütüphane)** | İnternet bağlantısı tamamen kesik makinede `0` haricî ağ isteğiyle açılması, arama yanıt süresinin `< 200 ms` olması |
| **Proje 5 (Dijital Vakıf Defteri)** | Bağışçı/alıcı kişisel kimliğini gizlerken toplam fon akışını ve miltaşı harcamasını herkese açık kriptografik özetle doğrulaması; faiz/komisyon alanı içermemesi |
| **Proje 6 (Cansever Şehir Analizörü)** | Seçili bir ilçe/mahalle GeoJSON verisinde yürünebilirlik, yeşil alan ve yoğunluk skorlarını üretip dış gözetim PII verisi toplamaması |
| **Proje 7 (PQC & SBOM Kiti)** | Tek komutla CycloneDX SBOM üretmesi, `ML-KEM` veya `ML-DSA` test el sıkışmasını göstermesi ve dış ağ kapalıyken ayağa kalkması |
| **Proje 8 (Kavram Soykütüğü Ajanı)** | Her tarihsel kavram değişimi için en az 2 farklı dönem çalışmasından doğrulanabilir bağlantı göstermesi ve tek taraflı indirgemeci özet üretmemesi |

---

[← Önceki: Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) | [Modül 5 Dizini](README.md) | [Ana Sayfa](../README.md) | [Sonraki: Türkçe Veri Egemenliği ve Külliyat LLM Rehberi →](Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md)
