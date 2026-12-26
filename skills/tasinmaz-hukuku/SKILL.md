---
name: tasinmaz-hukuku
description: Türk hukukunda emlak danışmanlığı (taşınmaz simsarlığı) ve kentsel dönüşüm (6306 sayılı Kanun) sorularını Av. Ali Güvenç Kiraz'ın iki kitabına dayanarak ve Legaluga MCP araçlarıyla güncel mevzuat ve içtihattan teyit ederek yanıtlar. Kullanıcı şunlardan birini sorduğunda, bu alanda sözleşme ya da dilekçe incelettiğinde veya hazırlattığında kullan - emlakçı, emlak ofisi, gayrimenkul danışmanı, komisyon, hizmet bedeli, tellaliye, simsarlık, yetkilendirme ve tek yetki sözleşmesi, yer gösterme belgesi, kapora/kaparo iadesi, ilan bilgisinden (m², iskân, otopark) sorumluluk, yetki belgesi, EİDS, Güvenli Ödeme Sistemi; kentsel dönüşüm, riskli yapı/riskli bina raporu ve itiraz, riskli alan, rezerv alan, tahliye ve yıkım, güçlendirme, salt çoğunluk / üçte iki, arsa payı, malik toplantısı, karara katılmayanın payının satışı, müteahhit/yüklenici, kat karşılığı inşaat sözleşmesi, erken tapu devri, teminat, fesih, şerefiye, imar hakkı, harç ve vergi istisnası, kira yardımı, Yarısı Bizden, dönüşüm kredisi.
---

# Taşınmaz Hukuku: Emlak Danışmanlığı ve Kentsel Dönüşüm

Yazarın izniyle ücretsiz paylaşılan iki kaynağa dayanır (ikisi de Av. Ali Güvenç Kiraz):

| Kısaltma | Kitap | İçerik | Kontrol tarihi |
|---|---|---|---|
| **E** | Yargı Kararları Işığında 50 Soruda Emlak Danışmanlığı | 50 soru, 20 uygulama örneği, TBK 520-525, Taşınmaz Ticareti Hakkında Yönetmelik tam metni, EİDS (16 soru) | 01.10.2026 tarihli RG 33387 işlenmiş |
| **K** | A'dan Z'ye Kentsel Dönüşüm: Pratik Bilgiler | 219 soru; özet kartları ve 12 uygulama vakası | 20.10.2026 |

Kitap yolu gösterir; **Legaluga teyit eder**. Kitap metni bir anlık görüntüdür: tutarlar, tarihler ve yönetmelik hükümleri değişir.

## Çalışma şekli

Komutlar skill dizininden çalışır (`cd` ile bu SKILL.md'nin bulunduğu dizine geç).

1. **Olayı konumla.** Yanıttan önce şunları belirle; eksikse ve sonucu değiştiriyorsa kullanıcıya sor, soramıyorsan varsayımını açıkça yaz:
   - *Kentsel dönüşüm:* (a) Taşınmaz hangi modelde: riskli yapı, riskli alan, rezerv yapı alanı, 6/A? (b) Hangi **işlem** soruluyor: tespit, itiraz, tahliye, güçlendirme, yeniden yapım kararı, teklif bildirimi, pay satışı, sözleşme, tapu devri, fesih, destek? (c) İşlemin **tarihi** (kurallar 2016, 2019, 2023, 2024, 2026'da değişti; K-3). (d) Soran kim: çoğunluk maliki, azınlık maliki, müteahhit, kiracı, alıcı, avukat? (e) Rapor aşaması: lisanslı kuruluş raporu mu, Müdürlük uygun görmesi, Ek-6 ilanı/tebliği, tapu şerhi, itiraz ve dava durumu (K-24, K-34). (f) Hangi parsel ve yapı grubu, toplam arsa payı kaç (payda) ve karşı grubun payı kaç (K-54, K-126, K-200).
   - *Emlak danışmanlığı:* (a) Yazılı sözleşme var mı, kim imzaladı, süresi ne? (b) Danışman ne üstlendi: fırsat gösterme mi, aracılık mı? (c) Asıl işlem (satış/kira) kuruldu mu? (d) Danışmanın faaliyeti ile işlem arasında bağ var mı (kronoloji)? (e) Karşı taraf tüketici mi?
2. **Kitapta bul.**
   - `python3 scripts/ara.py "<anahtar sözcükler>"` en ilgili soruları kimlik, dosya ve satırıyla listeler (`--kitap emlak|kentsel` daraltır, `--adet N` sonuç sayısı; varsayılan 10). Doğal dil sorgusu çalışır; sonuç zayıfsa kitabın terimleriyle yeniden ara (müteahhit → yüklenici, komisyon → hizmet bedeli, emlakçı → danışman, aradan çıkarma → devreden çıkarma).
   - Eşleşen soruların **tam metnini** oku: `python3 scripts/ara.py --soru K-46 --soru E-12`.
   - Tek soruyla yetinme. Aşağıdaki **konu kümelerinden** ilgili olanın sorularını ve ilgili vakayı da oku. Göz atmak için `references/dizin-kentsel.md`, `references/dizin-emlak.md` (her sorunun ana fikri ve dayanağı).
3. **Hızlı başvuruya bak.** `references/sureler-oranlar.md` başındaki **çekirdek tablo** (`sed -n 1,65p references/sureler-oranlar.md`); ayrıntı için kimlikle ara (`grep -n "K-65" references/sureler-oranlar.md`). Yaygın yanlışlar: `grep -n "E-10" references/tuzaklar.md`. Kontrol listeleri: `grep -n "^### K-8[0-9]" references/kontrol-listeleri.md` sonra ilgili başlığı oku. Bu üç dosya kitaptan çıkarılmış özettir; çelişki olursa sorunun tam metni esastır.
4. **Legaluga ve emsal derlemeleriyle teyit et.** `references/legaluga-araclari.md` hangi ihtiyaç için hangi aracı kullanacağını ve bilinen boşlukları, `references/karar-derlemeleri.md` ise haricî emsal arşivine (`hasanimer/karar-derlemeleri`, Av. Hakan Dimdik) nasıl başvurulacağını anlatır. Ölçek:
   - *Genel bilgi sorusu:* dayandığın ana kanun maddesini `mevzuat_madde_getir` ile okumak yeter.
   - *Süre, karar künyesi, güncel tutar ya da yönetmelik hükmü içeren yanıt; sözleşme ve dilekçe işi:* tam teyit. Yönetmelik için `resmi_gazete_ara` ile kitaptan sonra değişiklik var mı bak (oturumda bir kez). Atıf yapacağın karar künyesini `references/kararlar.md`'deki doğrulama durumuyla ver; listede yoksa `kunye_dogrula` / `karar_ara`. Kitapta karar yoksa veya kentsel dönüşüm, KKİS, erken tapu devri, yapı kayıt, imar planı ya da KMK kesişiminde ek emsal gerekiyorsa `scripts/karar_derlemesi_ara.py` ile ilgili derlemeyi (`arsa-payi`, `yukleniciden-satin-alan`, `eser`, `kat-mulkiyeti`, `imar-plani`, `imar-para-cezasi` vb.) tara ve bulunan kararları Legaluga (`karar_ara` / `karar_getir`) veya UYAP bağlantısından teyit et; ayrıca gerekirse `semantik_ictihat_ara` kullan (sırayla, anonim anlatımla). Son günü `sure_hesapla` ile hesapla.
   - *Kitapta olmayan usul bilgisi* (icra itiraz süresi, arabuluculuk şartı, hakem heyeti sınırı, zamanaşımı gibi): hafızadan yazma; Legaluga'dan getir ya da "kitapta yok, teyit edilmedi" de.
   - Legaluga araçları yüklü değilse bunu söyle, kitaptaki resmî bağlantıyı ver ve yanıtı "kitaba göre, teyit edilmedi" diye işaretle. `karar-derlemeleri` pasajlarını kullanırken derleyen **Av. Hakan Dimdik**, derleme adı ve GitHub bağlantısını kaynak göster; tam metin doğrulanmadıysa "seçme alıntı, tam metin teyit edilmedi" notu düş.
5. **Yanıtı yaz** (aşağıdaki biçim).

## Konu kümeleri (birlikte okunacak sorular)

| Konu | Sorular |
|---|---|
| Hangi model, hangi kural, tarihçe | K-1 - K-12 (K-3: yıl yıl değişiklikler), K-13 - K-23 (alan uygulamaları, 6/A) |
| Riskli yapı tespiti, tebliğ, itiraz, dava | K-24 - K-38; dava ve süre K-181 - K-185; vaka K-196, K-207 |
| Tahliye, yıkım, güçlendirme | K-39 - K-50; vaka K-199, K-207 |
| Karar, çoğunluk, toplantı, vekâlet | K-51 - K-61; vaka K-197, K-198 |
| Azınlık, teklif bildirimi, pay satışı, rayiç, iptal | K-62 - K-75, K-186; K-20, K-22; süreç K-213 |
| Müteahhit seçimi ve sözleşme içeriği | K-76 - K-86, K-116 - K-118, K-217; konkordato, iflas ve ölüm hükümleri için kitap dışı `references/dis-kaynaklar.md` |
| Erken tapu devri, İstanbul/Ankara modeli | K-87 - K-98, K-107, K-108, K-110 (başta %50 devir ve özel fesih çoğunluğu), K-122 (6/10 haciz koruması) |
| 16.05.2025 İBK ve üçüncü kişinin iyi niyeti | K-99 - K-109; vaka K-204 |
| İşin durması, fesih, tasfiye | K-107 - K-113, K-193; vaka K-203 |
| Satış izni, teminat, sigorta, ipotek | K-10, K-86, K-114, K-115 |
| Tapu, şerh, haciz, parsel, tevhit | K-119 - K-129 |
| Arsa payı, paylaşım, şerefiye | K-130 - K-138, K-188 - K-192 |
| İmar hakkı, ruhsat, Yapı Kayıt Belgesi | K-139 - K-149 |
| Vergi, harç, ücret istisnaları | K-150 - K-165 |
| Kira yardımı, Yarısı Bizden, kredi | K-166 - K-177; başvuru belgeleri ve ödeme koşulları `references/kdb-belgeleri.md`. İzmir yapım yardımı kitapta yoktur: `references/mevzuat/izmir-kentsel-donusum-yardimi.md` |
| Uygulama vakaları (12) | K-196 - K-207 |
| Süreç yönetimi, hata listeleri, avukatın kontrolü | K-208 - K-219 |
| Danışmanın statüsü, sözleşme türleri | E-1 - E-12 |
| Komisyon: hak kazanma, devreden çıkarma, üst sınır, cezai şart | E-13 - E-22, E-38, E-39, E-42, E-46, E-47, E-48; Yön. m.19, m.20 |
| Danışmanın sorumluluğu, ilan bilgisi, araştırma yükü | E-23 - E-32, E-44, E-45; örnekler E-Ö1 - E-Ö18 |
| Kapora, para tahsili, temsil, sahte belge | E-33 - E-37 |
| Zamanaşımı, KVKK, ispat, başvuru yolları | E-40, E-41, E-47 - E-49; E-Ö20 |
| EİDS ve Güvenli Ödeme Sistemi | E-43, E-50, E-EİDS-1 - 16 |

Çok aşamalı sorularda ("ne olacak, hangi süreler işleyecek") her takvimi ayrı anlat: tahliye/yıkım takvimi, karar ve teklif takvimi, pay satışı takvimi birbirinden bağımsız işler (K-213, K-67).

## Yanıt biçimi

- **Teyit beyanı yalnız gerçekten çağırdığın araç için yazılır.** Bu oturumda çağırmadıysan "kitaba ve skill'in 17.12.2026 teyidine (Planlı Alanlar İmar Yönetmeliği için 24.12.2026; Binalarda Enerji Performansı Yönetmeliği m.5/1 için 25.12.2026; İzmir yapım yardımı için 26.12.2026) göre, bu oturumda ayrıca teyit edilmedi" yaz. Madde numarası, Resmî Gazete sayısı, karar künyesi ve tarihi yalnız kitapta (soru numarasıyla) ya da araç çıktısında gördüysen yaz; görmediğin ayrıntı ekleme (ör. kitapta olmayan madde numarası, kayıt tarihi).

- **Kısa cevap** önce: bir iki cümle, koşuluyla birlikte ("evet, şu şartla"). Olgular eksikse olasılık yönü bildirme; iki yönlü koşullu cevap ver.
- **Dayanak**: kural başına kaynak. Kitap atfı `(Kiraz, Kentsel Dönüşüm, soru 46, s.46)` ya da `(Kiraz, Emlak Danışmanlığı, soru 10, s.14)`; sonraki geçişlerde "soru 46". `K-46`, `E-10` gibi kimlikler iç kullanımdır, kullanıcıya dönük metne yazma. Mevzuat atfı `6306 s.K. m.6/1`; karar atfı tam künye + doğrulama durumu. Yalnız okuduğun ve kullandığın soruya atıf yap.
- **Ayrım**: kitabın üslubu ayrım yapmaktır ("X, Y anlamına gelmez"). Kullanıcının sorusundaki örtük yanlış varsayımı açıkça düzelt (tuzaklar).
- **Yapılacaklar**: belge, süre, başvuru yeri; sıralı ve somut.
- **Güncellik notu**: tarihe bağlı her bilgi için "kitabın kontrol tarihi itibarıyla" ya da "Legaluga ile GG.AA.YYYY'de teyit edildi".
- Kitaptan uzun alıntı yapma; kendi cümlenle özetle ve soru numarasına atıf ver. Kitap telif korumasındadır: bir yanıtta kısa, tırnaklı tek alıntıyı geçme; soru metnini toplu aktarma.

## Değişmez kurallar

- **Sayıyı kitaptan al, uydurma.** Çoğunluk, süre, oran, tutar hatırladığın gibi değil, çekirdek tabloda ve ilgili soruda yazdığı gibidir. Kitapta süre yazmıyorsa "kanuni süre yoktur" deme; "kitapta belirtilmemiş" de ve Legaluga'dan ara.
- **Çoğunluk türlerini karıştırma.** Maliklerce yürütülen uygulamada yeniden yapım kararı: toplam **arsa payının** yarısından fazlası; tam %50 yetmez; kişi ya da daire sayısı değil (K-53, K-54, K-197). Güçlendirme: KMK 19/2, kat **maliklerinin** beşte dördünün yazılı rızası (K-45, K-46). Olağan kat malikleri kurulu oyu ayrı rejimdir (K-52, K-55). 7579 sayılı Kanun yalnız KMK m.70'teki yönetim planı değişikliği çoğunluğunu üçte ikiye indirdi; güçlendirmedeki beşte dört aynen duruyor. Riskli alan, rezerv alan ve 6/A'da idarenin rolü ve azınlık payının akıbeti farklıdır (K-17 - K-23).
- **İşlem tarihine göre kural.** Eski tarihli işlemi bugünün kuralıyla, bugünkü işlemi eski kuralla değerlendirme (üçte iki → salt çoğunluk: 09.11.2023; %10 → %6 teminat: 13.12.2024; Ek-12 toplantı çağrısı: 04.02.2026).
- **Komisyon formülü.** Geçerli (yazılı) sözleşme + faaliyet + asıl işlemin kurulması + nedensellik (E-13). Yer gösterme belgesi tek başına yetmez; ama "yalnız gösterildi, hiç ücret doğmaz" da denemez (E-9, E-10). Devreden çıkarma sorusunda E-16, E-17, E-47 ile Yön. m.19 ve m.20/5-6-8'i birlikte oku; toplam üst sınır satışta KDV hariç %4, kirada bir aylık kiradır ve tek bedel alınır. Belge, sözleşme ve kronoloji görülmeden "büyük olasılıkla" gibi olasılık dili kullanma; koşullu cevap ver (belge X ise risk yüksek, Y ise zayıf) ve hangi olgunun sonucu değiştireceğini söyle. "İş sahibi" yetkilendirme sözleşmesini yapan kişidir (Yön. m.4/1-e), çoğu kez malik; alıcıyla imzalanan yer gösterme belgesi ayrı bir ilişkidir. Aşırı bedelin özel hukuktaki sonucunu (geçersizlik, indirim) kitaptan çıkarma: Yönetmelik üst sınır koyar, TBK m.525 hâkimce indirim verir. İcra takibi gelmişse önce ödeme emri tebliğ tarihini ve takip türünü sor; itiraz süresi kitapta yok, Legaluga'dan getir. Dikkat: kitabın nedensellik vurgusu yazarın çerçevesidir; anılan Yargıtay kararlarının bir kısmı (3. HD 2026/1503, 13. HD 2014/14668) imzalı yazılı belgeyi yeterli sayıp nedenselliği ayrıca aramamıştır. Kararı ilkeye dayanak göstermeden önce `references/kararlar.md`'deki "Fark" satırlarını oku ve alıcıya "belgeyi imzaladıysanız risk yüksektir" yönünü de söyle.
- **Görev ve süre ayrımı.** Riskli yapı tespiti, tahliye-yıkım ve pay satışı idari işlemdir: idari yargı, tebliğ sayılan günden itibaren otuz gün (6306 m.6/9). Riskli alan kararında süre Resmî Gazete yayımından başlar (K-182). Bu otuz gün **yalnız** idari işlemler içindir: müteahhide karşı fesih, alacak ve özel hukuk sebebine dayalı tapu iptal-tescil davaları adli yargıdadır ve kendi süre kurallarına tabidir (K-181). Komisyon uyuşmazlığında tüketici/ticari ayrımı ve başvuru yolu için E-49.
- **%6 teminat malikin güvencesi değildir.** İdareye verilir; malik lehine banka teminatı, ipotek, şerh sözleşmede ayrıca kurulur ve birbirinin yerine geçmez (K-86, K-104, K-115).
- **Teknik ve mali konuda kesin konuşma.** Yapının güçlendirilebilirliği, emsal/kat hakkı, değerleme, vergi istisnasının somut işleme uygulanması uzman ve idare işidir; kitabın çerçevesini ver, kesin sonuç vaat etme.
- **Hukuki görüş değildir.** Somut dosyada tapu kaydı, sözleşme metni ve tebligat tarihleri görülmeden kesin sonuç bildirme; hangi belgenin sonucu değiştireceğini söyle.

## Güncellik (17.12.2026 itibarıyla; Planlı Alanlar İmar Yönetmeliği 24.12.2026; BEP m.5/1 25.12.2026; İzmir yapım yardımı 26.12.2026)

- 6306 sayılı Kanun, KMK (634), TBK (6098 m.520-525), 6306 Uygulama Yönetmeliği (son değişiklik 04.02.2026 RG 33158), Taşınmaz Ticareti Hakkında Yönetmelik (son değişiklik 01.10.2026 RG 33387) ve İstanbul İmar Yönetmeliği (son değişiklik 07.12.2018 RG 30618) **17.12.2026**'da Resmî Gazete'den teyit edildi.
- **Planlı Alanlar İmar Yönetmeliği:** 24.12.2026 tarihli ve 33470 sayılı Resmî Gazete değişikliği işlendi (Legaluga `resmi_gazete_ara` / `resmi_gazete_getir`, 24.12.2026). Kademeli yürürlük: yayımı tarihinde m.4 tanımları, m.5/35, m.28/8, m.57/7-b, m.58/1, m.59/1 ve m.59/4-c, m.65/7 ibaresi, geçici m.3/10 mülga; **1/1/2027** m.57/2-b ve m.64/1 ibaresi; **1/7/2027** EK-9 ve EK-10; **1/1/2028** m.57/31 mesleki sorumluluk sigortası ve EK-1 FORM-1. İleri tarihli hükümler yürürlükteki metni silmeden durur (`references/mevzuat/planli-alanlar-imar-yonetmeligi.md`, ekler için `references/mevzuat/planli-alanlar-imar-yonetmeligi-ekleri.md`).
- **Binalarda Enerji Performansı Yönetmeliği m.5/1** (RG 25.12.2026, sayı 33471; Legaluga `resmi_gazete_getir`, 26.12.2026): esaslı tadilatta NSEB hükümleri ilk yapı ruhsatı tarihindeki metne, diğer hususlar tadilat veya yeniden yapı ruhsatı tarihindeki metne tabidir; enerji verimliliği bakımından esaslı tadilat yoksa yeniden yapı ruhsatında ilk ruhsat tarihindeki hükümler uygulanır. Planlı Alanlar m.4/1-eeeee yeniden ruhsat, m.57/2-b BEP belgeleri (1/1/2027) ve m.58/1 esaslı tamir ve tadil ile birlikte oku.
- **İzmir kentsel dönüşüm yapım yardımı** (Karar Sayısı: 12170; RG 26.12.2026, sayı 33472): yalnız İzmir ili; tutarlar Yarısı Bizden ile benzer görünse de İstanbul kampanyasından ayrıdır. Bir buçuk kat, 1/1/2026 ruhsat eşiği, 24 ay geri ödemesiz dönem, 31/12/2027 onay tarihi: `references/mevzuat/izmir-kentsel-donusum-yardimi.md`.
- **6585 m.18 — 2027 idari para cezaları:** RG 16.12.2026 (sayı 33462, yürürlük 01.01.2027, %27,83 YDO) ile Taşınmaz Ticareti Yönetmeliği ihlallerine uygulanan m.18/1-(i) cezası **36.584 – 1.097.573 TL**, denetimi engelleme/belge vermeme m.18/1-(j) **182.927 – 914.644 TL** oldu (`references/sureler-oranlar.md`, `references/mevzuat.md`).
- **AYM E. 2026/22, K. 2026/179 (RG 17.12.2026-33463):** 3194 s. İmar Kanunu m.18/14'teki hisseli arsalarda *"...veya fiilî kullanım esasına göre..."* müstakil hâle getirme ibaresi iptal edildi (yürürlük: **17.09.2027**). Ayrıca **AYM E. 2026/23, K. 2026/162 (RG 06.11.2026-33422)** ile TMK m.734/2 (önalım davasında rayiç bedel) ve geçici m.1/2 iptal edildi (yürürlük: **06.08.2027**; 6306 m.6/5-b Başkanlık ön alım hakkından ayrıdır).
- **Güvenli Ödeme Sistemi** (E-43): Yönetmelik Geçici m.1/10 ve TKGM'nin 30.11.2026 yazısı 01.12.2026 başlangıcıyla zorunlu çerçeve kurarken, Ticaret Bakanlığı'nın 30.11.2026 duyurusunda ilk aşamada **isteğe bağlı** kullanım bildirilmiştir (`references/mevzuat/guvenli-odeme-sistemi.md`). TAKBİS'te "Güvenli Ödeme" işareti çıkmayan satışlarda tapu kontrolü yapılmaz ve kapsam dışı satışlar Resmî Gazete'de yayımlanmayan protokolle belirlenir; somut işlemde Web-tapu başvuru ekranına bakılır ve yeni değişiklik için `resmi_gazete_ara` (`ifade: "Taşınmaz Ticareti"`) ile denetlenir.
- Yıla bağlı tutarlar (kira yardımı 2026 tutarları, Yarısı Bizden destekleri ve 31.12.2027 tarihi, İzmir yapım yardımı tutarları ve 31.12.2027 onay tarihi, 3 milyon TL'ye kadar kredi, yapı yaklaşık maliyeti, 6502 THH 2027 parasal sınırı) her yıl değişir: çekirdek tabloya ve `sureler-oranlar.md`'deki "Tarihe duyarlı bilgiler" tablolarına bak, Başkanlık (kdb.gov.tr) ve Resmî Gazete'den teyit et.

## Referans haritası

| Dosya | Ne zaman |
|---|---|
| `references/dizin-kentsel.md`, `references/dizin-emlak.md` | Soru listesi, ana fikir ve dayanak; hangi soruyu okuyacağını seçmek için |
| `references/kentsel/NN-*.md` (14 bölüm), `references/emlak/NN-*.md` (11 bölüm) | Kitap metni. Dosyalar uzundur; `ara.py --soru` ile yalnız gereken soruyu oku. Görsel kartlar `> **Şekil (pdf s.N)**` bloklarındadır |
| `references/emlak/10-x-mevzuat.md` | TBK 520-525 ve Taşınmaz Ticareti Hakkında Yönetmelik tam metni (yaklaşık 530 satır). Tamamını okuma: `grep -n "MADDE 20 " -A12 references/emlak/10-x-mevzuat.md` |
| `references/mevzuat/6306-uygulama-yonetmeligi.md` | 6306 Uygulama Yönetmeliği'nin resmî konsolide metni (mevzuat.gov.tr, 24.09.2026; 04.02.2026 değişikliği ve Danıştay iptal/yürütmeyi durdurma notları dahil). Maddeyi `grep -n -A20 "^### MADDE 15/A"` ile oku. Legaluga bu yönetmeliğin maddesini getiremiyor; kitabın Yönetmelik atıflarını buradan doğrula. Formlar (Ek-1 - Ek-13) metinde yok |
| `references/emlak/11-xi-elektronik-ilan-dogrulama-sistemi-eids.md` | EİDS: kim ilan verebilir, yetkilendirme, iptal, resmî kaynak listesi |
| `references/sureler-oranlar.md` | Çekirdek tablo; süreler, çoğunluklar, oranlar, tutarlar, tarihe duyarlı bilgiler (soru kimliğiyle) |
| `references/tuzaklar.md` | Kitabın düzelttiği yaygın yanlışlar (bölüm bölüm) |
| `references/kontrol-listeleri.md` | Sözleşmede bulunması gerekenler, dosya denetimi, başvuru belgeleri (`### <kimlik>: başlık`) |
| `references/kararlar.md` | Kitaplarda anılan kararlar ve Legaluga künye doğrulama sonucu |
| `references/karar-derlemeleri.md` | Haricî emsal arşivi (`hasanimer/karar-derlemeleri`, Av. Hakan Dimdik) konu haritası ve `scripts/karar_derlemesi_ara.py` kullanım + atıf kuralları (6306 §7 1.909 karar, KKİS, yükleniciden satın alan, eser, KMK, imar) |
| `references/mevzuat.md` | Dayanak mevzuat, değişiklik tarihleri, resmî bağlantılar, Legaluga erişimi |
| `references/legaluga-araclari.md` | Araç seçimi, yönetmelik boşluğu, künye sonucunun okunması, kitapta olmayan usul süreleri |
| `references/mevzuat/planli-alanlar-imar-yonetmeligi.md` | Planlı Alanlar İmar Yönetmeliği tam metni (mevzuat.gov.tr konsolide 25.11.2026 + 24.12.2026 RG 33470). Kademeli yürürlüğe dikkat et: 1/1/2027, 1/7/2027, 1/1/2028. Maddeyi `grep -n -A20 "^### MADDE 54$"` veya `"^### GEÇİCİ MADDE 3$"` ile oku (K-141, tevhit m.7, tanımlar m.4, ruhsat m.54-57). Uyarı: m.57/2-b ve m.64/1 yürürlükteki metin ile 1/1/2027 sürümünü art arda tutar; alıntıdan önce dipnot (10)/(12) ve `[Not: ...]` satırlarını kontrol et |
| `references/mevzuat/planli-alanlar-imar-yonetmeligi-ekleri.md` | 24.12.2026 değişikliğiyle gelen EK-1 FORM-1, EK-9 ve EK-10: yürürlük tarihleri, okunabilen form dökümü, okunamayan küçük punto. Resmî ek PDF: https://www.resmigazete.gov.tr/eskiler/2026/12/20261224-2-1.pdf |
| `references/mevzuat/istanbul-imar-yonetmeligi.md` | İstanbul İmar Yönetmeliği özeti (m.57, geçici m.3/2) ve İBB askıdaki planlar + `scripts/ibb_plan_ara.py` rehberi. Tam metin: `references/mevzuat/istanbul-imar-yonetmeligi-metin.md` (`grep -n -A20 "^### MADDE 57$"`) |
| `references/mevzuat/7579-sayili-kanun.md` | 7579 sayılı torba kanun (RG 22.05.2026): KMK m.70 yönetim planı çoğunluğu beşte dörtten üçte ikiye (güçlendirmedeki m.19/2 beşte dört **değişmedi**), deprem bölgesi hibe ve kredilerinin haczedilemezliği, sahte müteahhitlik belgesi ve beton cezaları, zemin etüt kuruluşları |
| `references/mevzuat/guvenli-odeme-sistemi.md` | TKGM'nin 30.11.2026 tarihli Güvenli Ödeme Sistemi yazısının özeti: 01.12.2026'dan itibaren zorunluluk, Web-tapu başvurusu, havuz hesabı, bloke, yevmiyeyle aktarım, iptalde iade |
| `references/mevzuat/izmir-kentsel-donusum-yardimi.md` | 12170 sayılı Cumhurbaşkanı Kararı (RG 26.12.2026-33472): yalnız İzmir ili yapım yardımı; hibe/kredi/tahliye tutarları, bir buçuk kat, ödeme taksitleri, 24 ay geri ödemesiz dönem, ipotek, 31/12/2027. İstanbul Yarısı Bizden'den ayrıdır |
| `references/mevzuat/6306-yonetmelik-ekleri.md` | 2026 formları: Ek-12 toplantı bildirim formu, Ek-12 ilan tutanağı, toplantı bilgilendirme notu, Ek-13 yeniden satış bildirim formu. Toplantı çağrısı ya da pay satışı hazırlarken ve satışa itiraz sorulduğunda oku (payı satılan malik idareye itiraz edemez, satıştan sonra 30 gün içinde dava açar) |
| `references/kdb-belgeleri.md` | Kentsel Dönüşüm Başkanlığı resmî belgeleri (kira yardımı kılavuzu, Yarısı Bizden, faiz desteği, 6/A, 15/A, deprem bölgesi mahsuplaşma) ile karşılaştırma: kitapta olmayan başvuru belgeleri, ödeme koşulları, kredi limitleri. Kira yardımı, destek ve kredi sorularında oku |
| `references/dis-kaynaklar.md` | Kitap dışı uygulamacı notları: konkordato, iflas ve müteahhit ölümü için önerilen sözleşme hükümleri; Güvenli Ödeme Sistemi'nin 01.12.2026 sonrası protokol durumu. Kitap değildir, kaynağını ayrıca belirt |

Kimlikler: `K-<n>` kentsel dönüşüm sorusu (1-219; soru numarası = kitap sayfası), `E-<n>` emlak sorusu (1-50), `E-Ö<n>` emlak uygulama örneği (1-20), `E-EİDS-<n>` EİDS eki (1-16), `E-Mevzuat-A/B` mevzuat eki (`--soru` kısaltılmış basar).

## Kapsam dışı

Genel kira hukuku (tahliye, kira tespiti), kamulaştırma, tapu iptal ve tescilin genel hükümleri, imar para cezaları, 6306 dışındaki dönüşüm rejimleri, kooperatif ve konut satışında tüketici hukuku, icra ve usul süreleri bu skill'in kaynaklarında yalnız değinildiği kadar vardır. Bu konularda Legaluga araçlarıyla doğrudan araştır (`arastirma_rehberi`), kitabı dayanak gösterme.
