# Katkı Rehberi

Bu depo iki kitabın sadık Markdown dönüşümünü ve bunlara dayanan `tasinmaz-hukuku` skill'ini güncel tutmayı amaçlar. Mevzuat değişikliği, güncel tutar, yargı kararı ya da dönüşüm hatası bildirmek için Issue açabilir veya Pull Request gönderebilirsiniz.

## Temel ilkeler

1. **Kitap metnine hukuki yorum ekleme.** `skills/tasinmaz-hukuku/references/emlak/` ve `references/kentsel/` dosyaları Av. Ali Güvenç Kiraz'ın kitaplarının metnidir. Bu dosyalarda yalnızca PDF aslıyla karşılaştırılmış dönüşüm hataları (bozuk paragraf, yanlış okunmuş şekil, eksik sözcük) düzeltilir.
2. **Mevzuat ve tutar güncellemelerini başvuru dosyalarına yaz.** Kitapların kontrol tarihinden sonra çıkan Resmî Gazete değişiklikleri, yeni kira yardımı / kredi tutarları veya içtihat notları kitap metnine değil; ilgili başvuru dosyasına (`araclar/basvuru_uret.py`, `araclar/kdb_uret.py`, `references/mevzuat/`, `references/dis-kaynaklar.md`) ve `skills/tasinmaz-hukuku/SKILL.md` içindeki "Güncellik" bölümüne kaynağı ve tarihiyle eklenir.
3. **Kaynak yoksa iddia yok.** Eklenen her süre, oran, tutar, madde numarası ve karar künyesi resmî bir kaynağa (Resmî Gazete, mevzuat.gov.tr, kdb.gov.tr, karar arama kaydı) veya kitap sorusuna dayanmalıdır.
4. **Kişisel veri paylaşma.** Müvekkil adı, dava dosya numarası, T.C. kimlik no, açık adres, tapu kaydı veya gerçek dosyaya ait ada/parsel bilgisi kesinlikle Issue, PR ya da dosyalara yazılmaz.
5. **Ek Python bağımlılığı ekleme.** Betikler yalnızca Python standart kütüphanesiyle çalışır.

## Elle düzenlenen ve betikle üretilen dosyalar

Bazı dosyalar doğrudan düzenlenirse sonraki üretimde üzerine yazılır. Ayrıntılı tablo [AGENTS.md](AGENTS.md) içindedir:

- **Üretilen başvuru dosyaları** (`sureler-oranlar.md`, `tuzaklar.md`, `kontrol-listeleri.md`, `kararlar.md`, `mevzuat.md`): Değişikliği `araclar/basvuru_uret.py` veya `araclar/cikarim.json` / `araclar/karsilastirma.json` içinde yapıp `python3 araclar/basvuru_uret.py araclar/cikarim.json` çalıştırın.
- **KDB belgeleri** (`references/kdb-belgeleri.md`): Değişikliği `araclar/kdb_uret.py` veya `araclar/kdb-*.json` içinde yapıp `python3 araclar/kdb_uret.py` çalıştırın.
- **Soru dizinleri** (`dizin-kentsel.md`, `dizin-emlak.md`): `python3 skills/tasinmaz-hukuku/scripts/ara.py --dizin` ile üretilir.
- **Tek dosya kitaplar** (`kaynak/*.md`): `python3 araclar/birlestir.py` ile üretilir.

## Pull Request öncesi doğrulama

Değişiklik yaptıktan sonra depo kökünden şu komutların sorunsuz geçtiğini doğrulayın:

```bash
python3 -m py_compile araclar/*.py skills/tasinmaz-hukuku/scripts/*.py
python3 araclar/basvuru_uret.py araclar/cikarim.json
python3 araclar/kdb_uret.py
python3 skills/tasinmaz-hukuku/scripts/ara.py --dizin
python3 araclar/birlestir.py
python3 skills/tasinmaz-hukuku/scripts/ara.py --soru K-46
python3 skills/tasinmaz-hukuku/scripts/ara.py "emlakçıya komisyon ödemek zorunda mıyım"
```

Aynı denetimler her Pull Request'te `.github/workflows/dogrula.yml` ile otomatik olarak çalıştırılır.

## Hızlı bildirim (kod yazmadan)

Pull Request açmak istemiyorsanız [Issues](https://github.com/hasanimer/tasinmaz-hukuku-skill/issues/new/choose) sayfasından:

- **Mevzuat veya tutar güncellemesi** şablonuyla yeni Resmî Gazete değişikliği, KDB duyurusu ya da yeni içtihat bildirebilirsiniz.
- **Hata veya eksik bildirimi** şablonuyla dönüşüm hatası, kırık bağlantı veya yanlış özet satırı bildirebilirsiniz.
