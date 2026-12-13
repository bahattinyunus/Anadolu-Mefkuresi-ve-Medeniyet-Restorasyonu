# Sovereign Stack Mimari Karar Kaydı (`ADR-{{NO}}`: `{{BASLIK}}`)

> Bu Mimari Karar Kaydı (ADR) şablonu, [Egemenlik Yığını (Sovereign Stack) Mimarisi](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Egemenlik-Yigini-Sovereign-Stack-Mimarisi.md) ve [Çoklu Ajan Sistemleri ve Otonom AI Denetim Protokolü](../05-Uygulama-ve-Meta-Muhendislik-Atolyesi/Coklu-Ajan-Sistemleri-ve-Otonom-AI-Denetim-Protokolu.md) standartlarına göre kritik altyapı, yapay zekâ ve kriptografi kararlarını belgelemek için hazırlanmıştır.

- **ADR Kimliği:** `ADR-XXX`
- **Durum:** `Önerildi` | `İstişarede (Şûra RFC)` | `Kabul Edildi` | `Geçersiz Kılındı`
- **Karar Tarihi:** `YYYY-AA-GG`
- **Karar Sahipleri (*Usta* Kurulu):** `<Sistem Mimarı / Kripto Ekibi / AI Güvenlik Sorumlusu>`
- **İlişkili Belgeler:** [CHARTER.md](CHARTER.md) • [ETIK_DENETIM_KONTROL_LISTESI.md](ETIK_DENETIM_KONTROL_LISTESI.md) • [model-card.schema.json](model-card.schema.json)

---

## 1. Bağlam ve Çözülen Sorun

`<Kararı tetikleyen teknik, operasyonel, mevzuat veya dijital bağımsızlık problemini 3–5 cümlede özetleyin. Mevcut sistemde hangi dış bağımlılık, güvenlik açığı veya ölçekleme darboğazı giderilmektedir?>`

---

## 2. 6 Katmanlı Sovereign Stack Hizalaması (Katman 0 → Katman 5)

Bu mimari kararın Egemenlik Yığını katmanlarına etkisi ve seçilen açık kaynak referans bileşenleri:

| Katman | Karar Kapsamındaki Değişiklik | Açık Kaynak Referans Bileşeni | Egemenlik / Denetim Gerekçesi |
| :--- | :--- | :--- | :--- |
| **Katman 0 — Silikon & Kripto** | `<Yok / Güncelleme>` | `<RISC-V, OpenTitan, SoftHSMv2 / FIPS-140-3 HSM>` | `<Donanım güven kökü ve arka kapısız kripto>` |
| **Katman 1 — Altyapı & Ağ** | `<Yok / Güncelleme>` | `<Sertleştirilmiş Linux LTS, Kubernetes/k3s, Cilium eBPF, Harbor>` | `<Air-gapped küme, Zero-Egress ve dış DNS/NTP bağımsızlığı>` |
| **Katman 2 — Veri & Külliyat** | `<Yok / Güncelleme>` | `<PostgreSQL + pgvector, Ceph/MinIO, OpenBao KMS>` | `<Emanet kasası, yerel saklama ve PII maskeleme>` |
| **Katman 3 — Temel Modeller** | `<Yok / Güncelleme>` | `<Açık ağırlıklı .safetensors, vLLM / llama.cpp>` | `<Kara kutu API yerine yurt içi çıkarım>` |
| **Katman 4 — Meta-Mühendislik** | `<Yok / Güncelleme>` | `<OPA/Kyverno, kulliyat_cli.py, yerel OpenTelemetry>` | `<0–20 rubrik, Approval Gates ve hash-zincirli denetim izi>` |
| **Katman 5 — Kamu & Medeniyet** | `<Yok / Güncelleme>` | `<Kâinat Okulu, belediye/sağlık/CERT uç noktaları>` | `<İnsan onuru, itiraz hakkı ve kesintisiz hizmet>` |

---

## 3. *Kill-Switch* Bağımsızlığı ve Kesinti Dayanıklılık Analizi

1. **Dış Bağımlılık Envanteri:** `<Bu kararla eklenen veya kaldırılan tüm haricî SaaS, CDN, bulut API, kök CA ve paket deposu bağımlılıklarını listeleyin.>`
2. **Otomatik *Fallback* ve Çevrimdışı (*Air-Gapped*) Çalışma:** `<Dış internet veya yabancı LLM/kimlik API'si aniden kesildiğinde sistemin yerel Harbor, OpenBao, Keycloak ve vLLM düğümlerine nasıl geçeceğini açıklayın.>`
3. **Tatbikat Hedefleri (`DRILL-01..DRILL-05`):**
   - **DRILL-01 (Küresel Hat İzolasyonu):** Hedef `RTO <= 5 dk`, `RPO = 0` — Doğrulama yöntemi: `<...>`
   - **DRILL-02 (Dış SaaS & LLM API *Kill-Switch*):** Hedef `RTO <= 15 dk`, `RPO = 0` — Doğrulama yöntemi: `<...>`
   - **DRILL-03 (Tedarik Zinciri & Paket Ambargosu):** Hedef `RTO <= 60 dk` — Doğrulama yöntemi: `<...>`
   - **DRILL-04 (Yabancı CA / Zaman Çöküşü):** Hedef `RTO <= 10 dk` — Doğrulama yöntemi: `<...>`
   - **DRILL-05 (Veri Merkezi Kaybı & LEO Uydu Yedeği):** Hedef `RTO <= 30 dk`, `RPO <= 1 dk` — Doğrulama yöntemi: `<...>`

---

## 4. Tedarik Zinciri Güvenliği: SBOM ve Tekrarlanabilir Derleme

- **SBOM Standardı:** Tüm uygulama, kapsayıcı imajı ve model paketleri için `CycloneDX 1.5+` veya `SPDX 2.3+` formatında makine okunur SBOM üretilecektir: `[ ] Zorunlu`
- **Bağımlılık Sabitleme (*Vendoring & Pinning*):** `<requirements.txt / Cargo.lock / go.sum hash sabitlemesi ve yerel air-gapped Harbor/PyPI yansısı ayrıntıları>`
- **Tekrarlanabilir Derleme (*Reproducible Builds*):** `SOURCE_DATE_EPOCH` sabitlemesi ve ağsız derleme ortamında bit-birebir (*bit-for-bit*) doğrulama protokolü (`SLSA Level 3+`).
- **Kapsayıcı ve Ağırlık Sertleştirme:** `distroless` / `scratch` taban imajı, `readOnlyRootFilesystem: true`, `non-root` kullanıcı, `pickle` yasağı ve yalnızca `.safetensors` ağırlık formatı.
- **Yerel Zafiyet Kapısı:** Air-gapped yerel Trivy / Grype CVE veritabanı ile `CRITICAL/HIGH` açıkların otomatik engellenmesi.

---

## 5. NIST Post-Kuantum Kriptografi (PQC) ve *CBOM* Uyumu

- **Kripto Malzeme Listesi (*CBOM*):** Bu kararda kullanılan TLS, VPN, imza ve depolama algoritmaları envantere işlenmiştir: `<Evet / Faz>`
- **Anahtar Değişimi ve İletim (`FIPS 203`):** İç ve dış mTLS / WireGuard tünellerinde hibrit **`ML-KEM-768` + `X25519`** (uzun ömürlü bekleyen veri sarmalamasında **`ML-KEM-1024` + `AES-256-GCM`**) uygulanacaktır.
- **Dijital İmza ve Kimlik (`FIPS 204` / `FIPS 205`):** Yerel Kök CA, SBOM/artefakt imzalama (`cosign`), *Secure Boot* ve değiştirilemez denetim izi imzalarında **`ML-DSA-65 / ML-DSA-87`** (uzun ömürlü kök arşivlerde **`SLH-DSA`**) kullanılacaktır.
- **Kripto-Çeviklik (*Crypto-Agility*):** Algoritma değişimi uygulama kodu yeniden derlenmeden yapılandırma ve KMS politikası düzeyinde yapılabilecektir.

---

## 6. *Emanet* (PII) ve Mahremiyet Garantileri

- **Veri Sınıflandırması ve Minimizasyon:** `<Yalnızca görev için zorunlu alanlar toplanır; ham TCKN, IBAN, biyometrik ve sağlık kayıtları eğitim/log katmanına alınmaz.>`
- **Deterministik Maskeleme ve *Audit Trail*:** Tüm loglar ve ajan denetim izleri PII-maskeli, `append-only` (`WORM`), `SHA-256` hash-zincirli ve `ML-DSA` imzalıdır.
- **Sıfır Dış Telemetri (*Zero External Telemetry*):** Üçüncü taraf analitik, hata izleme veya dış OCSP/webhook çağrısı kesinlikle yasaktır; tüm gözlemlenebilirlik yerel Prometheus/Loki/Grafana yığınına akar.
- **Vatandaş / Kullanıcı İtiraz ve Silme Hakkı:** `<Açık rıza, saklama süresi ve 24 saat içinde insan incelemesi/itiraz mekanizması>`

---

## 7. Değerlendirilen Alternatifler, Riskler ve Geri Dönüş (*Rollback*) Planı

- **Alternatif A (`<Örn. Dış Yönetilen Bulut Servisi>`):** Neden reddedildi -> `<Kill-switch bağımlılığı, Veri Sömürüsü ve Zero-Egress ihlali.>`
- **Alternatif B (`<Örn. Klasik RSA-2048 Tek İmzalı Mimari>`):** Neden reddedildi -> `<Harvest-now-decrypt-later kuantum riski.>`
- **Geri Dönüş (*Rollback*) Planı:** `<Önceki ML-DSA imzalı kararlı imaja <= 10 dakika içinde tek komutla dönüş adımları ve veritabanı şema uyumluluğu.>`
