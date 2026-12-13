# RFC-001: Türkçe Sondan Eklemeli Morfoloji İçin Tokenizer Adaleti Standardı (`<= 1.4x`)

> Bu Şûra İstişare Teklifi (RFC), [Açık Kaynak Vakıf ve Şûra Yönetişim Protokolü](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Acik-Kaynak-Vakif-ve-Sura-Yonetisim-Protokolu.md) ve [templates/RFC_SABLONU.md](../templates/RFC_SABLONU.md) uyarınca hazırlanmış yürürlükteki referans kaydıdır.

- **Yazar(lar):** Türkçe Doğal Dil ve Külliyat Çalışma Grubu (*Anadolu-LLM Çekirdek Usta Kurulu*)
- **Durum:** Kabul Edildi *(15 günlük Meşveret süreci tamamlandı)*
- **Oluşturulma Tarihi:** `2026-11-20`
- **İstişare Bitiş Tarihi:** `2026-12-05` *(15 gün Meşveret süresi; asgarî `14 gün` şartı sağlandı)*
- **İlgili Alanlar:** Veri Egemenliği, Tokenizer Mimarisi, Çok Dilli 1. Halka Adaleti, Çıkarım Maliyeti

## 1. Özet

Bu RFC, `Anadolu-LLM-7B-Sovereign` başta olmak üzere Külliyat ekosisteminde geliştirilen veya hizalanan tüm açık ağırlıklı dil modelleri için **Türkçe Morfolojik Tokenizer Adaleti Standardını** zorunlu sürüm kapısı hâline getirir. Teklif uyarınca aynı anlama sahip paralel Türkçe–İngilizce kıyaslama derleminde **token sayısı oranı `<= 1.4x`**, düz metin kelime başına alt-parça doğurganlığı (*token fertility*) **`<= 1.45`**, bayt/token verimliliği **`>= 3.8`** olmak zorundadır. Ayrıca `NFC` Unicode normalizasyonu ve yerel ayar duyarlı `I -> ı` / `İ -> i` haritalamasıyla birleşik nokta (`U+0307`) sızıntısının sıfırlanması şart koşulur.

## 2. Gerekçe ve Çözülen Sorun

İngilizce merkezli BPE sözlükleri, Türkçenin sondan eklemeli yapısını (`yerlileştiremediklerimizden` gibi 9–10 ekli yapıları) kök–ek sınırlarından değil rastgele karakter parçalarından kırmaktadır. Bu durum **Tokenizer Vergisi (`2.2x–3.5x`)** doğurarak:

1. Bağlam penceresini fiilen yarıya/üçte bire düşürmekte ve uzun klasik metinlerin ya da mevzuatın tek geçişte işlenmesini engellemektedir.
2. Öz-dikkat (*self-attention*) ve otoregresif üretim maliyetini artırarak yurt içi egemen GPU kümelerinin verimliliğini düşürmektedir.
3. ASCII varsayımıyla yapılan `.lower()` dönüşümlerinde `İ -> i̇` (`U+0069 U+0307`) kırılmasına ve *kamus* kavramlarında anlamsal gürültüye yol açmaktadır.

Bu sorun, [Türkçe Veri Egemenliği ve Külliyat LLM Rehberi](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Turkce-Veri-Egemenligi-ve-Kulliyat-LLM-Rehberi.md) bölüm 1 ve 7'de tanımlanan hedeflerin bağlayıcı CI/CD eşiğine dönüştürülmesiyle çözülmektedir.

## 3. Teknik ve Mimari Tasarım

- **Etkilenen Bileşenler ve Arayüzler:**
  - Ön-işleme hattı: Zorunlu `unicodedata.normalize("NFC", text)` ve `TR_LOWER_MAP` (`I -> ı`, `İ -> i`) geçişi.
  - Sözlük eğitimi: `128K` token boyutlu, Türkçe ağırlıklı ve kardeş dilleri koruyan üssel örneklemeli (`α = 0.3`) `Byte-Level BPE` veya `Unigram` tokenizer.
  - Mevcut açık ağırlıklı modeller için sözlük genişletme (*Vocab Extension*): Yeni eklenen Türkçe kök/ek tokenlarının gömme (*embedding*) ve `lm_head` ağırlıkları, bileşen alt-parçalarının ortalaması (*mean initialization*) ile başlatılıp `50B` tokenlık karma derlem üzerinde sürekli ön-eğitim (*continual pretraining*) ile ısıtılır.
  - Doğrulama metriği: `10.000` cümlelik paralel `TR-EN` ve `100` maddelik çok dilli `1. Halka` (Azerbaycanca, Kazakça, Özbekçe, Arapça, Farsça, Boşnakça, Endonezce) kıyaslama seti üzerinde `token_ratio <= 1.4x` ve `parity_gap <= 1.35x` kapısı.
- **Geriye Dönük Uyumluluk (*Breaking Changes*):** Sözlük ID eşlemesi değiştiği için önceki tokenizer (`v0.x`) ile oluşturulmuş ön-tokenleştirilmiş `.bin/.parquet` eğitim parçaları ve KV-cache önbellekleri doğrudan kullanılamaz; sürüm `1.0.0` ile yeni indeks etiketi (`tokenizer_rev: "tr-morph-128k-v1"`) zorunlu kılınır.
- **Geri Dönüş (*Rollback*) Planı:** Üretim çıkarım sunucularında (`vLLM`) yeni tokenizer dağıtımı `%5 -> %25 -> %100` *canary* akışıyla yapılır; `TR-Morfo-İmlâ` doğruluğu `< %95` veya `TTFT > 800 ms` gözlenirse trafik `10 dakika` içinde önceki imzalı `v0.9` model/tokenizer konteyner imajına döndürülür.

## 4. Etik, Güvenlik ve Egemenlik Etkisi (Meta-Mühendislik Denetimi)

- **Emanet ve Mahremiyet:** Tokenizer eğitim derlemine hiçbir ham kullanıcı sohbeti veya PII içeren kayıt alınmaz; tüm eğitim metinleri `TCKN/IBAN` maskeleme ve `BLAKE3 + MinHash` tekilleştirme kapısından geçirilir.
- **Adalet ve Erişilebilirlik:** `<= 1.4x` oranı Türkçe kullanıcıların aynı donanım ve bağlam bütçesiyle İngilizce kullanıcılarla eşit hizmet almasını sağlar; `α = 0.3` üssel örneklemesi düşük kaynaklı kardeş dillerin (Kazakça, Uygurca, Boşnakça vb.) sözlük kotasının ezilmesini önler.
- **Bağımlılık ve *Kill-Switch* Riski:** Tokenizer dosyaları (`tokenizer.json`, `vocab.json`, `merges.txt`) ve doğrulama betikleri tamamen açık kaynaklıdır; hiçbir dış API veya tescilli C++ kütüphanesine bağımlı değildir.
- **İnsan Onuru (*Human-in-the-Loop*):** Klasik ve şapkalı kelimelerde (`hâlâ/hala`, `âlim/alim`, `şûra/şura`) anlam ayrımı bozulması saptandığında son karar dilbilimci ve alan uzmanı heyetine aittir.

## 5. Alternatifler ve Dışlanan Seçenekler

1. **Mevcut İngilizce-Ağırlıklı `32K` BPE Sözlüğünü Olduğu Gibi Kullanmak:** Sıfır mühendislik maliyeti sunar ancak `2.4x` Türkçe token vergisi ve `32K` bağlam erimesi nedeniyle kabul edilemez çıkarım gecikmesi yaratır; reddedildi.
2. **Sözlük Boyutunu `256K+` Düzeyine Çıkarmak:** Token oranını `1.12x` seviyesine indirse de gömme (*embedding*) matrisini aşırı büyüterek `7B` sınıfı modellerde yerel GPU bellek bütçesini (%18 ek VRAM) zorlamaktadır; `128K` en uygun denge noktası olarak seçildi.
3. **Kural Tabanlı Ön-Kökleyici (*Stemmer*) ile Kelime Parçalama:** Şapkalı/eklemeli istisnalarda bilgi kaybına yol açtığı ve geri dönüşümsüz (*non-invertible*) olduğu için dışlandı.

## 6. Şûra Kararı ve Azınlık Şerhi

- **Oylama Sonucu:** **6 Lehte / 0 Aleyhte / 1 Çekimser** — **KABUL EDİLDİ** *(Kurumsal `%33` ve tek yargı alanı `%40` anti-capture tavanları içinde `5/7` Şûra imzasıyla onaylandı; `Anadolu-LLM-7B-Sovereign v1.0.0` ile `1.24x` oranında canlıya alındı.)*
- **Azınlık Şerhi ve İzlenecek Risk Eşiği:** Çekimser kalan 1 üye, Osmanlıca çevriyazılı metinlerde (`‘ilm`, `şu‘ûr`) kesme/ayn işaretlerinin tek token yerine 2–3 karaktere bölünme oranının izlenmesini şerh düştü. Şûra, bir sonraki üç aylık gözden geçirmede (`2027-03-08`) klasik metin alt kümesinde `token_fertility <= 1.65` eşiğinin ayrıca raporlanmasına karar verdi.
