## Değişiklik Özeti
Bu Pull Request ile hangi modüle veya araca ne tür bir katkı yapıldığını kısaca açıklayın.

## Değişiklik Türü
- [ ] Yeni çalışma / monografi
- [ ] Alıntı veya kavram sözlüğü güncellemesi
- [ ] Meta-Mühendislik şablonu / CLI / Web portal iyileştirmesi
- [ ] Yazım veya bağlantı düzeltmesi

## Doğrulama Kontrol Listesi
- [ ] Tüm yeni/düzenlenen dosyalar **UTF-8 (BOM'suz)** olarak kaydedildi.
- [ ] Eklenen tüm alıntılar gerçek ve doğrulanabilir eserlere dayanıyor (uzun düzyazı özetleri `Eserden Öz` olarak işaretlendi).
- [ ] `python tools/kulliyat_cli.py audit` komutu hatasız (`exit code 0`) tamamlandı.
- [ ] `python tools/kulliyat_cli.py export-data` çalıştırılıp `export-data --check` ile portal verisi doğrulandı.
- [ ] `python -m unittest discover -s tests -v` birim testleri eksiksiz geçti.
- [ ] Yeni çalışma eklendiyse ilgili modül `README.md` dosyası ve ana `README.md` güncellendi.
