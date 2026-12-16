# Katkı Günlüğü

| Tarih | Üye | Rol | Yapılan iş | Saat | Commit |
|---|---|---|---|---|---|
|12.12.2026|Şevval BÜYÜK|Rol B|cpu.py iskeleti oluşturdum, R0-RF yazmaçlar, PC/IR yapısı ve 8-bit ikiye tümleyen dönüşüm fonksiyonu ekledim.|2|3bee689|
|12.12.2026|Şevval BÜYÜK|Rol B|cpu.py: _execute metodu ekledim.|4|550caae|
|12.12.2026|Şevval BÜYÜK|Rol B|cpu.py: disassemble metodu ekledim.|1|5548df8|
|12.12.2026|Şevval BÜYÜK|Rol B|cpu.py: _read ve run (getir-coz-yurut dongusu ve 1000 adim siniri) ekledim.|2|51b540b|
|12.12.2026|Şevval BÜYÜK|Rol B|cpu.py dosyasındaki girinti ve yazım hatalarını düzelttim, kodun eksiksiz çalıştığından emin oldum.|-|6757dd0|
|13.12.2026|DEFNE ÖZSOY |Rol A|memory.py: 256 hücrelik bellek sınıfı ekledim|2|881e98d|
|13.12.2026|DEFNE ÖZSOY|Rol A|memory.py: dosya yükleyici ve satır bazlı hata doğrulama ekledim|5|90440b1|
|13.12.2026|DEFNE ÖZSOY|Rol A|memory.py: 1, 2, 3, D, E ve F komutları uyguladım |1|346174e|
|13.12.21026|DEFNE ÖZSOY|Rol A|vole.py: CLI argumanlari, cikti akisi ve FINAL STATE ekledim|6|6c76d8c|
|14.12.2026|Rukiye Nas|Rol C|float8.py:8-bit kayan nokta çözme, normalleştirme/kesme ile kodlama ve opcode 6 toplama mantığı eklendi|3|3e4d58d|
|14.12.2026|DEFNE ÖZSOY |Rol A|tests/test_invalid_lines.txt ekledim; geçersiz onaltılık değer ve eksik iki nokta üst üste içeren yükleyici hata test programı oluşturdum|1|9f16577|
|14.12.2026|DEFNE ÖZSOY |Rol A|tests/test_int_overflow.txt ekledim; 7F+01 ikiye tümleyen toplama taşması ve F komutunun onluk/onaltılık çıktı modlarını test eden program yazdım|1|f3fe4d3|
|14.12.2026 |DEFNE ÖZSOY |Rol A|tests/test_loop_jump.txt ekledim; B008 koşulsuz atlama ile geri sıçrayan sayaç/döngü ve 1000 adım sınırını sınayan test programı hazırladım|1|938d6dc|
|14.12.2026|Şevval BÜYÜK|Rol B|vole.py'deki float8 çağrıları float8.py'deki fonksiyon isimleriyle uyumlu hale getirdim.|1|24eddc5|
|14.12.2026|Şevval BÜYÜK|Rol B|cpu.py'de run_cpu eklendi ve komut bağlantıları düzenlendim.|1|9598db7|
|14.12.2026|Şevval BÜYÜK|Rol B|vole.py'de FINAL STATE durma satırı düzenledim.|-|10885d6|
|14.12.2026|Şevval BÜYÜK|Rol B|memory.py: parse_program_file içinde eksik olan return errors ekledim ve fonksiyon dışındaki fazladan return errors satırı sildim; böylece hatalı satırlarda LOAD ERRORS: çıktısı çalışır hale getirdim.|2|db0d9d2|
|14.12.2026|Şevval BÜYÜK|Rol B|tests/test_zero_add.txt: sıfırla toplama test programı ekledim.|2|6f2716f|
|14.12.2026|Şevval BÜYÜK|Rol B|tests/test_zero_add.expected: test_zero_add.txt için beklenen çıktı dosyası ekledim.|1|27c6834|
|14.12.2026|Şevval BÜYÜK|Rol B|tests/test_halt_immediate.txt: anında durma test programı ekledim.|1|9d4f5e6|
|14.12.2026|Şevval BÜYÜK|Rol B|tests/test_halt_immediate.expected: test_halt_immediate.txt için beklenen çıktı dosyası eklendi.|1|47fc14c|
|14.12.2026|Şevval BÜYÜK|Rol B|python tests/run_tests.py çalıştırılarak tüm testlerin başarılı şekilde geçtiği doğruladım.|4|---|
|14.12.2026|Rukiye Nas|Rol C|tests/run_tests.py: .txt dosyalarını vole.py ile çalıştıran ve .expected çıktıklarında karşılaştıran test koşucusu eklendi|1|bddb90e|
|14.12.2026|Rukiye Nas|Rol C|tests/test_float_trunc.txt:8bit kayan nokta toplama ve kesme test programı eklendi|1|c9ba96e|
|14.12.2026|Rukiye Nas|Rol C|tests/test_float_trunc.expected:kesme testinin elle hesaplanan beklenen OUTPUT ve FINAL STATE çıktısı eklendi|1|89463d9|
|15.12.2026|Rukiye Nas|Rol C|tests/test_float_overflow.txt: 8bit kayan nokta taşma test programı eklendi|1|e4c8af8|
|15.12.2026|Rukiye Nas|Rol C|tests/test_float_overflow.excepted: taşma testinin elle hesaplanan beklenen FLOAT OVERFLOW çıktısı eklendi|1|98031b9|
