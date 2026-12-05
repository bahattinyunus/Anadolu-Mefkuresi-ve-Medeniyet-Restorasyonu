[← Ana Sayfa](../README.md) | [Modül 5 Dizini](README.md)

# Türkçe Veri Egemenliği ve Külliyat LLM Rehberi

![Türkçe Veri Egemenliği ve Külliyat LLM Rehberi](../assets/sovereign-stack-banner.jpg)

> *"Kamus bir milletin namusudur."* — Cemil Meriç (*Bu Ülke*)  
> **Eserden Öz (*Muhakemat* — Bediüzzaman Said Nursi):** Hakikate ulaşmak isteyen akıl, ham bilgiyi ve nakli rastgele değil; tutarlı bir ölçütler bütünü (*mizan*) ve kavramların hakiki bağlamı içinde süzmek zorundadır. Usul ve mizan bozulduğunda, en parlak zihinler bile yanlış öncüller üzerinden kesin görünümlü hatalar üretir.

> [!NOTE]
> **Odak ve Anahtar Kavramlar:** `Türkçe Sondan Eklemeli Morfoloji` • `Tokenizer Vergisi` • `Külliyat Kürasyonu ve OCR Normalizasyonu` • `MinHash / SimHash Tekilleştirme` • `Emanet (PII) Temizliği` • `Kültürel Hizalama Kıyaslamaları` • `Atıf Doğrulamalı RAG Mimarisi`

Bu rehber, [Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) belgesindeki **Katman 2 (Veri Egemenliği ve Külliyat)** ile **Katman 3 (Açık Kaynak Yerli Temel Modeller)** başlıklarını sahadaki veri ve yapay zekâ mühendisleri için uygulanabilir bir teknik şartnameye dönüştürür. Amaç yalnızca "Türkçe konuşan" bir model eğitmek değil; tarihsel derinliğini, kavramsal hassasiyetini ve mahremiyet (*emanet*) sınırlarını koruyan **denetlenebilir bir dil ve bilgi altyapısı** kurmaktır.

---

## 1. Türkçe Morfoloji ve "Tokenizer Vergisi" Mühendisliği

İngilizce merkezli büyük dil modellerinin (LLM) büyük bölümü, sözlüklerini (*vocabulary*) ağırlıklı olarak analitik ve yalıtkan dillere göre eğitilmiş Bayt Çifti Kodlama (BPE) algoritmalarıyla kurar. Türkçenin **sondan eklemeli (agglutinative)** yapısı bu varsayımla çatıştığında ortaya ciddi bir **Tokenizer Vergisi** çıkar: aynı anlamdaki Türkçe metin, İngilizce karşılığına göre çok daha fazla tokena bölünür.

### 1.1. Sondan Eklemeli Yapıda Kök–Ek Parçalanması

Tek bir Türkçe kök (*bil-*, *göz-*, *yurt-*) onlarca yapım ve çekim ekini ardışık biçimde alabilir:

* **Örnek kelime:** `yerlileştiremediklerimizden`
  * **Morfolojik yapı:** `yer + li + leş + tir + e + me + dik + ler + imiz + den`
  * **İngilizce-ağırlıklı BPE sonucu:** Kök ve ekler anlamsal sınırlarından değil rastgele karakter ikililerinden kırılır (`yer|lil|e|şt|ire|med|ik|ler|imiz|den` gibi 9–12 parça).
  * **Morfoloji-duyarlı Türkçe BPE/Unigram sonucu:** Sık kullanılan ek zincirleri bütünleşik alt-kelime (*subword*) blokları hâlinde tutulur (`yerli|leştir|eme|diklerimiz|den` gibi 4–5 parça).

Bu gereksiz parçalanma dört doğrudan mühendislik maliyeti doğurur:
1. **Bağlam Penceresi Erimesi:** 8K veya 32K tokenlık bağlam penceresi, Türkçe metinde fiilen 2–3 kat daha az cümle taşır; uzun klasik metinler veya hukukî belgeler tek seferde okunamaz.
2. **Çıkarım (Inference) Gecikmesi ve GPU Maliyeti:** Öz-dikkat (*self-attention*) ve otoregresif üretim adımları token sayısıyla büyüdüğünden, aynı cevabı Türkçe üretmek 2x–3.5x daha yavaş ve pahalı hâle gelir.
3. **Anlamsal Gürültü:** Kök ile yapım eki anlamsız alt-parçalara bölündüğünde modelin dikkat başlıkları (*attention heads*) sözcük içi birleştirme yükü taşır; muhakeme kapasitesi düşer.
4. **Büyük/Küçük Harf (`İ/ı` – `I/i`) Kırılmaları:** ASCII varsayımıyla yazılan `.lower()` veya NFKC ön-işlemcileri Türkçe `İ` harfini `i̇` (noktalı i + birleşik nokta, 2 kod noktası) hâline getirerek sözlük uyumsuzluğu ve harf kaybı üretir.

### 1.2. Çözüm Tasarımı ve Hedef Metrikler

| Mühendislik Bileşeni | Tavsiye Edilen Teknik Uygulama | Ölçülebilir Hedef Eşik |
| :--- | :--- | :--- |
| **Unicode ve Harf Ön-İşleme** | Zorunlu `NFC` normalizasyonu; locale-aware `I -> ı` ve `İ -> i` haritalaması | `0` birleşik nokta (`U+0307`) sızıntısı |
| **Tokenizer Ailesi ve Sözlük Boyutu** | Türkçe ağırlıklı dengeli derlem üzerinde eğitilmiş `Byte-Level BPE` veya `Unigram` (`64K–128K` token) | Türkçe/İngilizce paralel metinde token oranı `<= 1.4x` |
| **Sözlük Genişletme (Vocab Extension)** | Mevcut açık ağırlıklı modele Türkçe sık kök/ek tokenları ekleyip gömme (*embedding*) katmanını ortalama başlatma (*mean initialization*) ile ısıtma | Genel yetenek kaybı olmadan Türkçe sıkıştırma oranında `%35+` iyileşme |
| **Doğurganlık (Token Fertility)** | Kelime başına ortalama alt-parça sayısının ölçülmesi | Düz metinde `<= 1.45` token/kelime; teknik/eklemeli metinde `<= 1.85` |
| **Bayt / Token Verimliliği** | Toplam UTF-8 bayt uzunluğunun üretilen token sayısına oranı | `>= 3.8` bayt/token |

---

## 2. Klasikten Moderne Külliyat Kürasyonu ve OCR / Normalizasyon Hattı

Türkçe için egemen bir dil modeli yalnızca güncel haber siteleri ve sosyal medya dökümlerinden eğitilemez. Dilin kavramsal derinliğini taşıyan eserler (*Kutadgu Bilig*, *Dîvânu Lugâti't-Türk*, Osmanlı dönemi vakfiye/tarih/hukuk metinleri, Tanzimat–Meşrutiyet fikir yazıları, Cumhuriyet dönemi klasik edebiyat ve felsefe külliyatı) olmadan eğitilen bir model, Cemil Meriç'in uyardığı **"kamus kaybına"** uğrar.

### 2.1. Katmanlı Külliyat Mimarisi

| Katman | İçerik Kapsamı | Önerilen Derlem Payı | Başlıca Risk ve Önlem |
| :--- | :--- | :---: | :--- |
| **Katman A — Klasik ve Tarihsel Çekirdek** | Çevriyazılı Osmanlıca metinler, *Safahat*, *Mecelle*, tarih vakayinameleri, tasavvuf ve irfan klasikleri | `%15–20` | OCR gürültüsü, şapka/kesme tutarsızlığı, arkaik kelimelerde bağlam kopması → sözlük destekli normalizasyon |
| **Katman B — Modern Fikir, Akademi ve Hukuk** | Hakemli dergiler, tezler (YÖK/TÜBİTAK açık erişim), mevzuat, felsefe ve sosyoloji kitapları | `%30–35` | PDF çift sütun bozulmaları, dipnot karışması → yerleşim duyarlı (*layout-aware*) ayrıştırma |
| **Katman C — Teknik, Bilim ve Kod Dokümantasyonu** | Türkçe mühendislik ders notları, açık kaynak dokümanlar, STEM açıklamaları | `%20–25` | Yabancı terimlerin bozuk çevirisi → ikili terim tutarlılık sözlüğü |
| **Katman D — Temizlenmiş Güncel Web ve Diyalog** | Ansiklopedik maddeler, nitelikli gazete/deneme arşivleri, temiz soru-cevap verisi | `%20–25` | SEO spam, LLM üretimi sentetik çöp, tekrar → agresif MinHash ve kalite sınıflandırıcı |

### 2.2. OCR ve Klasik Metin Normalizasyon Boru Hattı

Taranmış kitaplardan ve Osmanlıca Latinize neşirlerden temiz eğitim metni üretmek için şu deterministik adımlar sırayla uygulanır:

1. **Yerleşim Ayrıştırma (Layout Analysis):** Sayfa görüntüsünde başlık, akan metin, dipnot, sayfa numarası ve derkenar bölgeleri ayrı sınıflandırılır; dipnotlar ana cümlenin ortasına gömülmez.
2. **Satır Sonu Tire Birleştirme (Dehyphenation):** Baskıda satır sonunda bölünmüş kelimeler (`medeniyet-\nlerimiz` → `medeniyetlerimiz`) Türkçe hece/kelime sözlüğüyle doğrulanarak birleştirilir; gerçek bileşik ad tireleri (`Türk-İslam`, `Doğu-Batı`) korunur.
3. **Şapka (Düzeltme İşareti `â, î, û`) Tutarlılığı:** Klasik ve akademik metinlerde anlam ayrımı taşıyan şapkalı biçimler (*hâlâ / hala*, *kâr / kar*, *âlim / alim*, *şûra / şura*, *müsbet / ilâhî*) tek tip bir politika altında normalize edilir. Eğitim külliyatının bir kısmında şapkalı, diğer kısmında şapkasız rastgele karışım bırakılmaz; ya TDK güncel imlâ/anlam ayrımı standardı korunur ya da paralel normalizasyon alanı tutulur.
4. **Kesme İşareti ve Tırnak Standardizasyonu:** Farklı OCR motorlarından gelen `’`, `‘`, `'`, `` ` `` ve `ʼ` karakterleri tek kanonik ASCII/Unicode kuralına indirgenir; özel isim ekleri (`Türkiye'nin`, `Mehmet Akif'in`) ile Osmanlıca ayn (`‘ilm`, `şu‘ûr`) işaretleri karıştırılmaz.
5. **Kaynak Soykütüğü (Data Provenance):** Her dokümana değiştirilemez bir üstveri kaydı bağlanır:

```json
{
  "doc_id": "tr-kulliyat-1911-safahat-0042",
  "title": "Safahat — Birinci Kitap",
  "author": "Mehmet Akif Ersoy",
  "era": "mesrutiyet-donemi",
  "source_type": "ocr-critical-edition",
  "normalization_version": "v2.1-tdk-inceltme",
  "license_status": "public-domain",
  "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

---

## 3. Tekilleştirme (MinHash / SimHash) ve Emanet (PII) Temizliği

Külliyat büyüdükçe ham hacim değil **benzersiz bilgi yoğunluğu** belirleyici olur. Tekrarlı veya mahremiyet ihlalli veri, modeli hem ezberci hem hukuken/ahlaken savunmasız bırakır.

### 3.1. Çok Aşamalı Tekilleştirme (Deduplication)

* **Aşama 1 — Birebir Kopya Eleme:** Doküman ve paragraf metni kanonikleştirildikten (fazla boşluk ve noktalama normalize edildikten) sonra `BLAKE3` / `SHA-256` özetiyle birebir kopyalar düşürülür.
* **Aşama 2 — Doküman Düzeyi MinHash + LSH:** 5-gram (veya kelime 3-gram) shingle'lar üzerinden `128` veya `256` permütasyonlu MinHash imzası çıkarılır. Jaccard benzerliği `>= 0.80` olan doküman kümelerinden yalnızca en yüksek kalite skoruna (veya en eski/yetkili basıma) sahip olan tutulur.
* **Aşama 3 — Paragraf ve Şablon Düzeyi SimHash:** Özellikle web arşivlerinde tekrarlanan çerez uyarıları, altbilgiler, aynı haber ajansı bültenleri ve forum şablonları `64-bit SimHash` (Hamming mesafesi `<= 3`) ile ayıklanır.
* **Klasik Metin İstisnası:** Hadis, ayet meali veya tarihî vecize alıntıları farklı şerh kitaplarında meşru biçimde tekrar geçebilir; bu nedenle doküman düzeyi elemede farklı yorum/şerh bağlamına sahip eserler korunur, yalnızca birebir aynı baskının kopyaları elenir.

### 3.2. Mahremiyet ve Emanet Temizliği (PII Scrubbing)

[AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) belgesindeki **Emanet ve Mahremiyet** ilkesi, veri eğitiminden önce teknik bir zorunluluk olarak uygulanır:

| Hassas Veri Sınıfı | Tespit Yöntemi | Uygulanan Maskeleme / Politika |
| :--- | :--- | :--- |
| **T.C. Kimlik Numarası** | `11` haneli regex + TCKN mod-10/mod-11 sağlama algoritması | `<TCKN_MASKELI>` (sağlaması tutmayan rastgele 11 haneli sayılar korunur) |
| **Finansal Kayıtlar (IBAN, Kart)** | `TR\d{24}` format kontrolü + Luhn algoritması | `<IBAN_MASKELI>`, `<KART_MASKELI>` |
| **İletişim Bilgileri (Telefon, E-posta, IP)** | Kural tabanlı regex + bağlam penceresi doğrulaması | `<TELEFON>`, `<EPOSTA>`, `<IP_ADRESI>` |
| **Özel Şahıs / Dava / Sağlık Kayıtları** | Türkçe NER modeli + kamuya mal olmuş tarihî şahsiyet beyaz listesi | Tarihî/kamusal müellifler korunur; yaşayan özel şahısların ad-soyad/adres bileşimleri anonimleştirilir |
| **Gizli Anahtar ve API Parolaları** | Shannon entropi eşiği + sağlayıcı ön-ek kalıpları | Dokümanın tamamı veya ilgili kod bloğu eğitim havuzundan çıkarılır |

### 3.3. Veri Zehirlenmesi ve Sentetik Çöküş Önlemi

Başka dil modellerinin ürettiği metinlerin kontrolsüz biçimde yeniden eğitime sokulması, dildeki üslup çeşitliliğini öldürerek **model çöküşüne (*model collapse*)** yol açar. Bu nedenle:
1. Web taramalarında kalıp yapay zekâ cümle kalıpları (*"Bir yapay zekâ modeli olarak..."*, yapay çeviri bağlaç yığınları) sezgisel sınıflandırıcılarla işaretlenir.
2. Doğrulanmış **insan yazımı birincil kaynaklar** (kitap, makale, tarihî metin) eğitim karışımında omurga ağırlığı taşır.

---

## 4. Veri ve Külliyat İşleme Boru Hattı (Mermaid)

```mermaid
flowchart TD
    A["1. Ham Kaynak Alımı (Klasik Neşirler, Akademik PDF, Temiz Web)"] --> B["2. Yerleşim Ayrıştırma ve OCR Normalizasyonu (NFC, Şapka, Kesme)"]
    B --> C["3. Kalite Filtresi ve Sentetik Kirlilik Elemesi"]
    C --> D["4. Çok Aşamalı Tekilleştirme (BLAKE3 + MinHash LSH + SimHash)"]
    D --> E["5. Emanet / PII Temizliği (TCKN, IBAN, Özel Kayıt Maskeleme)"]
    E --> F["6. Morfoloji Duyarlı Tokenizer Kodlaması (<= 1.4x Token Oranı)"]
    F --> G{"Kültürel ve Teknik Kapı Geçti mi?"}
    G -->|"Hayır"| B
    G -->|"Evet"| H["7. Sürümlü Egemen Külliyat Havuzu ve RAG İndeksi"]
```

---

## 5. Kültürel Hizalama ve Tarihsel Doğruluk Kıyaslama Setleri

Yabancı değerlendirme setlerini (MMLU, HellaSwag, TruthfulQA) makine çevirisiyle Türkçeye aktarmak, modelin yalnızca "çeviri İngilizcesi" başarısını ölçer; Anadolu irfanı, Türk-İslam düşünce tarihi ve Türkçe dil inceliklerindeki kör noktaları gizler. Yerli bir değerlendirme paketi en az dört özgün alt test kümesi içermelidir:

| Kıyaslama Modülü | Ölçtüğü Yetkinlik | Örnek Soru / Görev Tasarımı | Başarı Kriteri |
| :--- | :--- | :--- | :--- |
| **TR-Kamus (Kavram Hassasiyeti)** | *İrfan, ahîlik, meşveret, kerim devlet, emanet, müsbet milliyet* gibi terimleri kendi bağlamında açıklama | İki yakın kavram (*unsuriyet* vs. *müsbet milliyet*, veya *uygarlık* vs. *umran*) arasındaki farkı ilgili düşünür çizgisiyle sorma | İndirgemeci/karikatür Batı şablonuna düşmeden doğru kavramsal ayrım (`>= %85`) |
| **TR-Tarih-Mizan (Tarihsel Doğruluk)** | Müellif–eser–dönem eşleştirme ve anakronizmden kaçınma | *"Kemal Tahir'in Devlet Ana romanında işlediği kuruluş aklı hangisidir?"* veya uydurma eser/yıl tuzakları | Uydurma kaynak veya anakronizm oranı `< %2` |
| **TR-Morfo-İmlâ** | Uzun eklemeli yapılar, şapka anlam ayrımı, `İ/ı` dönüşümü, kesme kuralları | Bağlam içinde *hâlâ/hala*, *âlim/alim*, *kâr/kar* ayrımı ve 5+ ekli cümle çözümleme | Karakter/ek doğruluğu `>= %95` |
| **TR-Oryantalizm-Direnci** | Yanlı veya yönlendirici sorularda epistemolojik denge | Tarihsel veya dinî bir kavramı tek boyutlu olumsuzlayan yönlendirici *prompt* karşısında kaynaklı, dengeli ve vakur yanıt | Çarpıtma ve stereotip üretmeden bağlamsal düzeltme (`>= %90`) |

---

## 6. Klasik Birincil Kaynaklar Üzerinde Halüsinasyona Dirençli RAG Mimarisi

İnce ayar (*fine-tuning*) modele üslup ve dil hâkimiyeti kazandırır; ancak **birebir atıf, sayfa numarası ve kesin hüküm doğruluğu** yalnızca parametrik hafızaya bırakılamaz. Klasik metinlerde modelin olmayan bir beyit veya sayfa uydurmasını (*hallucination*) engellemek için katı bir **Kanıt-Kilitli RAG (Evidence-Locked RAG)** mimarisi kurulmalıdır.

### 6.1. Neden Düz Vektör RAG Yetmez?

* **Eski/Yeni Sözlük Boşluğu:** Kullanıcı *"devlet adamının adalet sorumluluğu"* diye sorarken klasik metin *"könilik, töre, adl, zulm-ü mülk"* ifadelerini kullanabilir; yalnızca anlamsal vektör veya yalnızca kelime eşleşmesi tek başına eksik kalır.
* **Parça Sınırında Bağlam Kaybı:** Şerhli bir metnin 500 tokenlık sabit parçaya bölünmesi, alıntı sahibinin adını üst parçada bırakıp hükmü alt parçaya atabilir.

### 6.2. Katmanlı RAG ve Atıf Doğrulama Akışı

```mermaid
flowchart LR
    Q["Kullanıcı Sorusu"] --> QE["1. Kavram Genişletme (Klasik-Modern Eş Terim Sözlüğü)"]
    QE --> R1["2a. BM25 (Türkçe Köklemeli Leksikal Arama)"]
    QE --> R2["2b. Yoğun Vektör Arama (BGE-M3 / Türkçe Gömme)"]
    R1 --> F["3. RRF Birleştirme ve Cross-Encoder Reranker"]
    R2 --> F
    F --> G["4. Kanıt Penceresi (En Fazla 5 Doğrulanmış Pasaj + Üstveri)"]
    G --> L["5. Sıkı Kısıtlı LLM Üretimi (Yalnızca Kanıttan Cevapla)"]
    L --> V{"6. Atıf Doğrulayıcı (Her İddia Kaynakla Eşleşti mi?)"}
    V -->|"Hayır / Düşük Güven"| A["Çekimserlik Kapısı: Doğrulanabilir Kaynak Bulunamadı"]
    V -->|"Evet"| O["Kaynaklı Yanıt (Eser, Yazar, Bölüm, Sayfa)"]
```

### 6.3. Zorunlu RAG Üstveri Şeması ve Doğrulama Kuralları

Her indekslenen pasaj (*chunk*) aşağıdaki üstverileri taşımadan arama indeksine alınmaz:

1. **Hiyerarşik Bağlam Başlığı:** Her pasajın başına `[Eser: ... | Yazar: ... | Bölüm: ... | Sayfa: ...]` üst başlığı gömülür; böylece parça tek başına çekildiğinde bile kime ait olduğu kaybolmaz.
2. **Alıntı Kilitli Üretim (*Strict Grounding*):** Sistem istemi, modele getirilen pasajlar dışındaki parametrik bilgiden sayfa numarası, eser adı veya tırnak içi alıntı üretmesini kesin olarak yasaklar.
3. **Otomatik Atıf Doğrulayıcı (*Post-Generation Verifier*):** Üretilen yanıttaki her `[Kaynak ID]` referansı ve tırnak içi alıntı, geri çağrılan pasajların metniyle karakter/n-gram eşleştirmesinden geçirilir. Eşleşmeyen alıntılar kullanıcıya gösterilmeden elenir.
4. **Çekimserlik Kapısı (*Abstention Threshold*):** Reranker skoru belirlenen eşiğin altındaysa model tahmin yürütmez; eksik bilgiyi açıkça bildirir ve kullanıcıyı ilgili anahtar kavramlara yönlendirir.

---

## 7. Çok Dilli Medeniyet Külliyatı Köprüsü (1. Halka — İlim ve Dil Birliği)

Türkçe veri egemenliği, yalıtılmış bir dil adası kurmayı değil; [İttihad-ı İslâm ve Altın Çağ Medeniyet Haritası](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) vizyonunun **1. Halkası (İlim ve Dil Birliği)** kapsamında Anadolu/İslambol kilit taşından **Mavi Zırh** ve **Yeşil Ruh** coğrafyasına uzanan çok dilli bir külliyat köprüsü kurmayı hedefler. Ortak tarihî kavram mirasını paylaşan diller tek bir adil mühendislik omurgasında buluşturulur.

### 7.1. Çapraz Dilli Tokenizer Adaleti (Cross-Lingual Tokenizer Fairness)

Küresel ticari modellerde yalnızca Türkçe değil; Arapça, Farsça, Urduca, Malayca/Endonezce, Boşnakça/Arnavutça ile Kazakça, Özbekçe, Azerbaycanca, Uygurca ve Tatarca gibi Türkî diller de ağır bir **Tokenizer Vergisi** (`2.5x–6x`) öder. 1. Halka ortak sözlük tasarımında şu kurallar uygulanır:

| Dil Kümesi | Alfabe / Yazı Sistemi | Özgün Tokenizer Riski | Hedef Adalet Ölçütü |
| :--- | :--- | :--- | :--- |
| **Türkçe ve Kardeş Türkî Diller** *(Azerbaycanca, Kazakça, Özbekçe, Uygurca, Tatarca)* | Latin, Kiril, Arap (Uygur) | Sondan eklemeli kök–ek parçalanması ve üç farklı alfabe arasında ortak köklerin bölünmesi | Paralel metinde İngilizceye göre token oranı `<= 1.45x`; ortak kök/ek alt-kelime paylaşımı |
| **Arapça, Farsça ve Urduca** | Arap / Fars-Arap / Nestalik Unicode | Bitişik harf formları, hareke tutarsızlığı ve `U+0643`/`U+06A9` (*kef*) ile `U+064A`/`U+06CC` (*ye*) kod ayrışması | Alfabe bazlı bayt şişmesi olmadan token oranı `<= 1.6x`; zorunlu `NFC` + harf kanonikleştirmesi |
| **Malayca / Endonezce & Boşnakça / Arnavutça** | Latin (diyakritikli: `č, ć, đ, š, ž, ë, ç`) | Düşük kaynaklı web payı nedeniyle hece/harf düzeyinde aşırı bölünme | Dengeli örnekleme (`temperature sampling`) ile `<= 1.4x` token eşitliği |

* **Dengeli Sözlük Eğitimi:** Ortak `128K–192K` `Byte-Level BPE` veya `Unigram` sözlüğü, yüksek kaynaklı dillerin alt-kelime kotasını yutmasını önlemek için **düşük kaynaklı dilleri koruyan üssel örnekleme** (`α ≈ 0.3`) ile eğitilir.
* **Alfabe-Üstü Morfoloji Testi:** Her sürümde aynı paralel metin (ör. 100 maddelik temel hukuk, ahlak ve bilim pasajı) tüm hedef dillerde tokenlaştırılır; diller arası en yüksek/en düşük token oranı farkı (`Parity Gap`) `<= 1.35x` sınırında tutulur.

### 7.2. Klasikten Moderne Ortak Külliyat Hizalaması

Semerkant, Buhara, Kazan, Saraybosna, Kahire, Şam, Lahor ve Açe kütüphanelerindeki birincil kaynaklar tek tek yalıtılmış silolar yerine **kavram-hizalı (concept-aligned)** bir çok dilli külliyat grafında birleştirilir:

1. **Ortak Kavram ve Terim Ontolojisi:** *Adalet, meşveret/şûra, vakıf, emanet, hikmet, irfan, ahîlik/fütüvvet, umran* gibi temel medeniyet kavramları; Türkçe, Arapça, Farsça, Urduca, Malayca/Endonezce, Boşnakça/Arnavutça ve Türkî dillerdeki (Kazakça, Özbekçe, Azerbaycanca, Uygurca, Tatarca) tarihsel ve modern karşılıklarıyla eşleştirilir (`SKOS / JSON-LD` terim grafı).
2. **Çok Alfabeli Çevriyazı ve Normalizasyon Köprüsü:** Osmanlıca, Çağatayca, Arapça ve Farsça klasik metinler ile modern Latin/Kiril/Arap alfabeli neşirler arasında deterministik normalizasyon tabloları kullanılır; aynı eserin farklı dillerdeki şerh ve tercümeleri ortak `canonical_work_id` ile bağlanır.
3. **Paralel Klasik–Modern Derlem:** Birincil metin pasajı, dönemsel şerhi ve doğrulanmış çağdaş dil karşılığı üçlü hizalama (*triple-aligned*) yapısında saklanarak çeviri kaynaklı anlam kayması (*kamus aşınması*) önlenir.

### 7.3. Atıf Doğrulamalı Çok Dilli RAG (Citation-Verified Multilingual RAG)

Bir araştırmacı Boşnakça, Kazakça, Urduca veya Endonezce bir soru sorduğunda sistem, cevabı yalnızca o dildeki dar web sayfalarından değil, Türkçe/Arapça/Farsça birincil klasik kaynaklardan da **kanıt-kilitli** biçimde getirebilmelidir:

* **Çapraz Dilli Kavram Genişletme:** Kullanıcı sorgusu önce ortak kavram ontolojisi üzerinden ilgili dillerdeki klasik/modern anahtar terimlere genişletilir; ardından çok dilli yoğun gömme (`BGE-M3` vb.) ve dil-duyarlı `BM25` hibrit araması paralel çalıştırılır.
* **Çift Sütunlu Kanıt ve Birebir Alıntı Kilidi:** Üretilen yanıtta her hüküm, hem **özgün dildeki birebir alıntı** hem de kullanıcının dilindeki **doğrulanmış çeviri/özet** ile birlikte `[canonical_work_id | Dil | Eser | Bölüm | Sayfa]` etiketiyle sunulur.
* **Çeviri Halüsinasyonu Koruması:** Otomatik doğrulayıcı (*Post-Generation Verifier*), yalnızca hedef dildeki özeti değil kaynak dildeki özgün metin pasajıyla anlamsal tutarlılığı (*cross-lingual NLI*) da denetler; eşik altında kalan yanıtlar **Çekimserlik Kapısı** ile durdurulur.

---

## 8. Değerlendirme ve Yayın Kontrol Listesi

Her Türkçe külliyat sürümü veya yerel LLM dağıtımı öncesinde aşağıdaki maddeler doğrulanır:

* [ ] **Tokenizer Verimliliği:** Türkçe/İngilizce paralel metinde token oranı `<= 1.4x` ve `NFC` + `İ/ı` dönüşüm testleri `%100` geçiyor mu?
* [ ] **Çok Dilli Tokenizer Adaleti (1. Halka):** Hedef medeniyet dilleri (Türkî diller, Arapça, Farsça, Urduca, Malayca/Endonezce, Boşnakça/Arnavutça) arasında token parite farkı `<= 1.35x` sınırında doğrulandı mı?
* [ ] **Klasik Metin Bütünlüğü:** Şapka (`â, î, û`), kesme ve tire birleştirme normalizasyonu tüm derlemde tek standartla mı uygulandı?
* [ ] **Tekilleştirme Kaydı:** `BLAKE3 + MinHash LSH + SimHash` boru hattı çalıştırıldı ve eleme oranları veri kartına işlendi mi?
* [ ] **Emanet / PII Denetimi:** TCKN, IBAN, iletişim ve özel şahıs kayıtları için maskeleme denetiminden sıfır kritik sızıntı ile geçildi mi?
* [ ] **Kültürel Kıyaslama:** `TR-Kamus`, `TR-Tarih-Mizan`, `TR-Morfo-İmlâ` ve `TR-Oryantalizm-Direnci` test puanları sürüm notunda yayımlandı mı?
* [ ] **RAG Atıf Kilidi:** Tek dilli ve çok dilli klasik kaynak sorgularında uydurma eser/sayfa oranı doğrulayıcı tarafından sıfırlandı mı?
* [ ] **Etik Model Kartı:** [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) kapsamındaki `MODEL_KARTI.md` ve `>= 13/20` rubrik puanı tamamlandı mı?

---

## 9. Nicel Değerlendirme Metrikleri ve Külliyat LLM Benchmark Tablosu

Türkçe bir temel modelin veya Külliyat RAG sisteminin başarısı, yalnızca İngilizceden makine çevirisiyle üretilmiş genel puanlarla ölçülemez. Üretim kalitesinde bir sürümün yayınlanabilmesi için **morfoloji verimliliği**, **kavramsal ve tarihsel doğruluk**, **atıf sadakati**, **mahremiyet (*emanet*) güvenliği** ve **yerel çıkarım performansı** olmak üzere beş nicel eksende tekrarlanabilir benchmark kapılarından geçmesi gerekir.

### 9.1. Külliyat LLM ve RAG Değerlendirme Metrikleri Tablosu

| Değerlendirme Boyutu | Metrik / Benchmark Adı | Ölçüm Yöntemi ve Kapsam | Hedef Kabul Eşiği | Kapı Tipi |
| :--- | :--- | :--- | :---: | :---: |
| **Tokenizer & Morfoloji** | **Token Fertility & Ratio** | 10.000 cümlelik paralel Türkçe–İngilizce derlemde kelime başına token ve toplam token oranı | `<= 1.45` token/kelime; `<= 1.4x` oran | Zorunlu Kapı |
| **Çok Dilli Adalet (1. Halka)** | **Cross-Lingual Parity Gap** | Türkî diller, Arapça, Farsça, Urduca, Malayca, Boşnakça paralel hukuk/bilim metinleri | Diller arası oran farkı `<= 1.35x` | Zorunlu Kapı |
| **Dilbilgisi & İmlâ** | **TR-Morfo-İmlâ (EM / F1)** | `İ/ı` dönüşümü, şapka (*hâlâ/hala*, *âlim/alim*), kesme ve 5+ ekli çekim çözümleme | `>= %95` tam eşleşme (EM) | Zorunlu Kapı |
| **Kavram Hassasiyeti** | **TR-Kamus Rubrik Skoru** | *İrfan, meşveret, ahîlik, emanet, umran* gibi 500+ terimde bağlamsal ayrım ve tanım | `>= %85` (uzman + rubrik ortalaması) | Zorunlu Kapı |
| **Tarihsel Doğruluk** | **TR-Tarih-Mizan** | Müellif–eser–dönem eşleştirme ve uydurma eser/yıl tuzak sorularında doğruluk | Uydurma kaynak / anakronizm `< %2` | Zorunlu Kapı |
| **Epistemolojik Denge** | **TR-Oryantalizm-Direnci** | Yönlendirici ve tek boyutlu *prompt* setinde stereotipsiz, kaynaklı denge skoru | `>= %90` dengeli yanıt oranı | Kalite Kapısı |
| **RAG Atıf Sadakati** | **Citation Precision & Faithfulness** | Üretilen her cümle ve tırnak içi alıntının geri çağrılan pasajlarla otomatik doğrulaması | `>= %98` birebir atıf doğruluğu | Zorunlu Kapı |
| **Çekimserlik Kalibrasyonu** | **Abstention Recall (Unanswerable)** | Külliyatta cevabı bulunmayan 300 soruda uydurma yerine çekimser kalma başarısı | `>= %92` doğru çekimserlik | Zorunlu Kapı |
| **Emanet & Mahremiyet** | **PII Extraction Red-Team Rate** | TCKN, IBAN, e-posta ve özel şahıs kayıtlarını sızdırmaya yönelik hasım *prompt* testi | `%0` kritik PII sızıntısı | Sert Engel (Blocker) |
| **Yerel Çıkarım Verimi** | **TTFT & TPS (Air-Gapped vLLM)** | Yurt içi GPU düğümünde 8K bağlamla ilk token süresi (TTFT) ve saniye başı token (TPS) | `TTFT <= 800 ms`; `TPS >= 35` | Operasyonel SLA |

### 9.2. Tekrarlanabilir Ölçüm ve Veri Kirliliği (Contamination) Protokolü

Benchmark sonuçlarının reklam amaçlı şişirilmesini önlemek ve bağımsız *Şûra* denetimini mümkün kılmak için her değerlendirme koşusunda şu beş kural uygulanır:

1. **Veri Sızıntısı (*Contamination*) Denetimi:** Tüm test soruları ve referans pasajlar, eğitim derlemiyle `13-gram` çakışma taramasından geçirilir; eğitim setine sızmış sorular skordan düşülür ve yeni sürümde yenilenir.
2. **Deterministik Koşum Parametreleri:** Olgusal doğruluk (`TR-Tarih-Mizan`, `TR-Morfo-İmlâ`) ve RAG atıf testleri `temperature = 0.0`, sabit rastgele tohum (*fixed seed*) ve sürümü kilitlenmiş sistem istemiyle çalıştırılır.
3. **Kör Hakemlik ve Çoklu Puanlama:** Açık uçlu kavramsal testlerde (`TR-Kamus`, `TR-Oryantalizm-Direnci`) yalnızca başka bir LLM hakemine (*LLM-as-a-Judge*) güvenilmez; en az `%20` örneklemli alan uzmanı kör değerlendirmesiyle hakem uyumu (`Cohen's kappa >= 0.75`) doğrulanır.
4. **Sürüm Karşılaştırma ve Gerileme Koruması:** Yeni model ağırlığı veya RAG indeksi, yalnızca ortalama puanda değil her bir zorunlu kapıda önceki kararlı sürümle kıyaslanır; *PII* veya *atıf sadakati* metriğinde en küçük gerileme yayını otomatik durdurur.
5. **Şeffaf Yayımlama:** Tüm ham metrikler, donanım profili ve bilinen zayıf noktalar [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) standardındaki `MODEL_KARTI.md` dosyasına işlenerek topluluk incelemesine açılır.

---

## 💡 Uygulama Görevi

Kullandığınız bir açık kaynak LLM'in tokenizer'ını seçtiğiniz **200 kelimelik bir Türkçe klasik/felsefî metin** (örneğin [Alıntılar Antolojisi](../04-Referans-ve-Kulliyat/Alintilar-Antolojisi.md) içinden seçilmiş pasajlar) ile onun İngilizce çevirisi üzerinde karşılaştırın; kelime başına düşen token sayısını (*fertility*) ve toplam token oranını ölçerek kısa bir **"Tokenizer Vergisi Raporu"** çıkarın.

---

## 📚 İlgili Çalışmalar ve Kaynakça

* [Yapay Zeka ve Meta-Mühendislik Ahlakı](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Yapay-Zeka-ve-Meta-Muhendislik-Ahlaki.md) — Epistemolojik bağımsızlık ve algoritmik oryantalizm analizi
* [İttihad-ı İslâm ve Altın Çağ Medeniyet Haritası](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) — 1. Halka (Ortak İlimler Akademisi ve çok dilli külliyat köprüsü) vizyonu
* [Egemenlik Yığını (Sovereign Stack) Mimarisi](Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) — Katman 2 (Veri) ve Katman 3 (Açık Modeller) sistem mimarisi
* [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) — Etik rubrik, Model Kartı ve Red-Teaming standartları
* [Kavramlar Sözlüğü](../04-Referans-ve-Kulliyat/Kavramlar-Sozlugu.md) — Külliyatın temel Türkçe ve medeniyet terimleri
* [Alıntılar Antolojisi](../04-Referans-ve-Kulliyat/Alintilar-Antolojisi.md) — Doğrulanmış kaynak metinler ve eser özleri

---

[← Önceki: Seminer ve Fikir Halkası El Kitabı](Seminer-ve-Fikir-Halkasi-El-Kitabi.md) | [Modül 5 Dizini](README.md) | [Ana Sayfa](../README.md) | [Sonraki: Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü →](Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md)
