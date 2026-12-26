#!/usr/bin/env python3
"""Ajan çıkarımından (cikarim.json) skill başvuru dosyalarını üretir:
sureler-oranlar.md, tuzaklar.md, kontrol-listeleri.md, kararlar.md, mevzuat.md
Kullanım: basvuru_uret.py <cikarim.json>"""
import json, os, re, sys, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(KOK, 'skills', 'tasinmaz-hukuku')
REF = os.path.join(SK, 'references')
sys.path.insert(0, os.path.join(SK, 'scripts'))
import ara  # noqa: E402

d = json.load(open(sys.argv[1], encoding='utf-8'))
SORU = {q['id']: q for q in ara.sorular() if q['id']}

def anahtar(s):
    kitap = s.split('-')[0]
    alt = 0
    if 'Ö' in s: alt = 1
    if 'Mevzuat' in s: alt = 2
    if 'EİDS' in s: alt = 3
    m = re.search(r'(\d+)', s.split('-', 1)[1]) if '-' in s else None
    return (kitap, alt, int(m.group(1)) if m else 0)

def hucre(s):
    return re.sub(r'\s+', ' ', str(s)).replace('|', '/').strip()

def topla(alan):
    rows = [r for g in d['groups'] for r in g['ex'][alan]]
    rows.sort(key=lambda r: anahtar(r['soru']))
    return rows

def tekil(rows, *alanlar):
    seen, out = set(), []
    for r in rows:
        k = (r['soru'],) + tuple(re.sub(r'\W+', '', r[a].lower())[:28] for a in alanlar)
        if k in seen:
            continue
        seen.add(k); out.append(r)
    return out

def bolum(soru):
    q = SORU.get(soru)
    if q:
        return q['bolum']
    if soru.startswith('E-Mevzuat'):
        return 'X. MEVZUAT (TBK 520-525 ve Taşınmaz Ticareti Hakkında Yönetmelik)'
    if soru.startswith('E-EİDS'):
        return 'XI. ELEKTRONİK İLAN DOĞRULAMA SİSTEMİ (EİDS)'
    return 'Diğer'

KITAP = {'K': "Kentsel dönüşüm (A'dan Z'ye Kentsel Dönüşüm)", 'E': 'Emlak danışmanlığı (50 Soruda Emlak Danışmanlığı)'}
UST = ('Bu dosya iki kitabın metninden çıkarılmış özettir. '
       'Her satır bir soruya dayanır; kullanmadan önce sorunun tam metnini oku (`python3 scripts/ara.py --soru <kimlik>`) '
       've tarihe/tutara bağlı bilgiyi Legaluga ile teyit et (`references/legaluga-araclari.md`).')

# ------------------------------------------------------------------ süreler ve oranlar
CEKIRDEK = '''## Çekirdek tablo (önce buraya bak)

### Kentsel dönüşüm (6306)

| Konu | Kural | Kaynak |
|---|---|---|
| Riskli yapı tespiti için çoğunluk | Aranmaz; maliklerden biri veya kanuni temsilcisi yaptırabilir | K-2, K-24, K-28; 6306 m.3 |
| Tespitin bildirimi | Yapıya asma + e-Devlet + muhtarlıkta 15 gün ilan; **ilanın son günü tebliğ tarihi** | K-24, K-34 |
| Teknik itiraz | 15 gün; muhtarlık ilanının son gününden itibaren, Müdürlüğe/İdareye dilekçeyle | K-35 |
| İdari dava | 30 gün; tebliğden (özel bildirim usulünde tebliğ sayılan günden) itibaren (6306 m.6/9). Riskli alan kararında süre Resmî Gazete yayımından başlar. Dava açmak yürütmeyi kendiliğinden durdurmaz. Bu süre yalnız idari işlemler içindir; müteahhide karşı sözleşme davaları buna tabi değildir. Pay satışı, rayiç bedel ve çoğunluk kararı için hangi işleme karşı hangi sürede dava açılacağı kitapta ayrıca verilmemiştir: kitapta görmeden 30 günü bu işlemlere uygulama, Legaluga ile teyit et | K-38, K-62, K-71, K-182, K-183, K-207 |
| Tahliye ve yıkım süresi | Ek-7/A tutanağı (15 gün ilan); süre 90 günü geçemez; idarenin yazısındaki somut süre esas. Süre yapıya ilişkindir: tespit kesinleşmişse (itiraz süresi geçti ya da reddedildi) bütün malikler için işler; yalnız geçerli yürütmeyi durdurma kararı etkiler. Masraf tebligattan itibaren 1 ay içinde ödenir, ödenmezse 6183 sayılı Kanunla takip | K-39, K-40, K-41 |
| Elektrik/su/doğalgaz kesintisi | Otomatik kesinti hükmünün (Yön. m.8/3-c) yürütmesi Danıştay 4. Dairece 12.02.2026'da durduruldu | K-40, K-42 |
| Güçlendirme | Yıkım için verilen süre içinde: teknik uygunluk + KMK 19/2 kararı + proje + ruhsat | K-44, K-45 |
| Güçlendirme rızası | **Kat maliklerinin** beşte dördünün yazılı rızası (arsa payının %80'i değil; çok daireli kişi tek malik sayılır, hisseli bölüm tek temsilciyle). Mahkeme güçlendirmenin zorunlu olduğunu tespit ederse rıza aranmaz; kat mülkiyeti/irtifakı yoksa KMK 19/2 doğrudan uygulanmaz | K-45, K-46, K-47 |
| Yeniden yapım (uygulama) kararı | **Toplam arsa payının yarısından fazlası**; tam %50 yetmez; kişi/daire sayısı değil. Toplantı da toplam hisselerin salt çoğunluğuyla yapılır, gelenlerin kendi içindeki çoğunluk yetmez (K-56, K-66). Karşı grubun payı da hesaplanır: baş sayısıyla çoğunlukta ama payda yarıyı geçemeyen grup azınlıktır, kalan pay yarıyı aşıyorsa karşı grup kendi kararını alabilir (K-8, K-197). Hesap hangi parsel ve hangi yapıların maliklerine göre yapılıyorsa o payda esas alınır (K-54, K-126, K-200). 09.11.2023 öncesi en az üçte iki | K-8, K-53, K-54, K-56, K-197 |
| Toplantı çağrısı (riskli yapı parseli) | 04.02.2026'dan beri bütün malikler Ek-12 ile çağrılır: muhtarlıkta (bina yıkılmamışsa kapı/panoda) 15 gün ilan veya noter | K-11, K-56 |
| Karara katılmayana teklif | Tapuya e-tebligat adresi bildirilmişse elektronik tebligat; **yoksa** noter veya muhtarlıkta 15 gün ilan (riskli yapı Ek-8; riskli alan/rezerv Ek-10). Bina kapısı/pano seçeneği bu bildirimde yoktur (o yalnız Ek-12 toplantı çağrısındadır) | K-62, K-63, K-64 |
| Elektronik tebligat | Adrese ulaştığı günü izleyen 5. günün sonunda yapılmış sayılır | K-12, K-63 |
| Teklifi kabul süresi | 15 gün; bildirimin yapıldığı/yapılmış sayıldığı tarihten (ilan 15 + kabul 15; e-tebligat 5 + 15). Toplantıya gelmeyen malik de bu sürede kabul ederse payı satılmaz | K-63, K-65 |
| Pay satışı | Başvuru Müdürlüğe (yetki devri varsa İdareye), SPK yetkili değerleme kuruluşu raporuyla; rayici Bedel Tespiti Komisyonu belirler; rayiçten az olmamak üzere açık artırma; ilk satışa yalnız anlaşan paydaşlar girer (müteahhit sözleşme imzalamakla paydaş olmaz); kazanan 7 gün içinde bedeli yatırır; yeniden satış Ek-13 ile 15 gün ilan | K-62, K-66, K-68, K-69 |
| Yeniden satışta üçüncü kişi teminatı | **Riskli yapı parselinde** ilk satış sonuçsuz kalırsa anlaşmaya uymayı kabul eden üçüncü kişilere de satış tekrarlanır; üçüncü kişi payın rayiç değerinin %10'u nakit teminat verir (yüklenicinin %6 teminatıyla karıştırma). Riskli alan/rezerv alanda payı rayiç bedelle Başkanlık, İdare veya TOKİ satın alır | K-22, K-68 |
| Pay satışının iptali | **Bedel eksikliği** nedeniyle iptalde satış geri dönmez; payı satın alan, farkı **ihale tarihinden** yasal faiziyle öder (tazmin kararında bildirimden itibaren 15 gün içinde). **Diğer sebeplerle** (çoğunluk, bildirim, yetki) iptalde koşulları varsa eski malik adına resen tescil + alıcı lehine satış bedeli kadar kanuni ipotek | K-71, K-73, K-186 |
| Yüklenici teminatı | Yapı yaklaşık maliyetinin %6'sı (Uygulama Yönetmeliği m.13/9-c; 13.12.2024'ten beri, önce %10); yalnız riskli yapı parselinde özel kişilerce yürütülen uygulama; bina tamamlama sigortası varsa aranmaz (K-86). **İdareye** verilen mevzuat teminatıdır, malikin serbestçe kullanacağı güvence değildir; malik lehine banka teminatı/ipotek sözleşmede ayrıca kurulur (K-115) | K-10, K-86, K-115 |
| Yüklenici payının satışı | İdare yazısıyla, tespit edilen tamamlanma oranının **yüzde on altındaki** oranda; tamamlanma oranında veya üzerinde satış için bütün maliklerin muvafakati; tamamlanma yazısı ya da iskânla yükleniciye düşenlerin tamamı satılabilir | K-114; 6306 m.6/13 |
| Yükleniciye devredilen tapuda haciz koruması | Devredilen pay, yüklenicinin üçüncü kişilere borçları için kat irtifakı kuruluncaya kadar haczedilemez/tedbir konamaz (o işin malzeme ve işçilik alacakları hariç); yapım işine başlandıktan sonra 6 ay içinde kat irtifakı kurulmazsa haciz ve tedbir uygulanır | K-87, K-95, K-122; 6306 m.6/10 |
| Özel idari (resen) fesih | Yüklenici kaynaklı: 1 yıl içinde başlamama veya en az 6 ay durma + hisseler oranında salt çoğunluk kararı (**tam %50 salt çoğunluk değildir**: yükleniciye başta %50 devredilirse ilk malikler tek başına karar çıkaramayabilir, K-110) + başvuru (K-111: Müdürlük, yetki devri varsa İdare; K-203 ve Kanun: Başkanlık tespiti) + yükleniciden 15 günde bilgi-belge + 30 gün ihtar. Tapu kendiliğinden dönmez; tasfiye genel hükümlere göre; ödenen kira yardımı geri istenmez | K-110, K-111, K-112, K-203; 6306 m.6/14 |
| Erken tapu devri ve üçüncü kişi | 16.05.2025 İBK (E.2024/1, K.2025/2; RG 18.07.2025-32959): yükleniciden tapuda ayni hak edinen **iyi niyetli** üçüncü kişi korunur; koruma otomatik değil (beş koşul K-101). İyi niyet anı: tescil isteminin yevmiye kaydı; kötü niyeti iddia eden malik somut olguyla ispat eder (K-102, K-103). Sözleşmedeki devir yasağı tek başına üçüncü kişiye etkili değildir; şerh, ipotek, tedbir birbirinin yerine geçmez (K-104). Erken devirde iki ayrı haciz riski: yüklenicinin alacaklıları (6306 m.6/10 koruması: K-87, K-122) ve maliklerde kalan tapuda malikin kendi borçları (K-94, aşamalı model). Vaka: K-204 | K-99 - K-109, K-204 |
| 6/A resen uygulama | Kapıya asma + muhtarlıkta 2 gün ilan; 2 gün itiraz; teknik heyet 3 günde karar; malik muvafakati aranmaz | K-16, K-23 |
| Belediye harç/ücret istisnası | Mevcut inşaat alanının bir buçuk katına kadar yeni inşaat alanı | K-163 - K-165 |
| Kira yardımı (riskli yapı; KDB kılavuzu) | Malik: 18 ay aylık ödeme (aynı türden en fazla bir bağımsız bölüm). Kiracı: malik aylığının 2 katı tek seferde. Sınırlı ayni hak sahibi: 5 aylık tutar tek seferde. Başvuru: tahliye/yıkımdan itibaren 1 yıl, ildeki Kentsel Dönüşüm Müdürlüğüne (İstanbul'da ilçe belediyesine). Ödeme yalnız Ziraat Bankası IBAN'ına ve yıkım ARAAD sistemine işlendikten sonra yapılır. Riskli alan/rezerv alanda proje düzenine göre farklılaşır | K-167, K-169; KDB Kira Yardımı Kılavuzu |
| Kira yardımı tutarları (KDB tablosu, 09.12.2026'da görüldü) | İstanbul 8.000 TL; Ankara/Antalya/Bursa/İzmir 6.500 TL; diğer büyükşehir 5.500 TL; diğer il 4.500 TL (malik, aylık). Hangi ilin hangi grupta olduğu `references/kdb-belgeleri.md` (Kira Yardımı Kılavuzu bölümü). Tutar riskli yapının bulunduğu ile göre | K-168 |
| Yarısı Bizden (**yalnız İstanbul**, 39 ilçe) | Bir konut: 875.000 hibe + 875.000 kredi + 125.000 tahliye desteği (diğer her konut 1.750.000 kredi); bir işyeri: 437.500 + 437.500 + 125.000 (diğer her işyeri 875.000 kredi). Süre riskli yapı onayına bağlıdır: 27.02.2026 değişikliğiyle 31.12.2026'ya kadar onaylananlar kapsama alındı, 11902 sayılı Karar (RG 20.10.2026-33406) bu süreyi **31.12.2027**'ye uzattı (RG fihristinden teyit). 31.12.2026 diyen KDB broşürü ve Mart 2026 haberi eskidir | K-171, K-172 |
| İADŞP kredisi | Bağımsız bölüm başına 3.000.000 TL'ye kadar; aylık %0,69; 12 ay ödemesiz, 180 ay vade; 7 il. Karıştırma: klasik 6306 faiz desteğinde de 3.000.000 TL geçer ama o, bir hak sahibine sağlanacak toplam kredi üst sınırıdır; kredi türüne göre ayrı limit ve oranlar `references/kdb-belgeleri.md` | K-173, K-174 |

### Emlak danışmanlığı

| Konu | Kural | Kaynak |
|---|---|---|
| Şekil | Taşınmaz simsarlığı sözleşmesi yazılı yapılmadıkça geçerli olmaz | E-7; TBK m.520/3 |
| Ücrete hak kazanma | Geçerli sözleşme + faaliyet + asıl işlemin kurulması + nedensellik | E-13, E-14; TBK m.521 |
| Hizmet bedeli üst sınırı (satış) | Satış bedelinin KDV hariç %4'ü (toplam; iki taraftan ayrı ayrı %4 değil). Aracılık sözleşmesinde aksi kararlaştırılmadıkça taraflar arasında eşit paylaşılır | E-18, E-19; Yön. m.20/1, 20/5 |
| Hizmet bedeli üst sınırı (kira) | KDV hariç bir aylık kira bedeli | E-19; Yön. m.20/2 |
| Birden çok hizmet/sözleşme | Ayrı yetkilendirme sözleşmeleri ya da ek hizmetler olsa da **yalnız bir** hizmet bedeli alınır ve bu tek bedel üst sınırı aşamaz | E-19; Yön. m.20/3, 20/6 |
| Cayma bedeli / cezai şart | Hizmet bedelini aşamaz (Yönetmelik). Cezai şart geçerli bir asıl borca dayanmalıdır | Yön. m.15/2-d, 16/2-d, 17/2-d; E-22 |
| Yer gösterme belgesi | Gösterme hizmeti için bedel istenemez (m.19/4); belge tek başına komisyon doğurmaz, ama 'yalnız gösterildi, hiç ücret doğmaz' da denemez | E-9, E-10; Yön. m.19 |
| Danışmanı devreden çıkarma | Yetkilendirme sözleşmesinin süresi içinde, gösterme belgesini düzenleyen işletme bertaraf edilip taşınmaz doğrudan iş sahibinden alınır/kiralanırsa hizmet bedeline hak kazanılır (m.20/8). Süre bittikten sonra da faaliyet satışta hâlâ etkiliyse ücret doğabilir; bir kez tanıştırmak sınırsız hak vermez. İspat danışmandadır | E-16, E-17, E-47, E-48; Yön. m.20/8 |
| Zamanaşımı | Simsarlık sözleşmesinden doğan alacaklar 5 yıl (ticari simsarlık ücreti alacağı hariç) | E-40; TBK m.147/5 |
| Dosya saklama | Yetkilendirme sözleşmesi ve belgeler en az 5 yıl | E-41; Yön. m.14/2-k |
| İlanı kaldırma | Satış, kiralama, vazgeçme, fesih veya süre sonunu izleyen günden itibaren 3 gün içinde | Yön. m.14/2-h |
| EİDS yetki süresi | En az 3 ay; uzatma da en az 3 ay | E-EİDS-3 |
| EİDS'te ilan verebilenler | Malik, eşi, birinci ve ikinci derece kan hısımları; yetki belgeli işletme (malikin EİDS yetkisiyle) | E-EİDS-2 |
| Güvenli Ödeme Sistemi | Yönetmelik Ek m.1, Geçici m.1/10 ve TKGM'nin 30.11.2026 yazısı **01.12.2026** başlangıcıyla zorunlu çerçeve kurar; ancak Ticaret Bakanlığı'nın 30.11.2026 duyurusunda ilk aşamada **isteğe bağlı** kullanım bildirilmiştir (17.12.2026 teyidi). Satıcı Web-tapu'dan başvurur, alıcı kendi hesabından entegre bankayla havuz hesabına öder, tutar bloke kalır, yevmiye anında satıcıya aktarılır, iptalde iade edilir. Kredili satışta kredi dışı kısım. TAKBİS'te işaretlenmeyen satışta kontrol yok; kapsam dışı satışlar protokolle belirlenir | E-43; `references/mevzuat/guvenli-odeme-sistemi.md` |
| 6585 m.18 idari para cezaları (2027) | RG 16.12.2026-33462 (yürürlük **01.01.2027**, %27,83 YDO): Yönetmelik/mesleki davranış kurallarına aykırılık m.18/1-(i) **36.584 – 1.097.573 TL**; denetimde belge vermeme/engelleme m.18/1-(j) **182.927 – 914.644 TL**; yıllık toplam üst sınır küçük 46.176.735 / orta 461.767.357 / büyük 2.308.836.787 TL (17.12.2026'da resmî RG tablosundan teyit edildi) | Yön. m.22/4; 6585 m.18 |
| Yetki belgesi | İl müdürlüğü başvurudan itibaren 10 gün içinde verir; değişiklikte 10 gün içinde tadil/yenileme başvurusu | Yön. m.7, 8 |
'''

def tablo(rows, sutunlar):
    out = ['| ' + ' | '.join(b for b, _ in sutunlar) + ' |', '|' + '---|' * len(sutunlar)]
    for r in rows:
        out.append('| ' + ' | '.join(hucre(f(r)) for _, f in sutunlar) + ' |')
    return out

sur = [r for r in tekil(topla('sureler'), 'konu', 'sure')
       if not (re.search(r'(19|20)\d\d', r['sure']) and not re.search(r'gün|ay|yıl|hafta|saat', r['sure']))]
for _g in d['groups']:
    for _a in ('sureler', 'oranlar', 'tuzaklar'):
        for _r in _g['ex'][_a]:
            for _k, _v in _r.items():
                if isinstance(_v, str):
                    _r[_k] = _v.replace('TBK m.520/2', 'TBK m.520/3').replace('TBK m. 520/2', 'TBK m. 520/3')
ora = tekil(topla('oranlar'), 'konu', 'deger')
tar = tekil(topla('tarihe_duyarli'), 'bilgi')
s = ['# Süreler, çoğunluklar, oranlar, tutarlar', '', UST, '',
     'Kontrol tarihi: kentsel dönüşüm kitabı 20.10.2026; emlak kitabı 01.10.2026 tarihli RG 33387 değişikliğini içerir.', '', CEKIRDEK]
for k in ('K', 'E'):
    s += ['', f'## Tam liste: {KITAP[k]}', '', '### Süreler', '']
    s += tablo([r for r in sur if r['soru'].startswith(k)], [('Soru', lambda r: r['soru']), ('İşlem', lambda r: r['konu']), ('Süre', lambda r: r['sure']), ('Başlangıç', lambda r: r['baslangic']), ('Dayanak', lambda r: r['dayanak'])])
    s += ['', '### Çoğunluklar, oranlar, tutarlar, eşikler', '']
    s += tablo([r for r in ora if r['soru'].startswith(k)], [('Soru', lambda r: r['soru']), ('Konu', lambda r: r['konu']), ('Değer', lambda r: r['deger']), ('Açıklama', lambda r: r['aciklama']), ('Dayanak', lambda r: r['dayanak'])])
    s += ['', '### Tarihe duyarlı bilgiler', '']
    s += tablo([r for r in tar if r['soru'].startswith(k)], [('Soru', lambda r: r['soru']), ('Tarih', lambda r: r['tarih']), ('Bilgi', lambda r: r['bilgi'])])
open(os.path.join(REF, 'sureler-oranlar.md'), 'w', encoding='utf-8').write('\n'.join(s) + '\n')

# ------------------------------------------------------------------ tuzaklar
EK_TUZAK = [
    dict(soru='E-16', yanlis='Yetkilendirme sözleşmesinin süresi bittiyse komisyon hiç doğmaz.', dogru='Bitiş tarihi tek başına belirleyici değildir; danışmanın bulduğu kişiyle sonradan yapılan satışta faaliyet hâlâ etkiliyse ücret doğabilir. Yalnız bir zamanlar görüşmüş olmak da sınırsız hak vermez.'),
    dict(soru='E-18', yanlis='Emlakçı alıcıdan %4, satıcıdan da %4 isteyebilir.', dogru='Toplam hizmet bedeli KDV hariç satış bedelinin %4\'ünü aşamaz; aksi kararlaştırılmadıkça taraflar arasında eşit paylaşılır ve iki tarafla ayrı sözleşme olsa da tek bedel alınır (Yön. m.20/1, 20/5, 20/6; E-19).'),
    dict(soru='K-86', yanlis='%6 yüklenici teminatı maliklerin güvencesidir; sözleşmeye bu oran yazılır.', dogru='%6 teminat ruhsat öncesinde idareye verilen mevzuat teminatıdır; kalan işin maliyetini karşılamayabilir. Malik lehine banka teminatı, ipotek gibi güvenceler sözleşmede ayrıca kurulur (K-115).'),
    dict(soru='K-46', yanlis='7579 sayılı Kanunla Kat Mülkiyeti Kanunu\'ndaki beşte dört üçte ikiye indirildi; güçlendirme için de artık üçte iki yeter.', dogru='7579 sayılı Kanun (RG 22.05.2026) yalnız KMK m.70\'teki yönetim planı değişikliği çoğunluğunu beşte dörtten üçte ikiye indirdi. Güçlendirme için KMK m.19/2\'deki kat maliklerinin beşte dördünün yazılı rızası değişmedi (`references/mevzuat/7579-sayili-kanun.md`).'),
    dict(soru='K-182', yanlis='6306 kapsamındaki otuz günlük dava süresi müteahhide karşı açılacak davalar için de geçerlidir.', dogru='Otuz gün yalnız 6306\'ya dayanan idari işlemlere karşı idari davalar içindir. Fesih, tapu iptal-tescil ve alacak davaları kendi zamanaşımı ve usul kurallarına tabidir. Riskli alan kararında süre Resmî Gazete yayımından başlar.'),
]
for _g in d['groups']:
    for _r in _g['ex']['tuzaklar']:
        if _r['soru'] == 'K-122' and '6 ay' in _r['dogru']:
            _r['dogru'] = 'Yükleniciye devredilen pay, yüklenicinin üçüncü kişilere borçları için kat irtifakı kuruluncaya kadar haczedilemez (o işin malzeme ve işçilik alacakları hariç). Yapıma başlandıktan sonra 6 ay içinde kat irtifakı kurulmazsa haciz ve tedbir uygulanabilir; koruma malikin kendi borçlarını kapsamaz.'
d['groups'][0]['ex']['tuzaklar'] += EK_TUZAK
tz = tekil(topla('tuzaklar'), 'yanlis')
s = ['# Tuzaklar: kitapların düzelttiği yaygın yanlışlar', '', UST, '',
     'Kullanıcının sorusunda bu yanlışlardan biri örtük olarak varsa önce onu düzelt. Biçim: yanlış kanı → kitabın söylediği.', '']
for k in ('K', 'E'):
    s += ['', f'## {KITAP[k]}']
    son = None
    for r in [x for x in tz if x['soru'].startswith(k)]:
        b = bolum(r['soru'])
        if b != son:
            son = b; s += ['', f'### {b}', '']
        s.append(f"- **{r['soru']}** Yanlış: {hucre(r['yanlis'])} → Doğru: {hucre(r['dogru'])}")
open(os.path.join(REF, 'tuzaklar.md'), 'w', encoding='utf-8').write('\n'.join(s) + '\n')

# ------------------------------------------------------------------ kontrol listeleri
kl = tekil(topla('kontrol_listeleri'), 'baslik')
s = ['# Kontrol listeleri', '', UST, '',
     'Sözleşme incelemesi, dosya denetimi ve başvuru hazırlığında kullan. Başlıkları bulmak için: `grep -n "^### " references/kontrol-listeleri.md`.', '']
for k in ('K', 'E'):
    s += ['', f'## {KITAP[k]}']
    for r in [x for x in kl if x['soru'].startswith(k)]:
        s += ['', f"### {r['soru']}: {hucre(r['baslik'])}", ''] + [f'- {hucre(m)}' for m in r['maddeler']]
open(os.path.join(REF, 'kontrol-listeleri.md'), 'w', encoding='utf-8').write('\n'.join(s) + '\n')

# ------------------------------------------------------------------ kararlar
TT = 'Künye Legaluga havuzunda eşleşti, tarih tuttu'
VER = {
    ('2014/19-1', '2015/1539'): TT + ' (10.06.2015). De Jure AI künye aramasında da bulundu (HGK, 10.06.2015)',
    ('2019/6419', '2020/2528'): TT,
    ('2017/3331', '2018/7306'): TT,
    ('2023/13780', '2024/1815'): TT + '. Kitapta Danıştay karar arama resmî tam metin bağlantısı var (K-74)',
    ('2024/2534', '2025/2509'): TT,
    ('2021/1303', '2024/1484'): TT,
    ('2025/1327', '2025/4871'): TT,
    ('2022/8304', '2023/1262'): TT,
    ('2021/9289', '2022/2185'): TT,
    ('2008/3543', '2008/8902'): TT,
    ('2022/7926', '2023/2760'): TT,
    ('2014/324', '2014/14668'): 'Künye havuzda eşleşti. Kitapta tarih yok; havuzdaki karar tarihi 06.05.2014',
    ('2019/5662', '2019/11137'): 'Künye havuzda eşleşti. Kitapta tarih yok; havuzdaki karar tarihi 11.11.2019',
    ('2025/4466', '2026/1739'): 'Havuz kapsamı dışında (2026). `karar_ara` ile Bedesten\'de bulundu: 3. HD, 30.03.2026, documentId 1218961500',
    ('2025/4709', '2026/1503'): 'Havuz kapsamı dışında (2026). `karar_ara` ile Bedesten\'de bulundu: 3. HD, karar tarihi 23.03.2026 (kitapta tarih yok), documentId 1216782900',
    ('2024/1', '2025/2'): 'Legaluga havuzu kapsamı dışında (İBK). `resmi_gazete_ara` ile teyit: Resmî Gazete 18.07.2025, sayı 32959. De Jure AI künye aramasında da bulundu (T. 16.05.2025)',
    ('1983/3', '1984/1'): 'Legaluga havuzu kapsamı dışında (1984 İBK). **De Jure AI:** künye bulundu, T. 25.01.1984 (https://app.dejure.ai/dokuman/7717d12e-b508-42ef-a5a5-e20cadfca1b6)',
    ('2022/1883', '2026/546'): 'Legaluga havuzunda yok (kapsam yaklaşık %6). **De Jure AI:** künye bulundu, karar tarihi 03.03.2026 (kitapta tarih yok); metin taşınmaz simsarlığı hizmet bedeline ilişkin itirazın iptali davası (https://app.dejure.ai/dokuman/5042d3d0-6b9b-4a1d-927d-ea18d72faa4d)',
    ('2024/5003', '2026/3501'): '**Resmî mevzuat metninde teyit edildi (08.12.2026):** mevzuat.gov.tr\'deki 6306 Uygulama Yönetmeliği m.15/B\'de "Danıştay Sekizinci Dairesinin 2/6/2026 tarihli ve E.:2024/5003; K.:2026/3501 sayılı kararı ile iptal" notları var (uyuşmazlıkların çözümüne ilişkin ibare, cümle ve bentler). Karar metni Legaluga, De Jure AI, Yargı PRO ve Danıştay Karar Arama\'da bulunamadı; gerekçe okunmadı',
    ('2025/5279', ''): '**Resmî mevzuat metninde teyit edildi (08.12.2026):** mevzuat.gov.tr\'deki 6306 Uygulama Yönetmeliği m.8/3-c\'de "Danıştay Dördüncü Dairesinin 12/2/2026 tarihli ve E.:2025/5279 sayılı kararı ile yürütmesi durdurulan bent" notu var (elektrik, su ve doğal gaz hizmetlerinin durdurulması). Ara karar olduğundan karar numarası yok; karar metni dört karar arama kaynağında bulunamadı',
}
KARS = {}
_kp = os.path.join(KOK, 'araclar', 'karsilastirma.json')
if os.path.exists(_kp):
    for _g in json.load(open(_kp, encoding='utf-8')):
        for _k in _g['kararlar']:
            _m = re.search(r'E\. ?(\S+?),? K\. ?(\S+?)[ ,(]', _k['kunye'] + ' ')
            if _m:
                KARS[(_m.group(1), _m.group(2))] = _k
SONUC_AD = {'ortusuyor': 'örtüşüyor', 'kismen': 'kısmen örtüşüyor', 'ortusmuyor': 'örtüşmüyor', 'okunamadi': 'okunamadı'}
gr = collections.OrderedDict()
for r in topla('kararlar'):
    e, kn = r['esas'].strip(), r['karar'].strip()
    if not e and not kn:
        anahtar_k = ('?', r['mahkeme'], r['daire'], r['tarih'])
    else:
        anahtar_k = (e, kn)
    gr.setdefault(anahtar_k, []).append(r)
s = ['# Kitaplarda anılan yargı kararları ve Legaluga doğrulaması', '',
     'Doğrulama 08.12.2026 tarihinde Legaluga (`kunye_dogrula`, `karar_ara`, `resmi_gazete_ara`) ve De Jure AI (`lookup_decisions`, `get_decision`) ile yapıldı. '
     '"Eşleşti" künyenin (daire, esas, karar, tarih) Legaluga parmak izi havuzunda bulunduğunu gösterir; kararın **içeriğini** doğrulamaz. '
     '"İlke" sütunu yazarın özetidir: dilekçeye ya da görüşe girmeden önce `karar_ara` → `karar_getir` ile gerekçeyi oku.', '',
     'Özet: numarası verilen 20 künyeden 13\'ü Legaluga havuzunda eşleşti (11\'i tarihiyle), 2\'si Bedesten\'de, 1\'i Resmî Gazete\'de bulundu; '
     'kalan 4 künyeden 2\'si De Jure AI\'de bulundu, 2 Danıştay kararının (8. Daire 2026/3501 ve 4. Daire E. 2025/5279) metni hiçbir karar arama kaynağında bulunamadı, ancak ikisi de mevzuat.gov.tr\'deki resmî Yönetmelik metninin notlarında künyesiyle yer alıyor. '
     'Kitapta künyesi verilmeyen 3 atıftan biri (E-49) künyesi ve içeriğiyle teyit edildi.', '',
     '**İlke-metin karşılaştırması (08.12.2026):** 18 kararın metni okunup kitabın ilkesiyle karşılaştırıldı: 9\'u örtüşüyor, 9\'u kısmen örtüşüyor, örtüşmeyen yok. '
     '"Kısmen" olanlarda kitabın ilkesi karar gerekçesinden geniştir ya da kararı benzetme yoluyla kullanır; her kararın altındaki "Fark" satırlarını okumadan o ilkeyi karara atfetme. '
     'En önemlisi: Yargıtay 3. HD 2026/1503 ve 13. HD 2014/14668 kararları, kitabın bu kararlara bağladığı "nedensellik ayrıca ispatlanmalıdır" şartını içermiyor; ikisi de imzalı yazılı belgeyi yeterli sayan sonuca varıyor.', '']
def kunye(rows):
    r = rows[0]
    daire = re.sub(r'\s*\(.*\)', '', r['daire'])
    t = max((x['tarih'] for x in rows), key=len)
    parca = [f"{r['mahkeme']} {daire}".replace('BAM İstanbul BAM', 'İstanbul BAM').replace('BAM İzmir BAM', 'İzmir BAM').replace('Yargıtay İBBGK', 'Yargıtay İBBGK')]
    if r['esas']: parca.append(f"E. {r['esas']}")
    if r['karar']: parca.append(f"K. {r['karar']}")
    if t: parca.append(f"T. {t}")
    return ', '.join(parca)
for k in ('K', 'E'):
    s += ['', f'## {KITAP[k]}', '']
    for key, rows in gr.items():
        if not rows[0]['soru'].startswith(k):
            continue
        sorular_ = sorted({x['soru'] for x in rows}, key=anahtar)
        if key[0] == '?':
            if rows[0]['soru'] == 'E-49':
                ver = ('Kitapta künye yok. Künye: **Yargıtay 3. HD, E. 2026/5101, K. 2026/3617, T. 08.06.2026** (kanun yararına bozma; RG 24.07.2026, sayı 33319). '
                       'Resmî Gazete kaydı `resmi_gazete_ara` ile, künye ve içerik De Jure AI ile teyit edildi: emlakçının komisyon alacağı için başlattığı icra takibinin '
                       'Tüketici Hakem Heyeti başvurusuna derdestlik oluşturup oluşturmadığı (6502 s.K. m.68/5) tartışılıyor; kitabın özetiyle örtüşüyor '
                       '(https://app.dejure.ai/dokuman/8a77e84e-ff4e-4732-b364-88133e893c3e)')
            elif rows[0]['soru'] == 'K-179':
                ver = 'Kitapta künye yok. K-178 ve K-9\'da anılan Danıştay 8. Daire E. 2024/5003, K. 2026/3501 (02.06.2026) ile aynı tarihli; teyit edilemedi'
            elif rows[0]['soru'] == 'K-41':
                ver = 'Kitapta künye yok. K-40 ve K-42\'de anılan Danıştay 4. Daire E. 2025/5279 (12.02.2026) yürütmeyi durdurma kararına atıf; teyit edilmedi'
            else:
                ver = 'Kitapta künye yok; doğrulanmadı'
        else:
            ver = VER.get(key, 'Doğrulanmadı')
        s += [f'### {kunye(rows)}', '', f'- **Legaluga:** {ver}', f"- **Geçtiği sorular:** {', '.join(sorular_)}"]
        kk = KARS.get(key)
        if kk:
            kaynak = {'dejure': 'De Jure AI', 'legaluga': 'Legaluga'}.get(kk['metin_kaynagi'], kk['metin_kaynagi'])
            s.append(f"- **Karar metniyle karşılaştırma ({kaynak}): {SONUC_AD.get(kk['sonuc'], kk['sonuc'])}.** {hucre(kk['kararin_konusu'])}" + (f" ({kk['baglanti']})" if kk['baglanti'] else ''))
            for f in kk['farklar']:
                s.append(f"  - Fark ({hucre(f['soru'])}): {hucre(f['sorun'])}")
            if kk['not']:
                s.append(f"  - Not: {hucre(kk['not'])}")
        gorulen = set()
        for x in rows:
            ilke = hucre(x['ilke'])
            if ilke[:60] in gorulen:
                continue
            gorulen.add(ilke[:60])
            s.append(f"- **İlke ({x['soru']}):** {ilke}")
        s.append('')
open(os.path.join(REF, 'kararlar.md'), 'w', encoding='utf-8').write('\n'.join(s) + '\n')

# ------------------------------------------------------------------ mevzuat
LEG = {
    '6306': '`mevzuat_madde_getir` kanun_no 6306 (m.6 çağrısı 6/A\'yı `ek_hukumler`de verir)',
    '634': '`mevzuat_madde_getir` kanun_no 634', '6098': '`mevzuat_madde_getir` kanun_no 6098',
    '4721': '`mevzuat_madde_getir` kanun_no 4721', '2577': '`mevzuat_madde_getir` kanun_no 2577',
    '6100': '`mevzuat_madde_getir` kanun_no 6100', '3194': '`mevzuat_madde_getir` kanun_no 3194',
    '6502': '`mevzuat_madde_getir` kanun_no 6502', '6698': '`mevzuat_madde_getir` kanun_no 6698; kararlar `kvkk_karar_ara`',
    '492': '`mevzuat_madde_getir` kanun_no 492; uygulama `gib_ozelge_ara`', '488': '`mevzuat_madde_getir` kanun_no 488; uygulama `gib_ozelge_ara`',
    '6585': '`mevzuat_madde_getir` kanun_no 6585', '6102': '`mevzuat_madde_getir` kanun_no 6102', '2942': '`mevzuat_madde_getir` kanun_no 2942',
    '7201': '`mevzuat_madde_getir` kanun_no 7201; tebliğ günü `sure_hesapla`', '2004': '`mevzuat_madde_getir` kanun_no 2004',
    '6325': '`mevzuat_madde_getir` kanun_no 6325', '1136': '`mevzuat_madde_getir` kanun_no 1136', '213': '`mevzuat_madde_getir` kanun_no 213',
}
mv = collections.OrderedDict()
for g in d['groups']:
    for r in g['ex']['mevzuat']:
        no = r['no'].strip()
        ad = hucre(r['ad'])
        key = no if re.fullmatch(r'\d{3,4}', no) else re.sub(r'\W+', '', ad.lower())[:40]
        e = mv.setdefault(key, dict(ad=ad, no=no, kitap=set(), maddeler=[], konu=[]))
        e['kitap'].add('K' if g['kitap'] == 'kentsel' else 'E')
        if len(ad) < len(e['ad']) and no: e['ad'] = ad
        e['maddeler'] += [m.strip() for m in re.split(r'[;,]', r['maddeler']) if m.strip()]
        e['konu'].append(hucre(r['konu']))
def msira(m):
    x = re.search(r'\d+', m)
    return (0 if x else 1, int(x.group()) if x else 0, m)
s = ['# Dayanak mevzuat haritası', '', UST, '',
     '## Temel iki düzenleme', '',
     '| Düzenleme | Resmî metin | Legaluga |', '|---|---|---|',
     '| 6306 sayılı Afet Riski Altındaki Alanların Dönüştürülmesi Hakkında Kanun (RG 31.05.2012-28309) | https://www.mevzuat.gov.tr/mevzuatmetin/1.5.6306.pdf | `mevzuat_madde_getir` kanun_no 6306; ifade arama `mevzuat_icinde_ara` |',
     '| 6306 Sayılı Kanunun Uygulama Yönetmeliği (RG 15.12.2012-28498; mevzuat.gov.tr no 16849) | https://www.mevzuat.gov.tr/mevzuatmetin/yonetmelik/7.5.16849.pdf | Skill içinde tam metin: `references/mevzuat/6306-uygulama-yonetmeligi.md` (24.09.2026). `mevzuat_ara` ifade "16849", tür TUMU (KKY) kaydı bulur; madde metni getirilemez. Değişiklikler: `resmi_gazete_ara` ifade "6306 Sayılı Kanunun Uygulama Yönetmeliği" |',
     '| 6098 sayılı Türk Borçlar Kanunu m.520-525 (simsarlık) | https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6098.pdf | `mevzuat_madde_getir` kanun_no 6098, madde_no 520..525. Metin ayrıca `references/emlak/10-x-mevzuat.md` |',
     '| Taşınmaz Ticareti Hakkında Yönetmelik (RG 05.06.2018-30442; mevzuat.gov.tr no 24645) | https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=24645&MevzuatTur=7&MevzuatTertip=5 | `mevzuat_ara` kaydı bulur (KKY); madde metni getirilemez. Tam metin `references/emlak/10-x-mevzuat.md`. Değişiklikler: `resmi_gazete_ara` ifade "Taşınmaz Ticareti" |',
     '| Planlı Alanlar İmar Yönetmeliği (RG 03.07.2017-30113; mevzuat.gov.tr no 23722) | https://www.mevzuat.gov.tr/mevzuatmetin/yonetmelik/7.5.23722.pdf | Skill içinde tam metin: `references/mevzuat/planli-alanlar-imar-yonetmeligi.md` (25.11.2026 konsolide + 24.12.2026 RG 33470). Kademeli yürürlük: 1/1/2027, 1/7/2027, 1/1/2028. Ekler: `references/mevzuat/planli-alanlar-imar-yonetmeligi-ekleri.md`. Güncellik: `resmi_gazete_ara` ifade "Planlı Alanlar İmar Yönetmeliği" |',
     '| İstanbul İmar Yönetmeliği (RG 20.05.2018-30426; mevzuat.gov.tr no 24601) | https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=24601&MevzuatTur=7&MevzuatTertip=5 | Skill içinde tam metin: `references/mevzuat/istanbul-imar-yonetmeligi-metin.md` (son değişiklik 07.12.2018 RG 30618) ve özet + İBB plan arşivi rehberi: `references/mevzuat/istanbul-imar-yonetmeligi.md`. Güncellik: `resmi_gazete_ara` ifade "İstanbul İmar Yönetmeliği" |',
     '',
     '## Kitap sonrası teyit edilen güncel değişiklikler ve AYM kararları (17.12.2026; son eklemeler 26.12.2026)', '',
     '- **Planlı Alanlar İmar Yönetmeliği** (RG 24.12.2026, sayı 33470; https://www.resmigazete.gov.tr/eskiler/2026/12/20261224-2.htm): yeniden ruhsat ve ruhsat yenileme tanımları, dıştan güçlendirmede ilave kullanım alanı yasağı, ayrı kotlu sanayi yapılarında asma kat, m.57/7-b merkezi ısıtma zorunlu konutlarda pişirme cihazlarında doğalgaz tesisatının yapı sahibi talebiyle projelendirilmesi, esaslı tamir ve tadil, ruhsata tabi olmayan işler, m.59/4-c çatı piyesi önü teraslarda %40 / mahya kotu / 1 m parapet şartlı sökülür-takılır uygulama, m.65/7’ye *"yangın güvenlik (itfaiye) raporu"* açısından **"yürürlükteki yangın mevzuatı ile belirtilenler dışında"** istisnasının eklenmesi ve geçici m.3/10’un kaldırılması yayımı tarihinde; m.57/2-b ve m.64/1 bina yaşam döngüsü analizi **1/1/2027**; EK-9 ve EK-10 **1/7/2027**; m.57/(31) mesleki sorumluluk sigortası ve EK-1 FORM-1 **1/1/2028**. Metin: `references/mevzuat/planli-alanlar-imar-yonetmeligi.md`.',
     '- **İzmir kentsel dönüşüm yapım yardımı, Karar Sayısı: 12170** (Karar Tarihi: 25.12.2026; RG 26.12.2026, sayı 33472; https://www.resmigazete.gov.tr/eskiler/2026/12/20261226-1.pdf): yalnız İzmir ilinde, 6306 m.5/1-2 uyarınca hibe, kredi ve tahliye desteği. Bir konut 875.000 TL hibe + 875.000 TL kredi; bir işyeri 437.500 + 437.500; diğer her konut 1.750.000 kredi; diğer her işyeri 875.000 kredi; tahliye desteği bağımsız bölüm başına bir kez 125.000 TL. Bir buçuk kat eşiği aşılırsa hibe ve kredi yok; 1/1/2026’dan önce yeni yapı ruhsatı varsa yararlanılamaz. Geri ödemesiz dönem 24 ay, ilk 12 taksit faizsiz, vade en fazla 120 ay, ocakta TÜFE’nin yarısı kadar güncelleme; ipotek kredi tutarının iki katı. Hibe taahhütnamesi ve kredi sözleşmesi 31/12/2027’ye kadar onaylanan riskli yapılar için. İstanbul Yarısı Bizden kampanyasından ayrıdır. Özet: `references/mevzuat/izmir-kentsel-donusum-yardimi.md`.',
     '- **Binalarda Enerji Performansı Yönetmeliği m.5/1 değişikliği** (RG 25.12.2026, sayı 33471; yürürlük yayımı tarihi; https://www.resmigazete.gov.tr/eskiler/2026/12/20261225-2.htm): yeni bina tasarımında Yönetmelik uygulanır. İnşasına başlanmış veya yapımı tamamlanmış binalarda esaslı tadilatta NSEB hükümleri ilk yapı ruhsatı tarihindeki metne, diğer hususlar tadilat veya yeniden yapı ruhsatı tarihindeki metne tabidir. Enerji verimliliği bakımından esaslı tadilat yapılmadan yeniden yapı ruhsatı düzenlenirse ilk yapı ruhsatı tarihindeki hükümler uygulanır. 24.12.2026 RG 33470 Planlı Alanlar değişikliğindeki yeniden ruhsat (m.4/1-eeeee), m.57/2-b BEP ruhsat eki belgeleri (yürürlük 1/1/2027) ve m.58/1 esaslı tamir ve tadil ile birlikte okunur; Planlı Alanlar m.54/5’teki enerji verimliliğinde yürürlükteki mevzuat cümlesi de somut ruhsat türüne göre ayrıca bakılır.',
     '- **6585 s.K. m.18 — 2027 yılı idari para cezaları** (RG 16.12.2026, sayı 33462; yürürlük 01.01.2027; https://www.resmigazete.gov.tr/eskiler/2026/12/20261216-8.htm): VUK Genel Tebliği (Sıra No: 599, RG 24.11.2026-33440) ile belirlenen %27,83 yeniden değerleme oranıyla Taşınmaz Ticareti Yönetmeliği ihlallerine uygulanan m.18/1-(i) cezası **36.584 – 1.097.573 TL**, denetim engelleme/belge vermeme m.18/1-(j) **182.927 – 914.644 TL**, yıllık toplam üst sınırlar küçük 46.176.735 / orta 461.767.357 / büyük 2.308.836.787 TL olarak belirlendi.',
     '- **AYM E. 2026/22, K. 2026/179** (T. 28.07.2026; RG 17.12.2026, sayı 33463): 3194 sayılı İmar Kanunu m.18/14 (7181 s.K. m.9) hükmündeki, imar uygulama alanındaki hisseli arsa/arazilerin muvafakat olmaksızın *"...veya fiilî kullanım esasına göre..."* müstakil hâle getirilebilmesine ilişkin ibare oybirliğiyle iptal edildi; iptal hükmü RG yayımından 9 ay sonra (**17.09.2027**) yürürlüğe girer.',
     '- **AYM E. 2026/23, K. 2026/162** (T. 16.07.2026; RG 06.11.2026, sayı 33422): 4721 sayılı TMK m.734/2 (7571 s.K. ile getirilen önalım davasında rayiç bedel kuralı) ve geçici m.1/2 iptal edildi; iptal hükmü RG yayımından 9 ay sonra (**06.08.2027**) yürürlüğe girer (6306 m.6/5-b Başkanlık ön alım hakkından ayrıdır).',
     '',
     '## 6306 Uygulama Yönetmeliği değişiklikleri (kitaba göre; RG başlıkları Legaluga ile 17.12.2026\'da yeniden teyit edildi)', '',
     '| Tarih | Konu | Kaynak |', '|---|---|---|',
     '| 25.07.2014 | Güçlendirme usulü (m.8) | K-5; https://www.resmigazete.gov.tr/eskiler/2014/07/20140725-7.htm |',
     '| 27.10.2016 | Karar öncesi toplantıya çağrı hükmü kaldırıldı | K-3, K-7; https://www.resmigazete.gov.tr/eskiler/2016/10/20161027-2.htm |',
     '| 21.06.2019 | Teminat ve uygulama usulleri; Cumhurbaşkanlığı sistemine uyum | K-3, K-6, K-7 |',
     '| 21.05.2024 (RG 32552) | 7471 sayılı Kanuna uyum; tespit, tebligat ve uygulama usulleri | K-9; https://www.resmigazete.gov.tr/eskiler/2024/05/20240521-1.htm |',
     '| 13.12.2024 (RG 32751) | Yüklenici teminatı %10 → %6 | K-10, K-86; https://www.resmigazete.gov.tr/eskiler/2024/12/20241213-1.htm |',
     '| 04.02.2026 (RG 33158) | Toplantı çağrısı (Ek-12), yeniden satış (Ek-13); geçici m.5 (teminat uyarlaması, K-10, K-86) | K-11, K-56; https://www.resmigazete.gov.tr/eskiler/2026/02/20260204-5.htm |',
     '',
     '6306 sayılı Kanunu değiştiren başlıca kanunlar (kitaba göre): 6704 (2016, Ek m.1), 7181 (yürürlük 10.07.2019: 6/A, m.6/10, 6/13, 6/14), 7471 (yürürlük 09.11.2023: salt çoğunluk, Başkanlık, bildirim usulleri). Kitapta anılmayan, Legaluga ile getirilen m.6 metnindeki değişiklik notlarında görülen: 7153 (kabul 29.11.2018), 7410 (kabul 10.06.2022).',
     '',
     '## Taşınmaz Ticareti Hakkında Yönetmelik değişiklikleri', '',
     'Kitabın ekindeki metin şu değişiklikleri işlemiştir (son üçü Legaluga ile 08.12.2026\'da teyit edildi): 11.12.2019 (RG 30975), 14.10.2020 (RG 31274), 16.04.2021 (RG 31456), 31.08.2023 (RG 32295), 14.05.2024 (RG 32546), 30.05.2025 (RG 32915), 29.04.2026 (RG 33238), 01.10.2026 (RG 33387). Tam liste dosyanın sonundadır: `grep -n "33387" references/emlak/10-x-mevzuat.md`.',
     '',
     '## Diğer resmî kaynaklar (kitaptaki bağlantılar)', '',
     '- Kentsel Dönüşüm Başkanlığı: https://kdb.gov.tr/ (finansal destekler https://kdb.gov.tr/Finansal; Ek-12 ve Ek-13 duyurusu https://kdb.gov.tr/DuyuruDetay?uniq=375f5195-ebf0-43ac-825d-274c13177055)',
     '- KDB Kira Yardımı Kılavuzu: https://kdb.gov.tr/files/finansaldestek/2025631030086597.pdf; e-Devlet başvurusu: https://www.turkiye.gov.tr/csb-kentsel-donusum-kira-yardimi-basvurusu-4621',
     '- Yarısı Bizden: https://alo181.gov.tr/yarisi; Bakanlık soru-yanıt: https://csb.gov.tr/haberler/yarisi-bizden-de-merak-edilen-sorular-ve-yanitlari-301954',
     '- İADŞP (İstanbul Afet Direnç Şehir Projesi) kılavuzları: https://kentseldirenclilik.csb.gov.tr/',
     '- 16.05.2025 tarihli İBK (E.2024/1, K.2025/2): https://www.resmigazete.gov.tr/eskiler/2025/07/20250718-6.pdf',
     '- 11902 sayılı Cumhurbaşkanı Kararı (süre uzatma, RG 20.10.2026): https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-5.pdf',
     '- 12170 sayılı Cumhurbaşkanı Kararı (İzmir yapım yardımı, RG 26.12.2026): https://www.resmigazete.gov.tr/eskiler/2026/12/20261226-1.pdf',
     '- Binalarda Enerji Performansı Yönetmeliği m.5/1 değişikliği (RG 25.12.2026-33471): https://www.resmigazete.gov.tr/eskiler/2026/12/20261225-2.htm',
     '- Planlı Alanlar İmar Yönetmeliği: https://www.mevzuat.gov.tr/mevzuatmetin/yonetmelik/7.5.23722.pdf',
     '- İBB riskli yapılara ilişkin ilave plan notu: https://kentseldonusum.ibb.istanbul/riskli-yapilara-iliskin-ilave-plan-notu/',
     '- TKGM 2024/1 sayılı 6306 uygulamaları genelgesi: https://mevzuat.tkgm.gov.tr/Duyurular.aspx?Baslik=3&Id=241',
     '- EİDS: https://eids.ticaret.gov.tr (Ticaret Bakanlığı duyuruları için `references/emlak/11-xi-elektronik-ilan-dogrulama-sistemi-eids.md` sonu)',
     '',
     'Her sorunun kendi "Dayanak" satırındaki bağlantılar bölüm dosyalarındadır (`grep -n "^Dayanak" references/kentsel/*.md`).',
     '',
     '## Kitaplarda dayanak gösterilen mevzuat ve maddeler', '',
     '| Mevzuat | No | Kitap | Geçen maddeler | Ne için | Legaluga |', '|---|---|---|---|---|---|']
for key, e in sorted(mv.items(), key=lambda kv: (-len(kv[1]['konu']), kv[1]['ad'])):
    mad = sorted(set(e['maddeler']), key=msira)
    konu = '; '.join(collections.OrderedDict.fromkeys(e['konu']))
    s.append(f"| {e['ad']} | {e['no']} | {'+'.join(sorted(e['kitap']))} | {hucre(', '.join(mad))[:400]} | {konu[:420]} | {LEG.get(e['no'], '`mevzuat_ara` (tür TUMU) ya da `resmi_gazete_ara`')} |")
open(os.path.join(REF, 'mevzuat.md'), 'w', encoding='utf-8').write('\n'.join(s) + '\n')

for f in ('sureler-oranlar.md', 'tuzaklar.md', 'kontrol-listeleri.md', 'kararlar.md', 'mevzuat.md'):
    t = open(os.path.join(REF, f), encoding='utf-8').read()
    print(f, len(t), 'karakter', t.count('\n'), 'satır')
print('karar grubu', len(gr), '| süre', len(sur), '| oran', len(ora), '| tuzak', len(tz), '| liste', len(kl), '| tarih', len(tar), '| mevzuat', len(mv))
