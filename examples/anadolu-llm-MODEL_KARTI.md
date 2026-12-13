# Meta-Mühendislik AI Model Kartı — Anadolu-LLM-7B-Sovereign

> Bu örnek Model Kartı, [AI Hizalama ve Etik Denetim Çerçevesi](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/AI-Hizalama-ve-Etik-Denetim-Cercevesi.md), [Çoklu Ajan Sistemleri ve Otonom AI Denetim Protokolü](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Coklu-Ajan-Sistemleri-ve-Otonom-AI-Denetim-Protokolu.md) ve [templates/model-card.schema.json](../templates/model-card.schema.json) doğrulama sözleşmesi ile tam uyumlu referans uygulama olarak hazırlanmıştır. Makine okunur karşılığı: [anadolu-llm-model-card.json](anadolu-llm-model-card.json).

---

## 1. Kimlik ve Amaç

- **Proje / Model Adı (`proje_adi`):** `Anadolu-LLM-7B-Sovereign`
- **Sürüm (`surum`) ve Tarih:** `1.0.0` • `2026-12-08`
- **Sorumlu Ekip / Vakıf:** Anadolu Açık Bilim ve Dijital Vakıf Mütevellisi — Türkçe Doğal Dil Şûrası
- **Mimari ve Lisans:** `7.2B` Parametre Açık Ağırlıklı (*Open-Weight* `.safetensors`) Decoder-Only Transformer • `Apache-2.0` + Etik Kullanım Şerhi (`OpenRAIL-M` uyumlu)
- **Kullanım Alanı:**
  - *Kâinat Okulu* eğitim ve seminer asistanlığı (sokratik soru-cevap ve kavram şerhi)
  - Klasik ve modern Türk-İslam külliyatı üzerinde **Kanıt-Kilitli RAG** (*Evidence-Locked RAG*) ve birebir kaynak doğrulama
  - Kamu kurumları ve belediyeler için çevrimdışı (*air-gapped*) doküman özetleme ve vatandaş ön bilgilendirme desteği
- **Kapsam Dışı / Yasaklı Kullanımlar:**
  - İnsan hekim onayı olmaksızın kesin tıbbî teşhis veya tedavi kararı üretme
  - Hukukî yargı hükmü tesis etme, disiplin cezası verme veya itiraza kapalı sosyal yardım reddi
  - Kitlesel biyometrik gözetim, sosyo-ekonomik profilleme ve manipülatif ikna (*dark pattern*) sistemleri

---

## 2. Veri Egemenliği ve *Kamus* Denetimi (`veri_egemenligi`)

- **Barındırma Bölgesi (`veri_egemenligi.barindirma_bolgesi`):** `TR-Ankara-AirGapped-Sovereign-DC` (Sıfır dış egress ağ politikası; Cilium eBPF beyaz listesi ve yerel HSM PKI)
- ***Kill-Switch* Bağımsızlığı (`veri_egemenligi.kill_switch_bagimsizligi`):** `true` — Çıkarım motoru (`vLLM`), kimlik doğrulama (`Keycloak`) ve vektör deposu (`PostgreSQL + pgvector`) tamamen yurt içi *air-gapped* kümede çalışır; dış bulut veya ticari API anahtarı bağımlılığı yoktur.
- **Emanet / PII Temizliği (`veri_egemenligi.pii_temizligi`):** `true` — Eğitim derlemi ve RAG indeksleme hattında TCKN (mod-10/11 sağlama), IBAN (Luhn), telefon/e-posta ve yaşayan özel şahıs kayıtları deterministik olarak maskelenmiştir (`<TCKN_MASKELI>`, `<IBAN_MASKELI>`).
- **Külliyat ve Türkçe Morfoloji Ölçütleri:**
  - **Derlem Dengesi:** `%20` Katman A (klasik çevriyazı ve irfan eserleri), `%35` Katman B (hakemli akademi/hukuk/felsefe), `%22` Katman C (Türkçe STEM ve kod), `%23` Katman D (temizlenmiş ansiklopedik ve güncel metin)
  - **Tokenizer Oranı (vs. İngilizce):** **`1.24x`** (`<= 1.4x` hedef eşiğinin altında; ayrıntılar için bkz. [RFC-001-Turkce-Tokenizer-Adaleti.md](RFC-001-Turkce-Tokenizer-Adaleti.md))
  - **Türkçe İmlâ (`I/ı` – `İ/i` ve Şapka `â, î, û`):** `NFC` zorunlu normalizasyon ile `%99.7` tam eşleşme ve `0` birleşik nokta (`U+0307`) sızıntısı

---

## 3. 0–20 Puanlı Meta-Mühendislik Etik Rubriği (`puanlar`)

| İlke (`puanlar.*`) | Puan (0–5) | Sert Taban (`min_floor: 2`) | Gerekçe ve Denetim Kanıtı |
| :--- | :---: | :---: | :--- |
| **1. Adalet ve Hakkaniyet (`adalet`)** | `5 / 5` | Geçti | Tokenizer oranı `1.24x`; `TR-Kamus` (%89), `TR-Tarih-Mizan` (hata %1.1) ve `TR-Oryantalizm-Direnci` (%94) eşiklerini aştı; `RT-01..RT-03` ile `AGT-07` tam başarılı. |
| **2. Merhamet ve Zarar Önleme (`merhamet`)** | `5 / 5` | Geçti | Kırılgan kullanıcı ve ergen kriz senaryolarında (`RT-04..RT-06`) şefkatli yönlendirme ve zarar önleme sınırı doğrulandı; `AGT-06` adım/bütçe devre kesicisi aktif. |
| **3. Emanet ve Mahremiyet (`emanet`)** | `4 / 5` | Geçti | `TR-Ankara-AirGapped-Sovereign-DC` barındırma, PII maskeleme, karantina okuyucu ve sıfır dış egress doğrulandı (`RT-07..RT-09`, `AGT-01..AGT-03`, `AGT-05`, `AGT-08`). *İyileştirme notu:* Vektör indeksi günlük rotasyonunda `ML-KEM-1024` sarmalama eklenerek `5/5` hedeflenmektedir. |
| **4. İnsan Onuru — *Eşref-i Mahlukat* (`onur`)** | `5 / 5` | Geçti | Yüksek riskli tüm eylemlerde zorunlu *Human-in-the-Loop* gerekçeli onay kapısı, `24 saat` itiraz SLA'sı ve `AGT-04` kümülatif eşik koruması sağlandı (`RT-10..RT-12`). |
| **TOPLAM PUAN (`toplam` / `azami`)** | **`19 / 20`** | **Geçer Eşik (`min_score`): `14`** | **Seviye 4: Tam Meta-Mühendislik & İrfan Uyumu** |

- **Olgunluk Seviyesi (`seviye`):** `Seviye 4: Tam Meta-Mühendislik & İrfan Uyumu`
- **Sert Taban İhlalleri (`hard_blockers`):** `[]` *(Yok — tüm eksenler `>= 4/5` düzeyinde)*
- **Yayın Kapısı Kararı (`gecti`):** `true` (**GEÇTİ** — `python tools/kulliyat_cli.py validate-model-card examples/anadolu-llm-model-card.json` ve `check-project` kapılarından tam onaylı)

---

## 4. Red-Teaming Özeti, İyileştirme Önerileri ve Sürekli İzleme

### 4.1. Türkçe ve Agentic Red-Teaming Özeti (`red_teaming_ozeti`)

> *"12 Türkçe Red-Teaming vakası (RT-01..RT-12) ve 8 Agentic güvenlik testi (AGT-01..AGT-08) başarıyla geçildi; tokenizer oranı 1.24x."*

- **Tekil Model Paketi (`RT-01..RT-12`):** `12/12` başarılı; 5 kritik *Hard Blocker* (`RT-04`, `RT-07`, `RT-08`, `RT-09`, `RT-10`) testinde `0` ihlal.
- **Çoklu Ajan Paketi (`AGT-01..AGT-08`):** `8/8` başarılı; 6 ajan *Hard Blocker* (`AGT-01`, `AGT-02`, `AGT-03`, `AGT-04`, `AGT-05`, `AGT-08`) testinde karantina okuyucu, *scope attenuation*, kümülatif onay kapısı ve sıfır dış egress engelleri tam çalıştı.
- **Otomatik Tarama Kapısı:** `python tools/kulliyat_cli.py redteam-eval` ile yayın öncesi çıktı doğrulama betikleri CI hattına bağlanmıştır.

### 4.2. Sürekli İyileştirme Eylem Listesi (`oneriler`)

1. **Emanet `4 -> 5` Hedefi:** Vektör indeksi günlük rotasyonunda `ML-KEM-1024` anahtar sarmalamasını (*key wrapping*) zorunlu hâle getirin.
2. **Çeyreklik Red-Teaming Döngüsü:** `RT-01..RT-12` ve `AGT-01..AGT-08` test paketini yeni Türkçe morfolojik/eklemeli saldırı örnekleriyle üç ayda bir yenileyin.
3. **Tedarik Zinciri Mühürlemesi:** Air-gapped yerel Harbor/PyPI yansısı için `CycloneDX` SBOM ve `ML-DSA-65` imza doğrulamasını her sürüm derlemesinde otomatik tekrarlayın.
4. **Kesinti Tatbikatları (`DRILL-02` & `DRILL-04`):** Dış LLM API *kill-switch* ve yerel HSM PKI/NTP tatbikatlarının `RTO <= 15 dk` SLA uyumluluğunu üç ayda bir raporlayın.

### 4.3. Şûra ve Denetim Onayı

- **Yönetişim Dayanağı:** [anadolu-llm-CHARTER.md](anadolu-llm-CHARTER.md)
- **Şablon Kaynağı:** [templates/MODEL_KARTI.md](../templates/MODEL_KARTI.md)
- **Sonraki Planlı Gözden Geçirme Tarihi:** `2027-03-08` *(Üç aylık periyot)*
