[← Ana Sayfa](../README.md) | [Modül 5 Dizini](README.md)

# Egemenlik Yığını (Sovereign Stack) Mimarisi

![Egemenlik Yığını Mimarisi](../assets/sovereign-stack-banner.jpg)

> *"Sahipsiz olan memleketin batması haktır; / Sen sahip olursan bu vatan batmayacaktır."* — Mehmet Akif Ersoy (*Safahat*)  
> **Eserden Öz (*Omurgasızlaştırılmış Türklük* — Şaban Teoman Duralı):** Tarihî ve kurumsal omurgasını kaybeden bir toplum, dış güçlerin teknolojik ve iktisadî altyapısı üzerinde yalnızca kiracı olarak yaşar; kendi bağımsız iradesini kuramaz.

> [!NOTE]
> **Odak ve Anahtar Kavramlar:** `6 Katmanlı Egemenlik Yığını` • `Açık Kaynak Referans Yığını` • `Air-Gapped Egemen Bulut` • `SBOM ve Tekrarlanabilir Derleme` • `NIST ML-KEM / ML-DSA PQC Göçü` • `Yaptırım ve Kesinti Tatbikatları`

[Dijital Çağda Kızılelma ve Akıncı Ruhu](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Dijital-Cagda-Kizilelma-ve-AkInci-Ruhu.md) ve [Kemal Tahir: Kerim Devlet](../02-Anadolu-Sentezi-ve-Restorasyon/Kemal-Tahir-Kerim-Devlet-ve-Yerlilik.md) çalışmalarında vurguladığımız dijital bağımsızlık ilkesinin somut sistem mühendisliği karşılığı **Egemenlik Yığını (Sovereign Stack)** mimarisidir. Amaç dünyadan tecrit olmak değil; kritik anlarda hiçbir dış gücün tek tuşla kapatamayacağı (*no kill-switch*), veriyi sömüremeyeceği ve hukuku baypas edemeyeceği katmanlı, açık standartlı ve çevrimdışı dayanıklı bir altyapı kurmaktır.

---

## 1. Altı Katmanlı Egemenlik Yığını (Katman 0 → Katman 5)

```mermaid
flowchart BT
    L0["Katman 0: Donanım ve Kriptografi (RISC-V, Yerli ASIC, HSM, QKD)"] --> L1["Katman 1: Egemen Altyapı ve Ağ (Kerim Devlet Bulutu, LEO Uydu, Siber Kalkan)"]
    L1 --> L2["Katman 2: Veri Egemenliği ve Külliyat (Açık Türkçe Veri Setleri, Mahremiyet Kasası)"]
    L2 --> L3["Katman 3: Açık Kaynak Yerli Temel Modeller (Denetlenebilir LLM ve Çok Modlu Çekirdek)"]
    L3 --> L4["Katman 4: Meta-Mühendislik Etik ve Denetim (Rubrik, Red-Teaming, Human-in-the-Loop)"]
    L4 --> L5["Katman 5: Stratejik Uygulamalar (Eğitim/Kâinat Okulu, Sağlık, Hukuk, Savunma, Uzay)"]
```

| Katman | Teknik Bileşenler | Hedeflenen Bağımsızlık |
| :--- | :--- | :--- |
| **Katman 0 — Silikon & Kripto** | RISC-V açık işlemci çekirdeği, yerli ASIC/FPGA doğrulama, Donanım Güvenlik Modülü (HSM), Post-Kuantum kriptografi (QKD) | Donanım arka kapılarından ve şifreleme kırılmalarından bağımsızlık |
| **Katman 1 — Altyapı & İletişim** | Yurt içi veri merkezleri, egemen bulut orkestrasyonu, LEO uydu haberleşme ağları, Zero-Trust siber savunma | Dış bulut kesintilerine ve *kill-switch* yaptırımlarına karşı süreklilik |
| **Katman 2 — Veri & Külliyat** | Temizlenmiş Türkçe ve İslam medeniyeti veri ambarları, sentetik olmayan birincil kaynak depoları, KVKK+ *Emanet* kasası | Veri sömürüsüne ve yabancı dil tekellerine karşı bilgi egemenliği |
| **Katman 3 — Temel Modeller** | Açık ağırlıklı (open-weight) ve Türkçe optimize edilmiş temel dil/görüntü modelleri, yerel çıkarım motorları | Kara kutu API bağımlılığını ortadan kaldırma |
| **Katman 4 — Meta-Mühendislik** | [Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md), açıklanabilirlik katmanı, zorunlu insan onayı | *Algoritmik oryantalizm* ve sorumluluk devri riskini sıfırlama |
| **Katman 5 — Kamu & Medeniyet** | Kâinat Okulu öğrenme ağları, adalet/sağlık asistanları, otonom savunma ve İslam dünyası ortak Ar-Ge ağları | Teknolojinin insan onuruna ve *Hâdimü'l-Haremeyn* ahlakına hizmeti |

---

## 2. Katman Katman Açık Kaynak Referans Yığını (Reference Stack)

Kurumların dış kapalı ekosistemlere mahkûm olmadan doğrudan devreye alabileceği **denetlenebilir açık kaynak referans yığını** aşağıdadır:

| Yığın Katmanı | Sovereign Stack Eşlemesi | Açık Kaynak Referans Bileşenleri | Egemenlik ve Denetim Gerekçesi |
| :--- | :--- | :--- | :--- |
| **1. RISC-V / Donanım & Firmware** | Katman 0 | RISC-V ISA (RV64GC/RVV), OpenTitan (açık silikon güven kökü), Coreboot / LinuxBoot, Verilator + SymbiYosys FPGA doğrulama | Kapalı ME/PSP yönetim motorlarını devreden çıkarma ve donanım arka kapılarını RTL düzeyinde denetleme |
| **2. Çekirdek / İşletim Sistemi (OS)** | Katman 0–1 | Sertleştirilmiş Linux LTS çekirdeği, Debian / Pardus / AlmaLinux minimal imajları, SELinux / AppArmor, eBPF (Falco / Tetragon) | Tekrarlanabilir çekirdek derlemesi, dış telemetrisiz sistem ve çekirdek içi davranış gözlemi |
| **3. Kapsayıcı & Orkestrasyon** | Katman 1 | `containerd` / Podman (rootless), Kubernetes (`k8s` / `k3s`), Cilium (eBPF ağ politikası), Ceph / Longhorn, Harbor (yerel OCI kayıt defteri) | Hiçbir dış imaj deposuna (Docker Hub vb.) bağlanmadan kapalı küme ölçekleme ve ağ segmentasyonu |
| **4. PQC Şifreleme & Kimlik** | Katman 0–1 | OpenQuantumSafe (`liboqs` + `oqs-provider`), OpenSSL 3.x, WireGuard + hibrit PQ tünel, SoftHSMv2 / FIPS-140-3 HSM, HashiCorp Vault / OpenBao, Keycloak | *Harvest now, decrypt later* tehdidine karşı ML-KEM/ML-DSA desteği ve egemen yerel CA/PKI |
| **5. Egemen Veri & RAG Altyapısı** | Katman 2–3 | PostgreSQL + `pgvector`, Qdrant / Milvus, MinIO / Ceph S3, Apache Tika, `vLLM` / `llama.cpp` / TGI yerel çıkarım sunucuları | Vatandaş ve kurum verisinin dış API'lere akmadan yerel GPU kümelerinde kaynak doğrulamalı işlenmesi |
| **6. Uygulama, Politika & Denetim** | Katman 4–5 | OPA / Kyverno politika kapısı, OpenTelemetry (yalnızca yerel Prometheus/Loki/Grafana), `MODEL_KARTI.md` / `model-card.yaml` doğrulayıcıları, `kulliyat_cli.py` | Sıfır dış telemetri, zorunlu insan onayı izleri ve [Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) uyumu |

---

## 3. Çevrimdışı (Air-Gapped) Egemen Bulut Mimarisi

Kritik kamu, sağlık, enerji, finans ([Medeniyet İktisadı ve Dijital Vakıf](../03-Gelecek-Projeksiyonu-ve-Teknoloji/Medeniyet-Iktisadi-Dijital-Vakif-ve-Adil-Finans.md)) ve savunma sistemleri, dış internet bağlantısı tamamen kesildiğinde dahi **sıfır dış bağımlılıkla** çalışacak biçimde *air-gapped* bölgelere ayrılmalıdır.

```mermaid
flowchart TB
    EXT["Dış Dünya ve Açık Kaynak Kaynakları (Güvensiz Bölge)"] -->|"Tek Yönlü Tarama ve Veri Diyotu (Data Diode)"| STG["1. Karantina ve Doğrulama Bölgesi (SBOM, ClamAV/Trivy, Hash Kontrolü)"]
    STG -->|"Kriptografik İmza (ML-DSA / Cosign)"| MIR["2. Yerel Yapay Kaynak Yansısı (Harbor OCI, PyPI, APT, CVE DB, Model Ağırlıkları)"]
    subgraph SOV["Air-Gapped Egemen Çekirdek Bölge (Sıfır Dış Egress)"]
        direction TB
        KMS["Yerel Kök CA, HSM ve OpenBao KMS (PQC Anahtarlar)"]
        ORC["Egemen Orkestrasyon (Kubernetes + Cilium Zero-Trust)"]
        DAT["Katman 2 Emanet Kasası (PostgreSQL + pgvector + Ceph)"]
        INF["Katman 3 Yerel Çıkarım Kümesi (vLLM / Açık Ağırlıklı LLM)"]
        AUD["Katman 4 Politika ve Denetim (OPA Kapısı + Yerel OpenTelemetry)"]
        MIR --> ORC
        KMS --> ORC
        ORC --> DAT
        ORC --> INF
        ORC --> AUD
    end
    SOV -->|"Doğrulanmış İç Fiber / LEO Uydu Omurgası"| USR["Katman 5 Kamu ve Fikir Halkası Uç Noktaları (Hekim, Muallim, Şehir Şûrası)"]
```

### Air-Gapped Bölge Tasarım Kuralları

1. **Sıfır Dış Çıkış (*Zero-Egress Default*):** Egemen çekirdek bölgeden dış internete doğrudan TCP/UDP/DNS çıkışı güvenlik duvarı ve eBPF politikalarıyla tamamen kapatılır; yerel kök DNS ve yerel NTP (GPS/atomik saat referanslı) kullanılır.
2. **Karantina ve Veri Diyotu Aktarımı:** Dış dünyadan alınacak her OS yaması, Python/Rust/Go paketi, CVE veritabanı veya açık ağırlıklı model kontrol noktası önce karantina bölgesinde SHA-256 doğrulamasından, SBOM ayrıştırmasından ve zararlı yazılım taramasından geçirilir; ardından tek yönlü fiziksel veya mantıksal veri diyotu üzerinden yerel Harbor/APT/PyPI yansısına alınır.
3. **Yerel PKI ve Sertifika Sürekliliği:** Hiçbir iç servis Let's Encrypt veya dış OCSP/CRL sunucularına bağımlı olamaz; tüm mTLS sertifikaları iç HSM destekli yerel CA tarafından basılır.
4. **Çift Aktif Yurt İçi Yedeklilik:** Birincil ve ikincil egemen veri merkezleri dış internet omurgasından bağımsız ulusal fiber veya acil durum LEO uydu/radyo linkleri üzerinden eşzamanlı çoğaltma (*active-active / synchronous replication*) yapar.

---

## 4. SBOM ve Tekrarlanabilir Derleme (Reproducible Builds) Kontrol Listesi

Tedarik zinciri saldırılarını (gizli bağımlılık zehirlenmesi, derleyici arka kapıları) önlemek için yazılım ve yapay zekâ paketleri şu denetim listesinden geçmeden egemen ortama alınmaz:

* [ ] **Makine Okunur SBOM Üretimi:** Her uygulama, kapsayıcı imajı ve model paketi için `CycloneDX 1.5+` veya `SPDX 2.3+` formatında eksiksiz Yazılım Malzeme Listesi (SBOM) üretildi mi?
* [ ] **Bağımlılık Sabitleme (*Pinning & Vendoring*):** Tüm paketler (`requirements.txt` hash'leri, `Cargo.lock`, `package-lock.json`, `go.sum`) kriptografik özetleriyle kilitlendi ve kaynak kodları yerel yansıda (*vendored*) arşivlendi mi?
* [ ] **Çevrimdışı ve Tekrarlanabilir Derleme:** Derleme ortamı (`SOURCE_DATE_EPOCH`, Nix/Guix veya sızdırmaz konteyner derleyicisi) ağ erişimi kapalıyken iki farklı makinede **bit-birebir (bit-for-bit)** aynı ikili çıktıyı veriyor mu?
* [ ] **Kriptografik İmza ve Köken Kanıtı (SLSA):** Her derleme artefaktı yerel PKI/Sigstore (`cosign`) ve ML-DSA imzasıyla mühürlenip SLSA Level 3+ köken belgesi (*provenance*) oluşturuldu mu?
* [ ] **Kapsayıcı Sertleştirme:** Üretim imajlarında kabuk (`bash/sh`), paket yöneticisi ve `root` yetkisi kaldırıldı mı (`distroless` / `scratch` / `readOnlyRootFilesystem: true`)?
* [ ] **Ağırlık ve Veri Kümesi Bütünlüğü:** Açık kaynak LLM ağırlıkları (`.safetensors`, `pickle` yasaklı) ve eğitim külliyatı SHA-256 + imza doğrulamasından geçti mi?
* [ ] **Yerel CVE Kapısı:** Air-gapped içindeki yerel Trivy / Grype veritabanı haftalık çevrimdışı güncellenip kritik (`CRITICAL/HIGH`) açıklar yayın öncesi otomatik engelleniyor mu?

---

## 5. NIST ML-KEM / ML-DSA Post-Kuantum Kriptografi (PQC) Göç Yol Haritası

*"Bugün topla, yarın kuantumla çöz" (Harvest Now, Decrypt Later)* tehdidine karşı NIST tarafından 2024'te standartlaştırılan **FIPS 203 (ML-KEM)**, **FIPS 204 (ML-DSA)** ve **FIPS 205 (SLH-DSA)** algoritmalarına kademeli ve *crypto-agile* (kripto-çevik) geçiş planı:

```mermaid
flowchart LR
    P0["Faz 0: Kripto Envanter ve CBOM (0-3 Ay)"] --> P1["Faz 1: Hibrit TLS ve VPN Tüneli (3-9 Ay)"]
    P1 --> P2["Faz 2: Kod İmzalama ve İç PKI ML-DSA (9-18 Ay)"]
    P2 --> P3["Faz 3: Uzun Ömürlü Arşiv ve HSM Yenileme (18-30 Ay)"]
    P3 --> P4["Faz 4: Saf PQC Uyum ve Sürekli Kripto-Çeviklik (30+ Ay)"]
```

| Geçiş Fazı | Hedeflenen NIST Standardı | Kapsam ve Teknik Uygulama | Başarı / Kabul Kriteri |
| :--- | :--- | :--- | :--- |
| **Faz 0: Envanter & CBOM** | Kripto Malzeme Listesi (*CBOM*) | Tüm servislerdeki TLS sertifikaları, SSH/VPN anahtarları, veritabanı şifreleme ve HSM algoritmalarının çıkarılması | Kritik sistemlerin `%100`'ünde algoritma ve anahtar ömrü envanteri tamamlandı |
| **Faz 1: Hibrit İletim Koruması** | **FIPS 203 (`ML-KEM-768`)** + `X25519` | Dış/iç ağ geçitlerinde, WireGuard/IPsec tünellerinde ve mTLS bağlantılarında klasik+PQC hibrit anahtar değişimi | Klasik güvenliğin altına düşmeden `ML-KEM-768` hibrit el sıkışma gecikmesi `< 5 ms` ek yükte doğrulandı |
| **Faz 2: İmza ve Kimlik Altyapısı** | **FIPS 204 (`ML-DSA-65 / 87`)** & **FIPS 205 (`SLH-DSA`)** | Yerel Kök CA, yazılım/SBOM imzalama, firmware (*Secure Boot*) doğrulaması ve JWT/OIDC imzaları | Tüm CI/CD artefaktları ve çekirdek güncellemeleri `ML-DSA` ile çift imzalı doğrulanıyor |
| **Faz 3: Bekleyen Veri & HSM** | `ML-KEM-1024` + `AES-256-GCM` | Nüfus, sağlık, yargı ve stratejik Ar-Ge arşivlerinin PQC anahtar sarmalama (*key wrapping*) ile yeniden şifrelenmesi | Uzun ömürlü (`>15 yıl` gizlilik gerektiren) tüm veri depoları yeni nesil PQC HSM'lere taşındı |
| **Faz 4: Saf PQC & Çeviklik** | Tam Kripto-Çeviklik (*Crypto-Agility*) | Eski RSA-2048 / ECC anahtarlarının kullanımdan kaldırılması, algoritma değişiminin yapılandırma düzeyine indirilmesi | Tek bir yeniden derleme gerektirmeden yapılandırma ile algoritma değişimi tatbikatı geçti |

---

## 6. Tehdit Modeli ve Mimari Savunma Matrisi

Bir sistem yalnızca olağan günlerde çalışıyorsa egemen değildir; kriz, ambargo veya siber saldırı anında da ayakta kalabiliyorsa egemendir.

| Tehdit Vektörü | Somut Risk Senaryosu | Sovereign Stack Karşı Tedbiri |
| :--- | :--- | :--- |
| **Lisans / API Kill-Switch** | Jeopolitik kriz anında yabancı bulut, GPU API veya yazılım lisansının uzaktan kapatılması | Kritik sistemlerde açık kaynak yığın + yurt içi GPU kümeleri ve çevrimdışı (air-gapped) çalışabilme |
| **Veri Sömürüsü ve Sızıntı** | Kamu ve vatandaş verilerinin yabancı model eğitimine sessizce akması | Katman 2 *Emanet* izolasyonu, sıfır dış telemetri, yerel çıkarım (*on-prem / sovereign cloud*) |
| **Algoritmik Oryantalizm** | Yabancı temel modellerin tarih, inanç ve hukuk sorularında tek merkezli çarpıtma üretmesi | Yerli külliyatla ince ayar (fine-tuning) ve şeffaf RAG kaynak doğrulama |
| **Donanım Arka Kapısı** | İthal ağ ekipmanı veya çiplerde tespit edilemeyen gömülü dinleme/bozma devreleri | RISC-V açık donanım tasarımı, yerel doğrulama laboratuvarları ve uçtan uca millî kripto |
| **Kuantum Kırma Tehdidi** | Bugün toplanan şifreli verilerin yarının kuantum bilgisayarlarıyla çözülmesi (*harvest now, decrypt later*) | Katman 0'da şimdiden `ML-KEM` / `ML-DSA` (PQC) ve Kuantum Anahtar Dağıtımı (QKD) geçişi |

---

## 7. Yaptırım ve Bağlantı Kesintisi Dayanıklılık Tatbikatları (Resilience Drills)

Egemenlik iddiası kâğıt üzerinde değil, düzenli **kaos mühendisliği ve kesinti tatbikatlarıyla** kanıtlanır. Her egemen altyapı ekibi yılda en az iki kez şu beş tatbikatı canlı test ortamında yürütmelidir:

| Tatbikat Kodu | Senaryo ve Kriz Tetikleyicisi | Uygulama Adımları | Hedef RTO / RPO | Başarı (Geçme) Kriteri |
| :--- | :--- | :--- | :--- | :--- |
| **DRILL-01: Küresel Hat İzolasyonu** | Uluslararası denizaltı/kara fiber hatlarının kesilmesi veya BGP yaptırımı | Tüm dış internet çıkışı (egress/ingress) fiziksel veya BGP politikasıyla 24 saat kapatılır | `RTO <= 5 dk`, `RPO = 0` | Yurt içi e-sağlık, eğitim ve belediye servisleri yerel DNS/NTP ile `%100` kesintisiz çalışır |
| **DRILL-02: Dış SaaS & LLM API Kill-Switch** | Yabancı bulut, kimlik sağlayıcı veya ticari LLM API anahtarlarının aniden iptali | Dış API uç noktaları güvenlik duvarında `DROP` edilir; yerel `vLLM` / Keycloak yedeği tetiklenir | `RTO <= 15 dk`, `RPO = 0` | Uygulamalar otomatik olarak Katman 3 açık ağırlıklı yerel modele geçer; tek hata kodu `5xx` dönmez |
| **DRILL-03: Tedarik Zinciri & Paket Ambargosu** | GitHub, Docker Hub, PyPI ve npm erişiminin durdurulması | Sıfırdan yama ve acil güvenlik derlemesi yalnızca air-gapped yerel Harbor/PyPI yansısından başlatılır | `RTO <= 60 dk` | Yeni kapsayıcı imajı dış ağa tek paket atmadan SBOM + ML-DSA imzasıyla üretilip dağıtılır |
| **DRILL-04: Yabancı CA / Zaman Çöküşü** | Dış kök sertifika otoritesi iptali veya küresel NTP manipülasyonu | Dış OCSP/CRL ve public NTP sunucuları engellenir; iç HSM CA ve GPS tabanlı saat devreye alınır | `RTO <= 10 dk` | Servisler arası mTLS el sıkışmaları ve denetim günlük zaman damgaları kesintisiz doğrulanır |
| **DRILL-05: Veri Merkezi Kaybı & Uydu Yedeği** | Birincil bölgede enerji/fiber arızası ve yedek bölgeye geçiş | Birincil veri merkezi izole edilir; trafik ulusal yedek omurga ve LEO uydu/radyo linkine yönlendirilir | `RTO <= 30 dk`, `RPO <= 1 dk` | Vatandaş verisi *Emanet* bütünlüğü korunarak ikincil merkezden hizmet vermeye devam eder |

---

## 8. "Kerim Devlet Bulutu" İlkeleri

Kemal Tahir'in *Devlet Ana* eserindeki koruyucu ve adil *Kerim Devlet* anlayışı, siber altyapıya şu dört ilkeyle yansır:
1. **Vatandaş Verisi Devlete Emanettir:** Devlet kurumu veriyi ticarîleştiremez, keyfî gözetim aracına çeviremez.
2. **Açık Standart ve Denetlenebilirlik:** Kamu için yazılan kritik yazılımların güvenlik ve algoritma katmanları bağımsız yerli *Şûra* heyetlerince denetlenebilir olmalıdır.
3. **Çevrimdışı Dayanıklılık:** Elektrik veya uluslararası internet hatları kesilse bile ülke içi fiber ve uydu omurgasıyla hayati hizmetler kesintisiz sürmelidir.
4. **Kardeş Coğrafyalarla Paylaşım (2040–2060):** Kurulan egemen bulut ve siber kalkan standartları, *İttihad-ı İslâm* vizyonunun Anadolu/İslambol merkezli **Mavi Zırh** (Kafkasya, Kırım, İdil-Ural, Türkistan, Doğu Türkistan) ve **Yeşil Ruh** (Balkanlar/Rumeli, Mağrip–Sahel–Doğu Afrika, Orta Doğu–Horasan, Pakistan–Bengal ve Nusantarya) coğrafyasıyla ortak protokoller hâlinde paylaşılmalıdır.

---

## 9. Kurumsal Geçiş Kontrol Listesi

* [ ] Kritik kurum içi uygulamalarda dış kapalı-API bağımlılıkları envanterlendi mi?
* [ ] Tüm hassas veriler dış telemetrisi kapalı, şifreli yerel/egemen ortamlarda mı tutuluyor?
* [ ] Yapay zekâ bileşenleri için açık ağırlıklı (open-weight) alternatifler ve air-gapped dağıtım planı hazır mı?
* [ ] Tüm yayınlanan paketler için makine okunur SBOM (`CycloneDX`/`SPDX`) ve tekrarlanabilir derleme doğrulaması yapılıyor mu?
* [ ] Kriptografik altyapı için NIST `ML-KEM` / `ML-DSA` Post-Kuantum (PQC) geçiş yol haritası ve CBOM çıkarıldı mı?
* [ ] Yılda en az iki kez `DRILL-01..DRILL-05` kesinti dayanıklılık tatbikatları uygulanıp raporlanıyor mu?
* [ ] Kullanıcı/vatandaş karar süreçlerinde itiraz ve insan incelemesi kanalı açık mı?

---

## 10. Canlıya Alım (Go-Live) Kontrol Listesi ve DRILL Senaryo Özet Tablosu

Egemenlik Yığını üzerinde geliştirilen bir kamu hizmeti, kurumsal yapay zekâ platformu veya kritik veri deposu üretim ortamına alınmadan önce yalnızca fonksiyonel testlerden değil, **bağımsızlık, kriptografik bütünlük ve kesinti dayanıklılığı** kapılarından da geçmek zorundadır. Canlıya alım onayı; Sistem Mühendisliği, Bilgi Güvenliği/Kripto ekibi ve [AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) denetçilerinin ortak imzasıyla verilir.

### 10.1. Aşamalı Canlıya Alım (Go-Live) Kontrol Listesi

**Aşama A — T-7 Gün: Yapılandırma, SBOM ve Kripto Dondurma**
* [ ] Tüm üretim kapsayıcı imajları ve model ağırlıkları (`.safetensors`) için `CycloneDX`/`SPDX` SBOM üretildi ve yerel Harbor yansısında `ML-DSA` + `cosign` ile imzalandı.
* [ ] `Zero-Egress` ağ politikaları (Cilium / eBPF) test kümesinde doğrulandı; dış DNS, dış NTP ve dış telemetri uç noktalarına giden tek bir paket (`0 egress leak`) kalmadı.
* [ ] İç HSM destekli yerel PKI üzerinden tüm servisler için mTLS sertifikaları ve `ML-KEM-768` hibrit TLS yapılandırması basıldı; otomatik sertifika yenileme döngüsü sınandı.
* [ ] Kişisel veri taşıyan tüm Katman 2 depoları için *Emanet* şifrelemesi (`AES-256-GCM`), erişim rol matrisi ve değiştirilemez denetim izi (*append-only audit log*) doğrulandı.

**Aşama B — T-24 Saat: Çevrimdışı Hazırlık ve Geri Dönüş (Rollback) Provası**
* [ ] Yurt içi birincil ve ikincil veri merkezleri arasındaki eşzamanlı çoğaltma (*synchronous replication*) gecikmesi ve veri tutarlılığı doğrulandı.
* [ ] Önceki kararlı sürüme **10 dakikanın altında** tek komutla geri dönüş (*rollback*) provası başarıyla tamamlandı; veritabanı şema göçlerinin geriye uyumlu olduğu onaylandı.
* [ ] Yerel Prometheus/Loki/Grafana alarmları ve nöbetçi ekip eskalasyon zinciri dış SaaS bildirim aracına bağımlı olmadan test edildi.

**Aşama C — T-0 / T+72 Saat: Kademeli Trafik Devri ve Gözlem**
* [ ] Trafik önce `%5` → `%25` → `%100` kademeli (*canary*) geçişle açıldı; `5xx` hata oranı `< %0.1` ve `p99` gecikme SLA sınırı içinde kaldı.
* [ ] İlk 72 saatlik gözlem penceresinde yerel çıkarım (`vLLM`) GPU bellek kararlılığı, OPA politika kapısı ret günlükleri ve insan onayı (*Human-in-the-Loop*) kuyruk süreleri raporlanarak canlıya alım dosyası kapatıldı.

### 10.2. DRILL Senaryo Özet ve Operasyonel Sorumluluk Tablosu

Bölüm 7'de tanımlanan beş dayanıklılık tatbikatının yıllık operasyonel takvimi, sorumlu rolleri, otomatik yedekleme (*fallback*) mekanizmaları ve denetim kanıtları aşağıdaki özet matriste toplanmıştır:

| Tatbikat | Odak Riski | Sıklık | Birincil Sorumlu Rol | Otomatik Fallback Mekanizması | Zorunlu Denetim Kanıtı |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **DRILL-01** | Küresel fiber / BGP izolasyonu | Yılda 2 kez | Ağ & Egemen Bulut Ekibi | Yerel kök DNS + ulusal IXP yönlendirme | 24 saatlik sıfır dış egress eBPF raporu ve `%100` iç erişim kaydı |
| **DRILL-02** | Dış SaaS & LLM API *kill-switch* | Çeyreklik | AI Platform & SRE Ekibi | Yerel `vLLM` kümesi + yerel Keycloak OIDC | API kesinti anında `0` adet `5xx` yanıtı ve `<= 15 dk` geçiş izi |
| **DRILL-03** | GitHub / PyPI / Docker ambargosu | Yılda 2 kez | DevSecOps & Derleme Ekibi | Air-gapped Harbor / APT / PyPI yansısı | Çevrimdışı tekrarlanabilir derleme hash eşleşmesi + SBOM imzası |
| **DRILL-04** | Dış CA iptali & NTP sapması | Yılda 2 kez | Kripto & PKI Mühendisliği | İç HSM Kök CA + GPS/atomik yerel NTP | Kesintisiz mTLS el sıkışma metriği ve zaman damgası doğrulaması |
| **DRILL-05** | Birincil veri merkezi kaybı | Yılda 1 kez | Altyapı & İş Sürekliliği | İkincil yurt içi merkez + LEO uydu linki | `RTO <= 30 dk`, `RPO <= 1 dk` ve sıfır veri kaybı tutanağı |

Her tatbikat sonrasında 5 iş günü içinde **"Kusursuz Olmayan Noktalar ve İyileştirme Kaydı" (Blameless Post-Mortem)** çıkarılır; belirlenen açıklar kapatılmadan bir sonraki büyük sürümün canlıya alım onayı verilmez.

---

## 💡 Uygulama Görevi

Çalıştığınız veya tasarladığınız bir yazılım projesinin bağımlılık haritasını ve CBOM özetini çıkarın; **dış internet, ticari LLM API ve yabancı paket depoları 24 saat kapatıldığında (`DRILL-01` + `DRILL-02` + `DRILL-03`) sistemin hangi katmanda durduğunu** test ederek bir "Sovereign Stack Geçiş ve Dayanıklılık Notu" hazırlayın.

---

[← Önceki: AI Hizalama ve Etik Denetim Çerçevesi](AI-Hizalama-ve-Etik-Denetim-Cercevesi.md) | [Modül 5 Dizini](README.md) | [Ana Sayfa](../README.md) | [Sonraki: Seminer ve Fikir Halkası El Kitabı →](Seminer-ve-Fikir-Halkasi-El-Kitabi.md)
