# Taşınmaz Hukuku Skill'i

[Av. Ali Güvenç Kiraz](https://x.com/agkiraz)'ın iki kitabının Markdown dönüşümü ve bunlara dayanan **`tasinmaz-hukuku`** yapay zekâ ajan skill'i (Claude Code, Claude Desktop / Claude.ai, Codex, Cursor, Antigravity vb.). Skill, **emlak danışmanlığı (taşınmaz simsarlığı)** ve **6306 sayılı Kanun kapsamında kentsel dönüşüm** sorularını kitaba dayanarak yanıtlar; varsa Legaluga MCP araçlarıyla güncel mevzuat ve içtihattan teyit eder.

> **Kapsam.** Bu depo genel kira hukuku veya Kat Mülkiyeti Kanunu'nun olağan bina yönetimi hükümlerini (aidat, yönetici seçimi, genel kurul) değil; emlak danışmanlığı ile 6306 sayılı Kanun kapsamındaki kentsel dönüşüm süreçlerini kapsar. Kat Mülkiyeti Kanunu yalnızca güçlendirme (m.19/2), arsa payı ve yönetim planı gibi kesişim noktalarında ele alınır.

| Kitap / Kaynak | İçerik | Güncellik / Kontrol |
|---|---|---|
| Yargı Kararları Işığında 50 Soruda Emlak Danışmanlığı | 50 soru, 20 uygulama örneği, TBK m.520-525, Taşınmaz Ticareti Hakkında Yönetmelik tam metni, EİDS (16 soru) | 01.10.2026 tarihli RG 33387 işlenmiş |
| A'dan Z'ye Kentsel Dönüşüm: Pratik Bilgiler | 219 soru, özet kartları ve 12 uygulama vakası | Mevzuat kontrolü: 20.10.2026 |
| Ek mevzuat ve KDB / TKGM doğrulamaları | 6306 Uygulama Yönetmeliği, Planlı Alanlar ve İstanbul İmar Yönetmelikleri konsolide tam metinleri, 2026 formları (Ek-12, Ek-13), KDB belgeleri, 7579 s.K., 6585 m.18 (2027 cezaları), AYM E.2026/22 (3194 m.18/14), Güvenli Ödeme Sistemi, İzmir yapım yardımı (12170), BEP m.5/1 | Teyit: 17.12.2026; Planlı Alanlar 24.12.2026 RG 33470; BEP 25.12.2026 RG 33471; İzmir yardımı 26.12.2026 RG 33472 |

> **Kaynak ve izin.** Kitap metinlerinin telif hakkı eser sahibi **[Av. Ali Güvenç Kiraz](https://x.com/agkiraz)**'a aittir. Her iki kitap da yazar tarafından [herkese açık ve ücretsiz olarak sunulmuş](https://x.com/agkiraz/status/2133445554021503160) olup, yazarın 17.12.2026 tarihli açık izniyle ticari amaç gütmeden, ücretsiz ve kaynak gösterilerek paylaşılmaktadır (ayrıntı için [NOTICE](NOTICE)). Skill yanıtlarında kitaptan uzun alıntı yapılmaz; özetlenir, eser sahibi ve soru numarası kaynak gösterilir.

## Kurulum

### 1. Agent Skills CLI ile (önerilen)

Claude Code, Codex, Cursor, Antigravity gibi Agent Skills uyumlu araçlara tek komutla kurabilirsiniz:

```bash
npx skills add hasanimer/tasinmaz-hukuku-skill
```

### 2. Terminal kullanmadan: Claude.ai / Claude Desktop / ChatGPT / Gemini

- **Claude Desktop / Claude.ai Skills:** Son sürümden [tasinmaz-hukuku.zip](https://github.com/hasanimer/tasinmaz-hukuku-skill/releases/latest/download/tasinmaz-hukuku.zip) paketini indirip Skills ayarlarına doğrudan yükleyebilirsiniz (tüm sürümler için [Releases](https://github.com/hasanimer/tasinmaz-hukuku-skill/releases)).
- **Claude Projects / ChatGPT / Gemini:** Yeni bir proje veya özel asistan oluşturup [`kaynak/50-soruda-emlak-danismanligi.md`](kaynak/50-soruda-emlak-danismanligi.md) ve [`kaynak/adan-zye-kentsel-donusum.md`](kaynak/adan-zye-kentsel-donusum.md) dosyalarını bilgi kaynağı, [`skills/tasinmaz-hukuku/SKILL.md`](skills/tasinmaz-hukuku/SKILL.md) dosyasını çalışma yönergesi olarak ekleyebilirsiniz.
- **Yapay zekâ kullanmadan okuma:** Kitapların özgün PDF'leri ile tek dosya Markdown sürümleri doğrudan [`kaynak/`](kaynak/) klasöründedir; yerel arama betiği (`scripts/ara.py`) ek bağımlılık olmadan yalnızca Python 3 ile çalışır.

### 3. Manuel kurulum (Git)

Depoyu klonlayıp skill dizinini aracınızın beceri klasörüne bağlayın:

```bash
git clone https://github.com/hasanimer/tasinmaz-hukuku-skill.git
cd tasinmaz-hukuku-skill
# Claude Code için:
ln -sfn "$(pwd)/skills/tasinmaz-hukuku" ~/.claude/skills/tasinmaz-hukuku
# Codex / Antigravity / ortak ajan klasörü için:
ln -sfn "$(pwd)/skills/tasinmaz-hukuku" ~/.agents/skills/tasinmaz-hukuku
```

Skill; emlakçı, komisyon, simsarlık, yer gösterme belgesi, kapora, EİDS, Güvenli Ödeme Sistemi, kentsel dönüşüm, riskli yapı, 6306, salt çoğunluk, müteahhit, kat karşılığı, erken tapu devri, kira yardımı gibi konular sorulduğunda kendiliğinden devreye girer.

**Önerilen bağlayıcı ve haricî kaynaklar (isteğe bağlı):**
- **Legaluga MCP** (`https://mcp.legaluga.com/mcp`): Skill yanıtı güncel mevzuat ve içtihattan teyit etmek için bunu çağırır; yüklü değilse de skill tek başına çalışır, yalnızca yanıtı "kitaba göre, teyit edilmedi" diye işaretler. İsteğe bağlı ikinci ve üçüncü kaynak: De Jure AI ve Yargı PRO ([`references/legaluga-araclari.md`](skills/tasinmaz-hukuku/references/legaluga-araclari.md)).
- **Karar Derlemeleri** ([`hasanimer/karar-derlemeleri`](https://github.com/hasanimer/karar-derlemeleri), derleyen: [Av. Hakan Dimdik](https://x.com/hakandimdik)): Kentsel dönüşüm (6306 §7 — 1.909 karar), kat karşılığı inşaat (`arsa-payi` — 7.955 karar), yükleniciden satın alanlar, eser sözleşmesi, kat mülkiyeti, imar planı ve Yapı Kayıt Belgesi derlemeleri `scripts/karar_derlemesi_ara.py` üzerinden doğrudan bağlanır (metinler bu depoda kopyalanmaz; yerel kopya varsa diskten, yoksa GitHub'dan okunur; bkz. [`references/karar-derlemeleri.md`](skills/tasinmaz-hukuku/references/karar-derlemeleri.md)).

## Örnek sorular ve yanıt biçimi

Kurulumdan sonra ajanınıza doğrudan şu tür sorular sorabilirsiniz:

1. **Kentsel dönüşüm (güçlendirme çoğunluğu ve 7579 s.K. tuzağı):**
   > Riskli yapı raporu kesinleşen 8 daireli apartmanda bir kişinin 3 dairesi var. 7579 sayılı Kanun'la oran üçte ikiye indiği için 5 malikin imzasıyla güçlendirme kararı alabilir miyiz?
2. **Emlak danışmanlığı (yer gösterme belgesi ve devreden çıkarma):**
   > Alıcıya yer gösterme belgesi imzalattık, yetkilendirme sözleşmesi sürerken malikle doğrudan anlaşıp tapuda satışı yapmışlar. Komisyon isteyebilir miyiz, üst sınır nedir?
3. **İstanbul imar planı araması (açık İBB arşivi):**
   > İstanbul'da riskli yapılara ilişkin ilave plan notu tadilatlarında son ilanları İBB arşivinden tara.

### Örnek yanıt önizlemesi (1. soru)

> **Kısa cevap:** Hayır; iki ayrı nedenle bu hesapla güçlendirme kararı alınamaz. 7579 sayılı Kanun güçlendirme nisabını değiştirmedi (yalnız KMK m.70 yönetim planı değişikliğini üçte ikiye indirdi); güçlendirme için hâlâ KMK m.19/2 gereği **kat maliklerinin beşte dördünün yazılı rızası** aranır ve birden fazla bağımsız bölümü olan kişi malik sayısında **bir** sayılır.
>
> **Dayanak:**
> - Güçlendirme rızası hesabı: `(Kiraz, Kentsel Dönüşüm, soru 46, s.46)` ve `soru 45`; KMK m.19/2.
> - 7579 sayılı Kanun (RG 22.05.2026) kapsamı: yalnız KMK m.70 değişti, m.19/2 aynı kaldı.
>
> **Ayrım:** Güçlendirmede esas, arsa payının %80'i ya da daire sayısı değil, **malik sayısıdır**. Sekiz daireli yapıda bir kişi 3 daireye sahipse toplam 6 farklı malik vardır; altının beşte dördü 4,8 olduğundan en az **5 farklı malikin** yazılı rızası ve yıkım süresi içinde teknik uygunluk + proje + ruhsat gerekir. Buna karşılık yıkıp yeniden yapma kararında 6306 kapsamında toplam **arsa payının salt çoğunluğu** (%50'den fazlası) uygulanır (`soru 53`, `soru 55`).
>
> **Yapılacaklar:** Tapu kayıtlarından gerçek malik sayısını ve hisseli bölümleri çıkarın; yıkım için verilen süreyi aşmadan teknik güçlendirme raporu, proje ve ruhsat takvimini kurun.
>
> **Güncellik notu:** Kitabın 20.10.2026 kontrol tarihine ve skill'in 09.12.2026 teyidine göre; somut dosyada güncel mevzuat Legaluga MCP ile ayrıca doğrulanabilir.

## Yerleşim

```text
LICENSE                         Kod ve skill altyapısı için MIT Lisansı
NOTICE                          Kitap telif hakları, yazar izni ve kaynak bildirimi
CONTRIBUTING.md                 Katkı ve mevzuat güncelleme rehberi
.github/
  workflows/dogrula.yml         Otomatik doğrulama iş akışı (CI)
  ISSUE_TEMPLATE/               Mevzuat güncellemesi ve hata bildirimi şablonları
kaynak/                         Kitapların aslı (PDF) ve tek dosya Markdown dönüşümü
skills/tasinmaz-hukuku/
  SKILL.md                      Çalışma şekli, konu kümeleri, yanıt biçimi, değişmez kurallar
  scripts/
    ara.py                      Soru arama ve soru metni getirme (yalnız standart kütüphane)
    ibb_plan_ara.py             İBB imar planı arşivinde açık API ile arama (yalnız İstanbul)
    karar_derlemesi_ara.py      hasanimer/karar-derlemeleri (Av. Hakan Dimdik) konu, künye ve karar pasajı arama
  references/
    kentsel/, emlak/            Kitap metni, bölüm bölüm (soru başlıkları ## düzeyinde)
    dizin-kentsel.md, dizin-emlak.md   Soru dizini: ana fikir ve dayanak
    sureler-oranlar.md          Çekirdek tablo + bütün süre, oran, tutar, tarihe duyarlı bilgi
    tuzaklar.md                 Kitapların düzelttiği yaygın yanlışlar
    kontrol-listeleri.md        Sözleşme ve dosya kontrol listeleri
    kararlar.md                 Anılan kararlar, künye doğrulaması, ilke-metin karşılaştırması
    karar-derlemeleri.md        Haricî karar-derlemeleri konu haritası ve atıf/doğrulama kuralları
    mevzuat.md                  Dayanak mevzuat, değişiklik tarihleri, resmî bağlantılar
    legaluga-araclari.md        Hangi ihtiyaç için hangi araç, bilinen boşluklar
    mevzuat/                    6306 Uygulama, Planlı Alanlar ve İstanbul İmar Yönetmelikleri konsolide tam metinleri; Planlı Alanlar 24.12.2026 ek notu; 2026 formları (Ek-12, Ek-13), 7579 s.K., Güvenli Ödeme Sistemi ve İzmir yapım yardımı (12170) notları
    kdb-belgeleri.md            KDB resmî belgeleriyle karşılaştırma (kira yardımı, Yarısı Bizden, faiz desteği, 6/A, 15/A)
    dis-kaynaklar.md            Kitap dışı uygulamacı notları (elle düzenlenir)
araclar/                        Üretim betikleri
  pdf2md.py                     pdftohtml -xml çıktısından bölüm Markdown'ı
  duzelt.py                     Yanlış bölünmüş paragrafları birleştirir
  birlestir.py                  Bölümleri kaynak/*.md tek dosyalarına birleştirir
  basvuru_uret.py               Ajan çıkarımından başvuru dosyalarını üretir
  kdb_uret.py                   KDB belge karşılaştırmalarından references/kdb-belgeleri.md üretir
  yonetmelik2md.py              mevzuat.gov.tr yönetmelik çıktısından Markdown üretir
  cikarim.json, karsilastirma.json, kdb-belgeleri.json, kdb-sss.json   Üretimin girdileri
```

## Skill nasıl çalışır

1. **Olayı konumlar:** kentsel dönüşümde model (riskli yapı, riskli alan, rezerv, 6/A), işlem, işlem tarihi, rapor aşaması, payda; emlakta sözleşme, süre, üstlenilen edim, kronoloji.
2. **Kitapta bulur:** `scripts/ara.py` ile soru arar, tam metni okur, konu kümelerinden komşu soruları ekler.
3. **Hızlı başvuruya bakar:** çekirdek süre/oran tablosu, tuzaklar, kontrol listeleri.
4. **Legaluga ile teyit eder:** kanun maddesi, yönetmelik güncelliği, karar künyesi, süre hesabı; yalnız gerçekten çağırdığı araç için "teyit edildi" yazar.
5. **Yanıtlar:** kısa cevap, kitap/mevzuat/karar atıfları, yapılacaklar, güncellik notu.

Arama betikleri:

```bash
python3 skills/tasinmaz-hukuku/scripts/ara.py "emlakçıya komisyon ödemek zorunda mıyım"
python3 skills/tasinmaz-hukuku/scripts/ara.py --soru K-46 --soru E-12
python3 skills/tasinmaz-hukuku/scripts/ibb_plan_ara.py --metin "riskli yap" --adet 10
python3 skills/tasinmaz-hukuku/scripts/karar_derlemesi_ara.py --derleme arsa-payi --konu "pay satışı"
```

Kimlikler: `K-<n>` kentsel dönüşüm sorusu (1-219; soru numarası kitap sayfasıyla aynıdır), `E-<n>` emlak sorusu (1-50), `E-Ö<n>` uygulama örneği, `E-EİDS-<n>` EİDS eki, `E-Mevzuat-A/B` mevzuat eki.

## Nasıl üretildi ve doğrulandı

- **Dönüşüm:** PDF'ler `pdftohtml -xml` ile konumlu metne çevrildi; başlık, paragraf, bağlantı ve sayfa işaretleri betikle kuruldu. PDF'teki sözcüklerden Markdown'da eksik kalanlar yalnız sayfa üst/alt bilgileri ve "CEVAP" etiketidir. Kentsel dönüşüm kitabındaki görsel özet kartları (metin katmanında olmayanlar) sayfa görüntüsüne bakan ajanlarca `> **Şekil (pdf s.N)**` bloklarına döküldü.
- **Çıkarım:** on bölüm grubu ajanlarca okunup süre, oran, karar, tuzak ve kontrol listesi çıkarıldı; çekirdek tablo elle seçilip bağımsız ajanlarca kaynakla karşılaştırıldı.
- **Karar künyeleri** (numarası verilen 20): Legaluga künye havuzu, De Jure AI, Yargı PRO, Danıştay Karar Arama ve mevzuat.gov.tr'deki yönetmelik notlarıyla sınandı. İki 2026 tarihli Danıştay kararının (8. Daire E. 2024/5003 ve 4. Daire E. 2025/5279) metni hiçbir karar arama kaynağında bulunamadı; yalnız resmî Yönetmelik notlarında künyeleriyle görüldü.
- **İlke-metin karşılaştırması:** 18 kararın metni okunup kitabın ilkesiyle karşılaştırıldı: 9'u örtüşüyor, 9'u kısmen. "Kısmen" olanlarda kitabın ilkesi karar gerekçesinden geniştir; ayrıntı `references/kararlar.md`.
- **Uçtan uca sınama:** üç gerçekçi soruyla (hakem puanları 80, 74, 78) bulgular skill'e işlendi. Düzeltilmiş hâli yeniden sınanmadı.

## Bilinen sınırlar

- **Güvenli Ödeme Sistemi:** Yönetmelik ve TKGM'nin 30.11.2026 yazısı 01.12.2026 başlangıcıyla zorunlu çerçeve kurarken, Ticaret Bakanlığı'nın 30.11.2026 duyurusunda ilk aşamada isteğe bağlı kullanım bildirilmiştir; kapsam dışı satışlar yayımlanmayan bir protokolle belirleniyor. Somut işlemde Web-tapu ekranına bakılmalı ve güncellik `resmi_gazete_ara` ile denetlenmelidir.
- **Yönetmelik metni:** 6306 Uygulama Yönetmeliği, Taşınmaz Ticareti Hakkında Yönetmelik, Planlı Alanlar İmar Yönetmeliği ve İstanbul İmar Yönetmeliği (Bedesten `KKY` türü) için tam metinler skill içinde doğrudan yer alır; güncellik `resmi_gazete_ara` ile denetlenir (17.12.2026; Planlı Alanlar İmar Yönetmeliği 24.12.2026 RG 33470, kademeli yürürlük 1/1/2027, 1/7/2027 ve 1/1/2028; Binalarda Enerji Performansı Yönetmeliği m.5/1 değişikliği 25.12.2026 RG 33471).
- **Kitapta olmayan usul bilgileri** (icra itiraz süresi, arabuluculuk şartı, hakem heyeti sınırı) hafızadan yazılmaz; Legaluga'dan getirilir.
- **Yıla bağlı tutarlar** (kira yardımı, Yarısı Bizden, İzmir yapım yardımı, kredi limiti, yapı yaklaşık maliyeti) her yıl değişir; çekirdek tablodaki tutarlar kitabın kontrol tarihine göredir. İzmir yardımı kitapta yoktur; 12170 sayılı Karar özeti `references/mevzuat/izmir-kentsel-donusum-yardimi.md` içindedir.
- Otomatik üretilen tablolarda örneklem hata oranı yaklaşık %4-5 bulundu ve düzeltildi; taranmayan satırlarda benzer hata kalmış olabilir. **Hukuki görüş değildir;** somut dosyada tapu kaydı, sözleşme ve tebligat tarihleri görülmeden kesin sonuç bildirilmez.

## Yeniden üretim ve katkı

Bölüm dosyaları elle düzeltildiyse ilk adımı atlayın:

```bash
python3 araclar/basvuru_uret.py araclar/cikarim.json
python3 skills/tasinmaz-hukuku/scripts/ara.py --dizin
python3 araclar/birlestir.py
```

`ara.py --dizin` dizin dosyalarını yeniden yazar (bakım komutu). PDF'ten yeniden dönüşüm için `poppler` (`pdftohtml`) gerekir; betiklerin geri kalanı yalnız Python standart kütüphanesini kullanır.

Yeni bir Resmî Gazete değişikliği, güncel tutar ya da hata bildirmek için [Issues](https://github.com/hasanimer/tasinmaz-hukuku-skill/issues) üzerinden ilgili şablonu açabilir, doğrudan katkı kuralları için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bakabilirsiniz.

## Lisans ve kaynak gösterimi

- **Kod, betikler ve skill altyapısı** (`araclar/`, `skills/tasinmaz-hukuku/SKILL.md`, `skills/tasinmaz-hukuku/scripts/`): [MIT Lisansı](LICENSE).
- **Kitap metinleri ve PDF'ler** (`kaynak/`, `skills/tasinmaz-hukuku/references/emlak/`, `skills/tasinmaz-hukuku/references/kentsel/`): Telif hakkı **Av. Ali Güvenç Kiraz**'a aittir ve MIT Lisansı kapsamı dışındadır. Yazarın 17.12.2026 tarihli izniyle ticari amaç gütmeden, ücretsiz ve kaynak gösterilerek paylaşılmaktadır ([NOTICE](NOTICE)).
- **Resmî mevzuat ve kamu belgeleri** (`references/mevzuat/`, `references/kdb-belgeleri.md`): Resmî kaynaklara dayanır; güncel metinler her zaman ilgili resmî yayımlardan doğrulanmalıdır.
- **Bağlı haricî emsal arşivi** ([`hasanimer/karar-derlemeleri`](https://github.com/hasanimer/karar-derlemeleri)): Derleme içeriklerinin hakları **[Av. Hakan Dimdik](https://x.com/hakandimdik)**'e aittir; bu depoda karar metinleri barındırılmaz, yalnız bağlantı ve arama betiği sunulur ([NOTICE](NOTICE)).

Kıymetli eserlerini herkesin erişimine ücretsiz sunduğu ve bu çalışmanın paylaşımına izin verdiği için **[Av. Ali Güvenç Kiraz](https://x.com/agkiraz)**'a; hukuk camiasına açık emsal derlemeleri için **[Av. Hakan Dimdik](https://x.com/hakandimdik)**'e teşekkür ederiz.
