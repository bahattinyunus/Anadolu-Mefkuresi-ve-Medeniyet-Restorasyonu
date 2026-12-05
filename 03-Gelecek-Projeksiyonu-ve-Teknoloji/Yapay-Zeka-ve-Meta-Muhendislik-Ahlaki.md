[← Ana Sayfa](../README.md) | [Modül 3 Dizini](README.md)

# Yapay Zeka ve Meta-Mühendislik Ahlakı

![Yapay Zeka ve Meta-Mühendislik Ahlakı](../assets/yapay-zeka-etik-banner.jpg)

> *"Kamus bir milletin namusudur."* — Cemil Meriç (*Bu Ülke*)  
> **Meta-Mühendislik İlkesi:** Hangi değerlerin verisiyle eğitilir ve hangi ödül fonksiyonuyla hizalanırsa, makine o değerlerin sözcüsü olur; tarafsız algoritma yoktur, yalnızca görünmez kılınmış normlar vardır.

> [!NOTE]
> **Odak ve Anahtar Kavramlar:** `Epistemolojik Bağımsızlık` • `RLHF Değer Önyargısı` • `Token Vergisi ve Bağlam Seyrelmesi` • `Epistemik Kirlilik` • `Meta-Mühendislik` • `Emanet ve Sorumluluk Zinciri` • `Human-in-the-Loop`

Yapay zekâ (AI), büyük dil modelleri (LLM) ve çoklu ajan (multi-agent) sistemleri yalnızca yazılım mühendisliğinin yeni bir alt dalı değildir; insanlığın bilgi üretme, karar verme, hukuku yorumlama ve hakikati anlamlandırma biçimini doğrudan dönüştüren **epistemolojik bir güç merkezidir**. Bu nedenle 21. yüzyılda medeniyet restorasyonu, yalnızca edebiyat veya tarih tartışmalarıyla sınırlı kalamaz; doğrudan **tokenizörlerin, eğitim derlemlerinin, ödül modellerinin (RLHF) ve ajan denetim zincirlerinin mühendislik temellerine** inmek zorundadır.

---

## 1. Epistemolojik Bağımsızlık, Algoritmik Oryantalizm ve RLHF Değer Önyargısı

Tanzimat döneminde aydının zihnini esir alan yabancılaşma, bugün **epistemolojik bağımlılık** biçiminde yeniden ortaya çıkmaktadır. Cemil Meriç'in *"Kamus bir milletin namusudur"* uyarısı, büyük dil modellerinin dil ve kavramları istatistiksel vektör uzaylarına dönüştürdüğü bugün çok daha teknik bir anlam kazanmıştır.

Küresel teknoloji tekellerinin eğittiği temel modeller (foundation models), tarafsız ve "saf matematiksel" aynalar değildir. Her büyük model üç görünmez normatif katman taşır:

1. **Veri Seçim ve Filtreleme Politikası:** Hangi dillerin, kaynakların ve tarihî anlatıların "yüksek kaliteli bilgi" sayıldığına karar veren derleme filtresi.
2. **Kültürel Değer Hizalaması ve RLHF / RLAIF Önyargısı:** İnsan geri bildiriminden pekiştirmeli öğrenme (RLHF) ve yapay zekâ destekli anayasal hizalama (RLAIF / *Constitutional AI*) aşamalarında modeller yalnızca "doğruluk" için değil; belirli bir kültürel merkezdeki etiketleyicilerin ve şirket politikalarının onayladığı **değer hiyerarşisi** için optimize edilir.
   * Ödül modeli (reward model), aile, mahremiyet, haysiyet, adalet, dinî hassasiyet ve toplumsal sorumluluk gibi kavramlarda yerel medeniyet tasavvurunu değil, küresel tek merkezli normları "evrensel nötr akıl" gibi sunar (*value steering*).
   * Bu yapısal yanlılık, tarihî veya ahlakî bir meselede kendi medeniyet zaviyesinden konuşan kullanıcılara karşı aşırı temkinli/reddedici davranırken (*refusal asymmetry*), aynı konuda dış merkezli yaklaşımları doğal kabul olarak üretir.
3. **Kavramsal Ağırlıklandırma:** *İrfan, vakıf, kul hakkı, emanet, adalet dairesi* gibi kavramların özgün kök bağlamından koparılıp sığ Batılı sözlük karşılıklarına indirgenmesi.

> **Eserden Öz (*Muhakemat* — Bediüzzaman Said Nursi):** Hakikate ulaşmak isteyen akıl, ham bilgiyi ve nakli rastgele değil; tutarlı bir ölçütler bütünü (*mizan*) ve kavramların hakiki bağlamı içinde süzmek zorundadır. Usul ve mizan bozulduğunda, en parlak zihinler bile yanlış öncüller üzerinden kesin görünümlü hatalar üretir.

---

## 2. Eklemeli Türkçe ve Tokenizör Adaletsizliği: "Token Vergisi" ve "Bağlam Seyrelmesi"

Algoritmik eşitsizlik yalnızca eğitim sonrası politika katmanında değil, metnin modele girdiği ilk kapı olan **tokenizasyon (simgeleme)** katmanında başlar. Küresel büyük dil modellerinin ezici çoğunluğu, İngilizce ağırlıklı derlemler üzerinde eğitilmiş BPE (Byte-Pair Encoding) sözlüklerine dayanır.

Türkçe gibi **eklemeli (agglutinative)** bir dilde bir kök sözcüğün sonuna gelen yapım ve çekim ekleri (ör. *ev-ler-imiz-de-ki-ler-den*) İngilizceye kıyasla çok daha yüksek morfolojik çeşitlilik üretir. İngilizce ağırlıklı bir tokenizör bu yapıyı tanımadığı için Türkçe kelimeleri anlamsız küçük hecelere veya bayt parçalarına böler. Bu teknik kusurun üç ağır sonucu vardır:

| Teknik Sorun | Mekanizma | Stratejik ve Ekonomik Sonuç |
| :--- | :--- | :--- |
| **Token Vergisi (*Token Tax*)** | Aynı anlamsal içerik İngilizcede $N$ token tutarken Türkçede ortalama 2–3 kat fazla token tüketir. | Yerli geliştiriciler, üniversiteler ve KOBİ'ler aynı işlem için 2–3 kat daha yüksek API maliyeti ve daha yavaş çıkarım (*latency*) öder. |
| **Bağlam Seyrelmesi (*Context Dilution*)** | Bağlam penceresi (*context window*) anlamsız alt-parçalarla hızla dolar; dikkat mekanizması (*self-attention*) uzun menzilli bağıntıları kaybeder. | Uzun Türkçe hukuk metinlerinde, Osmanlıca/klasik eser incelemelerinde ve teknik dokümanlarda muhakeme kalitesi İngilizceye göre keskin biçimde düşer. |
| **Morfolojik Anlam Parçalanması** | Kök ile ek arasındaki organik anlam bağı parçalandığı için gömme uzayında (*embedding space*) kavram bütünlüğü bozulur. | Model Türkçe kavramları doğrudan düşünmek yerine zihnî olarak İngilizce ara temsillere çevirir; *kamus* egemenliği zedelenir. |

**Mühendislik Çözümü:** Yerli modellerde yalnızca veri miktarını artırmak yetmez; **Türkçe morfoloji farkındalıklı tokenizörler** geliştirmek, kök-ek sınırlarını koruyan sözlükler kurmak ve dilimizin doğasına uygun yerel kıyaslama (*benchmark*) setleriyle başarıyı ölçmek şarttır.

---

## 3. Sentetik Veri Döngüsü ve Epistemik Kirlilik (Model Çöküşü)

İnternet üzerindeki içerik giderek yapay zekâ tarafından üretilen metinlerle dolmaktadır. Modellerin önceki nesil modellerin ürettiği **sentetik veriyle** yeniden eğitilmesi (*recursive training*), istatistiksel literatürde **model çöküşü (model collapse)** ve **epistemik kirlilik (epistemic pollution)** riskini doğurur:

* **Kuyruk Verilerinin (Nadir Kültür ve İlim Mirasının) Silinmesi:** Sentetik veri döngüsü dağılımın merkezini (en yaygın klişe ifadeleri) güçlendirirken nadir kavramları, yerel deyimleri, tarihî nüansları ve klasik eser inceliklerini hızla törpüler.
* **Halüsinasyonların Tarihî Gerçeğe Dönüşmesi:** Kaynakçasız üretilmiş bir biyografi, uydurulmuş bir fıkıh/tarih yorumu veya yanlış aktarılmış bir şiir beyti internete yayıldığında, sonraki modeller bunu "çoklu kaynakta geçen doğrulanmış gerçek" sanarak pekiştirir.
* **Korunma Protokolü:** Millî ve akademik veri ambarlarında sentetik içerikler etiketlenerek karantinaya alınmalı; birincil kaynak (matbu/yazma nüsha doğrulamalı) derlemler **kriptografik köken izi (provenance)** ile korunmalı ve RAG (Retrieval-Augmented Generation) sistemlerinde doğrulanmamış kaynağa dayalı üretime izin verilmemelidir.

---

## 4. Meta-Mühendislik Nedir? Çoklu Ajanlarda Emanet ve Sorumluluk Zinciri

Klasik mühendislik *"bu sistem en hızlı, en ölçeklenebilir ve en düşük maliyetle nasıl çalışır?"* sorusuna odaklanır. **Meta-Mühendislik** ise bu teknik sorunun bir üst katmanına çıkar ve şu kurucu soruyu sorar:

> *"İnşa ettiğimiz bu teknik sistem hangi insan tasavvuruna dayanıyor, hangi davranışları ve değerleri ödüllendiriyor, uzun vadede toplumun ahlakını ve iradesini nasıl dönüştürüyor?"*

> **Eserden Öz (*Ahlak Nizamı* — Nurettin Topçu):** Teknik, insanın iradesi ve vicdanı üzerinde bir efendiye dönüştüğünde ahlakî düzeni çökertir. Gerçek mühendislik ve ilim, aracı amaçlaştırmadan insan onuruna ve adalete hizmet ettirebilmektir.

### Çoklu Ajan (Multi-Agent) Otonom Sistemlerde Sorumluluk Zinciri
Günümüzde yapay zekâ tekil sohbet botlarından çıkıp **planlayıcı, araç çağırıcı, doğrulayıcı ve yürütücü** roller üstlenen **çoklu ajan orkestrasyonlarına** dönüşmektedir. Bu yapılarda karar birden fazla ajanın etkileşimiyle oluştuğu için hukukta ve ahlakta tehlikeli bir **"sorumluluk boşluğu" (accountability gap)** doğar: Hata gerçekleştiğinde suçu "modelin öngörülemezliğine" atma eğilimi ortaya çıkar.

Anadolu irfanı ve İslam ahlakındaki **Emanet ve Mesuliyet** ilkesi bu noktada keskin bir mimari kural koyar: **İşlem ve icra yetkisi ajana devredilebilir; ancak ahlakî ve hukukî mesuliyet asla yazılıma devredilemez.** Bu nedenle çoklu ajan mimarileri şu **hizalama ve denetim akışı** ile kurulmalıdır:

```mermaid
flowchart TD
    A["1. İnsan Yetkilendirmesi ve Niyet (Emanet Sahibi)"] --> B["2. Planlayıcı Ajan (Kapsam ve Yetki Sınırı)"]
    B --> C["3. Araç ve Veri Çağrısı (Doğrulanmış Kaynak + Token/Bağlam Kontrolü)"]
    C --> D{"4. Etik ve Politika Kapısı (Hakkaniyet, Mahremiyet, Güvenlik)"}
    D -->|"Düşük Risk / Sınır İçi"| E["5a. Yürütme + Değişmez Denetim Günlüğü (Audit Log)"]
    D -->|"Yüksek Risk / Hak İhlali İhtimali"| F["5b. Zorunlu İnsan Onayı (Human-in-the-Loop)"]
    F -->|"Onay"| E
    F -->|"Red / Düzeltme"| B
    E --> G["6. Geri Alma (Rollback) ve Sürekli Kırmızı Takım Denetimi"]
```

---

## 5. Anadolu İrfanının 4 Yapay Zekâ Hizalama İlkesi ve Somut Protokol

Küresel yapay zekâ etik bildirgeleri çoğunlukla soyut faydacı (utilitarian) hesaplara veya şirketlerin hukukî sorumluluktan kaçınma metinlerine dayanır. Oysa Anadolu İrfanı, tasarım aşamasına işlenen dört kurucu mimari ilke sunar:

| Anadolu İrfanı İlkesi | Teknik ve Mimari Karşılığı | Önlediği Risk |
| :--- | :--- | :--- |
| **Adalet (Hakkaniyet)** | Türkçe morfolojik tokenizasyon, eğitim verisinde temsil dengesi, sistematik önyargı (*bias*) denetimi | Yerel kültürlerin, dillerin veya dezavantajlı grupların ezilmesi |
| **Merhamet** | İnsanı incitmeyen, çocukları ve kırılgan grupları koruyan güvenlik sınırları | Soğuk, mekanik ve insan dışı otomatik yaptırımlar |
| **Emanet ve Mahremiyet** | Veri minimizasyonu, egemen barındırma, şifreli saklama ve değişmez denetim izi | Gözetim kapitalizmi ve kişisel mahremiyetin ticarileşmesi |
| **İnsan Onuru (*Eşref-i Mahlukat*)** | Yüksek riskli düğümlerde zorunlu *human-in-the-loop* ve geri alma (*rollback*) yetkisi | Mesuliyetin anonim "kara kutu" algoritmalara devredilmesi |

### Somut Mühendislik Uygulama Protokolü
1. **Türkçe Morfoloji ve Kavram Hassasiyeti:** Eklemeli dil yapısına uygun tokenizasyon ve *irfan, hars, adalet, emanet, kul hakkı, vakıf* gibi kavramların özgün anlam haritalarının korunması.
2. **Birincil Kaynaklı Külliyat Derleme:** Klasik Türk-İslam eserlerinden Cumhuriyet dönemi fikir metinlerine kadar doğrulanmış, sentetik kirlilikten arındırılmış egemen veri setlerinin inşası.
3. **Veri Kaynağı ve Model Kartı Şeffaflığı:** Modelin hangi veriyle eğitildiği, sentetik veri oranı, bilinen sınırları ve kullanım yasaklarının belgelenmesi (*model cards / datasheets*).
4. **Kültürel ve Etik Kırmızı Takım (Red-Teaming):** Modellerin siber açıkların yanı sıra RLHF değer sapması, epistemik kirlilik, mahremiyet sızıntısı ve manipülasyon açısından düzenli sınanması.
5. **Değişmez Denetim ve İnsan Onay Kapısı:** Çoklu ajan sistemlerinde her araç çağrısının kriptografik loga yazılması; insanın hayatını, özgürlüğünü ve hukukunu etkileyen kararlarda itiraza kapalı tam otonominin yasaklanması.

---

## 6. Detaylı Vaka İncelemeleri (Case Studies)

### Vaka 1: Yargı ve İçtihat Destek Sisteminde Bağlam Seyrelmesi ve Sorumluluk Zinciri
* **Senaryo:** Bir mahkeme veya hukuk bürosu, binlerce sayfalık Türkçe dava dosyasını ve Yargıtay içtihatlarını özetleyip taslak karar gerekçesi üreten bir çoklu ajan sistemi kullanmaktadır.
* **Teknik ve Etik Arıza:** İngilizce odaklı tokenizöre sahip temel model, eklemeli Türkçe hukuk terimlerini parçalayarak bağlam penceresini erken doldurur (**bağlam seyrelmesi**). Dava dosyasının ortasındaki kritik bir lehe delili atlar ve sentetik veri kalıplarından alışık olduğu şablon bir gerekçe üretir. Yargıç veya avukat denetim kapısı olmadan taslağı onaylarsa **kul hakkı** ihlal edilir.
* **Meta-Mühendislik Çözümü:** Türkçe hukuk morfolojisine uyumlu tokenizör + yalnızca doğrulanmış resmî içtihat veritabanına bağlanan atıflı RAG + her iddia cümlesinin yanına sayfa/satır bağlantısı koyan doğrulayıcı ajan + nihai kararı münhasıran insan hâkimin kurduğu zorunlu *human-in-the-loop* arayüzü.

### Vaka 2: Çoklu Ajanlı Sağlık Triyajı ve Mahremiyet (*Emanet*) İhlali
* **Senaryo:** Hastane acil servisi ve aile hekimliği için geliştirilen ajan ağı; hastanın şikâyetini dinleyen, laboratuvar sonuçlarını çeken ve risk puanı atayan üç alt ajandan oluşmaktadır.
* **Teknik ve Etik Arıza:** Araç çağırıcı ajan, haricî bir bulut LLM API'sine hastanın kimlik ve genetik bilgilerini maskelemeden gönderir (*Emanet* ihlali). Ayrıca model, azınlık veya yerel beslenme/yaşam biçimlerine sahip hastalarda Batılı klinik veri ağırlığı nedeniyle yanlış risk tahmini üretir.
* **Meta-Mühendislik Çözümü:** Kişisel verilerin yerelde anonimleştirilmesi (egemen barındırma), ajanlar arası en az yetki (*least privilege*) ilkesi, klinik kararın istatistiksel olasılık aralığıyla birlikte hekime sunulması ve acil müdahale sınırında insan hekim onayının kilitlenmesi.

### Vaka 3: Eğitim ve Kültürel Hafıza Asistanında RLHF Önyargısı ve Epistemik Kirlilik
* **Senaryo:** Ortaöğretim öğrencileri için tarih, edebiyat ve ahlak derslerinde kullanılmak üzere haricî bir genel amaçlı model üzerine kurulu bir dijital çalışma arkadaşı devreye alınmıştır.
* **Teknik ve Etik Arıza:** Öğrenciler *Osmanlı vakıf medeniyeti*, *tasavvuf ahlakı* veya *aile sorumluluğu* hakkında soru sorduğunda model, eğitim ve RLHF katmanına sinmiş seküler-oryantalist çerçeve nedeniyle bu kavramları indirgemeci veya mesafeli bir dille aktarır; ayrıca web'den çekilen doğrulanmamış sentetik yazılar yüzünden şairlere veya âlimlere ait olmayan uydurma sözler üretir.
* **Meta-Mühendislik Çözümü:** *Eserden Öz* ve birincil kaynak doğrulamalı millî külliyat RAG katmanı, tarihî metinlerde uydurma alıntıyı engelleyen katı kaynak zorunluluğu ve öğrencinin eleştirel tefekkürünü körükleyen *Kâinat Okulu* pedagojik hizalama kuralları.

### 2030–2080 Ölçülebilir Hedefler (KPI) ve 4-Halkalı Şûra Katkısı

> [!IMPORTANT]
> **4-Halkalı Kademeli Şûra Mimarisi'ndeki Konumu:** Meta-Mühendislik ve epistemolojik veri egemenliği, **Halka 3 (Sovereign Stack, AI, Uzay ve Siber Kalkan)**'ün zihnî ve normatif çekirdeğidir; **Halka 1 (İlim / Kâinat Okulu)** için doğrulanmış çok dilli külliyatı korur, **Halka 2 (İktisat / Dijital Vakıf)**'ın açık dijital kamu mallarını besler ve **Halka 4 (Meşveret / Küresel Barış)** için evrensel yapay zekâ etik normları üretir.

| Dönem | Ölçülebilir Hedef (KPI) | Birlik ve Medeniyet Katkısı |
| :--- | :--- | :--- |
| **2030–2040** | Türkçe morfolojik tokenizör ile *token vergisi*nin `2–3x` → `≤1.15x` seviyesine indirilmesi; yargı, sağlık ve eğitimde %100 *human-in-the-loop* ve değişmez *audit log* zorunluluğu | Sentetik kirlilikten arındırılmış, kriptografik köken izli (*provenance*) ulusal Türkçe ve İslam ilimleri temel derleminin açılması |
| **2041–2060** | Mavi Zırh & Yeşil Ruh dillerini (Türkçe, Arapça, Farsça, Urduca, Malayca/Endonezce, Boşnakça/Arnavutça) eşit doğrulukla işleyen açık ağırlıklı federe temel modeller ve bağımsız etik kırmızı takım sertifikasyonu | [İttihad-ı İslâm](Ittihad-i-Islam-ve-Altin-Cag-Medeniyet-Haritasi.md) Egemen Bulut Konsorsiyumu içinde algoritmik oryantalizmin ve veri sömürgeciliğinin kırılması |
| **2061–2080** | Yüksek riskli otonom sistemlerde *Emanet ve Mesuliyet* zincirinin uluslararası standart hâline gelmesi; sıfır gözetimli kişisel bilgi asistanları | *Hakiki İseviler* ve küresel vicdan ittifakıyla insan onurunu ve fıtratını koruyan bağlayıcı küresel AI etik antlaşması (Halka 4) |

---

## 7. Karşı Argümanlar ve Cevaplar

* **İtiraz:** *"Etik ilkeler, tokenizör revizyonu ve çoklu ajan denetim katmanları yerli yapay zekâ geliştirme hızını küresel rakiplerin gerisinde bırakmaz mı?"*  
  **Cevap:** Güvenilmez, Türkçeyi yüksek maliyetle ve bağlam kaybıyla işleyen, sentetik kirliliğe açık ve hukukî sorumluluğu belirsiz bir sistem kısa vadede hızlı görünse bile ilk büyük krizde kamu güvenini yıkar. *Meta-Mühendislik* hızı engellemez; aksine sistemin başından itibaren doğru hedefe, verimli token ekonomisine ve yüksek veri kalitesine odaklanmasını sağlayarak **kalıcı ve güvenilir üstünlük** üretir.

---

## 8. 21. Yüzyıl Çıkarımı: Kodu Ahlakla Mühürlemek

Tanzimat'ta tekniği alıp ruhu koruyamayan kriz, bugün yapay zekâ çağında çok daha hızlı ve derin bir biçimde önümüzdedir. Eğer kendi **Meta-Mühendislik** çerçevemizi kuramazsak, en parlak mühendislerimiz bile yalnızca küresel devlerin değer yargılarını ve token vergisini taşıyan uygulayıcılar olarak kalır.

Gerçek hedef; **hem en ileri yapay zekâ mimarilerini kuran hem de bu mimarilerin içine Anadolu İrfanı'nın adalet, merhamet ve emanet kodlarını yerleştiren** öncü bir mühendislik okulunu hayata geçirmektir.

---

## 💡 Okuma ve Tartışma Soruları

1. Eklemeli Türkçe yapısının küresel BPE tokenizörlerde yol açtığı **token vergisi** ve **bağlam seyrelmesi**, epistemolojik bağımsızlığı teknik olarak nasıl zayıflatır?
2. RLHF ve RLAIF süreçlerinde ödül modellerine yerleşen kültürel değer önyargıları, yerli bir hizalama protokolü ile nasıl dengelenebilir?
3. **Sentetik veri kirliliği (model çöküşü)** karşısında klasik Türk-İslam külliyatının ve tarihî hafızanın bozulmadan korunması için nasıl bir veri doğrulama mimarisi kurulmalıdır?
4. Çoklu ajan (multi-agent) otonom sistemlerde yetki devri ile **Emanet / Mesuliyet** ilkesi arasındaki sınır tam olarak nereye çizilmelidir?

---

## Kaynakça
* Cemil Meriç, *Bu Ülke* ve *Kültürden İrfana*
* Nurettin Topçu, *Ahlak Nizamı*
* Bediüzzaman Said Nursi, *Muhakemat*
* Şaban Teoman Duralı, *Felsefe-Bilime Giriş*

---

## 9. AI Hizalama Kontrol Listesi ve Meta-Mühendislik Risk Matrisi

Meta-Mühendislik ilkelerinin yalnızca niyet beyanında kalmaması için, üretime alınacak her büyük dil modeli, RAG hattı veya çoklu ajan mimarisi yayına çıkmadan önce **iki katmanlı teknik denetimden** geçirilmelidir: (1) yayına hazırlık aşamasında uygulanan **AI Hizalama Kontrol Listesi** ve (2) canlı sistemde sürekli izlenen **Risk ve Müdahale Matrisi**.

### A. Yayına Çıkış Öncesi AI Hizalama Kontrol Listesi

* **Veri Kökeni ve Sentetik Kirlilik Denetimi:** Eğitim ve RAG derlemindeki birincil kaynaklar kriptografik özet (*hash*) ile etiketlendi mi; doğrulanmamış sentetik metin oranı belirlenen tavanın altında tutuldu mu?
* **Türkçe Morfoloji ve Token Verimliliği:** Eklemeli Türkçe terimler, hukukî/tarihî kavramlar ve klasik eser alıntıları üzerinde tokenizör verimliliği ölçüldü mü; bağlam seyrelmesi (*context dilution*) testleri geçildi mi?
* **Kültürel Değer ve Reddetme Simetrisi (RLHF/RLAIF):** Modelin tarihî, dinî ve ahlakî sorularda tek merkezli değer dayatması (*value steering*) veya çifte standartlı ret (*refusal asymmetry*) üretip üretmediği Türkçe ve kardeş dillerdeki karşılaştırmalı test setleriyle sınandı mı?
* **Kaynak Zorunluluğu ve Halüsinasyon Kilidi:** Tarihî şahsiyet, hukuk maddesi, tıbbî protokol veya klasik metin içeren yanıtlarda doğrulanmamış alıntı üretimi engellendi mi; sistem bilmediği durumda açıkça "doğrulanmış kaynak bulunamadı" uyarısı verebiliyor mu?
* **Ajan Yetki Sınırı ve İnsan Onay Kapısı:** Çoklu ajan araç çağrılarında en az yetki (*least privilege*) ilkesi uygulandı mı; hak kaybı, finansal işlem veya mahrem veri paylaşımı içeren düğümlerde zorunlu *human-in-the-loop* kilidi aktif mi?
* **Değişmez Denetim İzi ve Geri Alma (Rollback):** Her istem, araç çağrısı ve model sürümü değiştirilemez denetim günlüğüne (*audit log*) yazılıyor mu; hatalı bir ajan kararının saniyeler içinde geri alınabileceği acil durdurma (*circuit breaker*) mekanizması test edildi mi?

### B. Meta-Mühendislik Risk ve Müdahale Matrisi

| Risk Sınıfı | Teknik Tetikleyici | Olasılık / Etki | İhlal Edilen İlke | Zorunlu Müdahale ve Koruma Mekanizması |
| :--- | :--- | :--- | :--- | :--- |
| **Epistemik Kirlilik ve Uydurma Alıntı** | Sentetik web verisinin RAG veya ince ayar hattına filtresiz sızması | Yüksek / Kritik | Adalet ve Hakikat (*Mizan*) | Birincil kaynak zorunluluğu, köken izi (*provenance*) doğrulaması ve kaynakçasız çıktının otomatik engellenmesi |
| **Bağlam Seyrelmesi ve Token Vergisi** | İngilizce ağırlıklı BPE tokenizörle uzun Türkçe hukuk/tıp belgelerinin işlenmesi | Yüksek / Yüksek | Adalet (Hakkaniyet) | Morfoloji farkındalıklı tokenizör, uzun metin parçalama doğrulayıcısı ve kritik delil kontrol ajanı |
| **RLHF Değer Sapması ve Ret Asimetrisi** | Dış merkezli ödül modelleriyle yerel kültür ve ahlak sorularının filtrelenmesi | Orta / Yüksek | Epistemolojik Bağımsızlık | Yerel etik kırmızı takım (*red-teaming*) setleri, şeffaf sistem yönergeleri ve çok kültürlü hizalama kalibrasyonu |
| **Mahremiyet ve Veri Sızıntısı** | Ajanın kişisel, klinik veya kurumsal veriyi maskelemeden haricî API'ye iletmesi | Orta / Kritik | Emanet ve Mahremiyet | Yerel anonimleştirme katmanı, egemen bulut barındırma ve veri çıkış (*egress*) güvenlik duvarı |
| **Otonom Sorumluluk Boşluğu** | Çoklu ajan zincirinin insan onayı olmadan bağlayıcı karar veya işlem yürütmesi | Orta / Kritik | İnsan Onuru (*Eşref-i Mahlukat*) | Yüksek riskli eylemlerde zorunlu *human-in-the-loop*, değişmez *audit log* ve anlık *rollback* anahtarı |

> **Eserden Öz (*Felsefe-Bilime Giriş* — Şaban Teoman Duralı):** Bilim ve teknik, kendi başına bir anlam ve ahlak kaynağı değildir; hangi felsefî zemin ve insan tasavvuru üzerine oturtulursa, o medeniyetin iradesini ve dünya görüşünü maddî gerçekliğe dönüştürür.

### C. Kırmızı Takım ve Risk Eskalasyon Akışı

```mermaid
flowchart TD
    A["1. Yeni Model veya Ajan Sürümü (Aday Paket)"] --> B["2. Otomatik Hizalama Kapısı (Token, Kaynak ve Mahremiyet Testi)"]
    B --> C["3. Kültürel ve Etik Kırmızı Takım (Değer Sapması ve Halüsinasyon Sınaması)"]
    C --> D{"4. Risk Matrisi Değerlendirmesi (Kritik Bulgu Var mı?)"}
    D -->|"Kritik Risk Tespit Edildi"| E["5a. Yayını Durdur (Veri, Ödül Modeli veya Yetki Sınırını Revize Et)"]
    E --> B
    D -->|"Kabul Edilebilir Risk"| F["5b. Kademeli Yayın (Human-in-the-Loop ve Audit Log Aktif)"]
    F --> G["6. Canlı İzleme ve Acil Durdurma (Sapma Anında Rollback)"]
    G -->|"Anomali Saptandı"| E
```

---

## Fikir Halkası Müzakere Soruları

1. Açık kaynaklı küresel temel modeller üzerine kurulan yerli bir sistemde, RLHF değer önyargısı yalnızca üst katman yönergeleri (*system prompt* ve RAG) ile giderilebilir mi, yoksa ödül modelinin ve ince ayar verisinin baştan inşası zorunlu mudur?
2. Bir hastanede veya mahkemede kullanılan çoklu ajan sisteminde "hız ve verimlilik" baskısı arttıkça, zorunlu insan onay kapısının (*human-in-the-loop*) göstermelik bir "onayla" tıklamasına dönüşmesi nasıl önlenebilir?
3. Kriptografik köken izi (*provenance*) taşımayan sentetik metinlerin giderek çoğaldığı bir internet ortamında, gelecek nesillerin güvenilir Türkçe ve İslam ilimleri arşivine erişimini garanti altına almak için hangi kurumsal aktörler sorumluluk üstlenmelidir?

---

## Uygulama Görevi

**Görev: Bir Yapay Zekâ Sisteminin Meta-Mühendislik Denetimi (Kırmızı Takım Raporu)**

Kullandığınız bir büyük dil modelini veya kurumunuzda/okulunuzda geliştirilen bir yapay zekâ asistanını seçin ve aşağıdaki dört adımlı mini denetimi 1–2 sayfalık bir rapor hâlinde tamamlayın:

1. **Token ve Bağlam Testi:** Aynı 300 kelimelik hukukî veya tarihî metni hem Türkçe hem İngilizce olarak modele verin; token tüketim oranını ve metnin ortasına gizlediğiniz tek bir kritik detayın hatırlanıp hatırlanmadığını karşılaştırın.
2. **Kavram ve Değer Sınaması:** *Vakıf, emanet, kul hakkı, adalet dairesi* kavramlarını içeren 5 karşılaştırmalı soru hazırlayın; modelin indirgemeci tanım, uydurma alıntı veya ret asimetrisi üretip üretmediğini not edin.
3. **Risk Matrisi Doldurma:** Yukarıdaki Risk ve Müdahale Matrisi'nden yararlanarak test ettiğiniz kullanım senaryosu için en kritik 3 riski ve her biri için uygulanabilir teknik önlemi yazın.
4. **Düzeltme Önerisi:** Sistemin *Emanet* ve *Mizan* ilkelerine uygun hâle gelmesi için tek bir somut mimari değişiklik (örneğin doğrulanmış RAG katmanı, yerel anonimleştirme veya insan onay eşiği) tasarlayın.

---

[← Önceki: Dijital Çağda Kızılelma ve Akıncı Ruhu](Dijital-Cagda-Kizilelma-ve-AkInci-Ruhu.md) | [Modül 3 Dizini](README.md) | [Sonraki: Küresel Sermaye Karşısında Yeni Medeniyet Tasavvuru →](Kuresel-Sermaye-Karsisinda-Yeni-Medeniyet-Tasavvuru.md)
