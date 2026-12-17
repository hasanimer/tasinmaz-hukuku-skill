#!/usr/bin/env python3
"""KDB (Kentsel Dönüşüm Başkanlığı) belge karşılaştırmalarından skill dosyası üretir.
Girdi: araclar/kdb-belgeleri.json (+ varsa araclar/kdb-sss.json). Çıktı: references/kdb-belgeleri.md
Kullanım: python3 araclar/kdb_uret.py"""
import json, os, re
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(KOK, 'skills', 'tasinmaz-hukuku', 'references', 'kdb-belgeleri.md')
belgeler = []
for f in ('kdb-belgeleri.json', 'kdb-sss.json'):
    p = os.path.join(KOK, 'araclar', f)
    if os.path.exists(p):
        belgeler += json.load(open(p, encoding='utf-8'))

# Belge başına elle yazılmış yorum: çelişkinin nasıl okunacağı (üretilen metnin önüne konur).
YORUM = {
    'yarisi-bizden': ('Broşür 2025 tarihlidir ve imza son tarihini 31.12.2026 olarak verir; güncel değildir. Süre iki kez değişti: '
                      '(1) 27.02.2026 değişikliğiyle süre, 31.12.2026\'ya kadar riskli yapısı onaylanan yapılara bağlandı; yıkım, ruhsat, kat irtifakı ve '
                      'hak sahipliği işlemleri 2026\'dan sonra da yapılabilir hale geldi (KDB haberi, Mart 2026: '
                      'https://kdb.gov.tr/Haber-Detay/1597f610-672a-4592-abf7-11d6c50c20a3). (2) 19.10.2026 tarihli ve 11902 sayılı Cumhurbaşkanı Kararı '
                      '(RG 20.10.2026, sayı 33406) 8189 sayılı Kararın 3. maddesinin on üçüncü fıkrasındaki süreyi **31.12.2027**\'ye uzattı '
                      '(Resmî Gazete fihristinden 09.12.2026\'da teyit edildi; Karar PDF\'i Legaluga ile okunamadı). Güncel kural: riskli yapı onayı '
                      'için son tarih 31.12.2027 olarak oku ve somut dosyada Başkanlık/ilçe belediyesinden teyit ettir (K-171).'),
    'faiz-destegi': ('Dikkat: bu belgedeki **3.000.000 TL**, klasik 6306 faiz desteğinde bir hak sahibine sağlanacak toplam kredi üst sınırıdır. '
                     'Çekirdek tablodaki 3.000.000 TL ise İADŞP (İstanbul Afet Direnç Şehir Projesi) kredisinde bağımsız bölüm başına limittir (K-173). '
                     'İki rejimi karıştırma. Bu belgedeki oran ve limitler belge tarihindeki Cumhurbaşkanı Kararına göredir; kredi onay tarihindeki karar uygulanır.'),
    '15a': ('Tek sayfalık özet şemadır; ayrıntıda Yönetmelik m.15 ve 15/A (`references/mevzuat/6306-uygulama-yonetmeligi.md`) ve kitap esastır. '
            'Şemada elektronik tebligat yolunun ve Bedel Tespiti Komisyonunun anılmaması sadeleştirmedir, kural değişikliği değildir.'),
    'mahsuplasma': ('Bu belge 6 Şubat 2023 depremlerinden sonra Hatay, Adıyaman, Kahramanmaraş, Malatya, Gaziantep ve Osmaniye rezerv yapı '
                    'alanlarında Başkanlıkça yapılan konutların borçlandırma ve mahsuplaşmasına özgüdür; malik eliyle yürütülen riskli yapı '
                    'dönüşümüne uygulanmaz.'),
    '6a': 'Tek sayfalık sunum. Hukuki dayanak 6306 m.6/A metnidir (`mevzuat_madde_getir` kanun_no 6306, madde_no 6, `ek_hukumler`).',
    'kira-kilavuz': ('Kılavuzda TL tutarı yoktur; tutarlar Bakan Olur\'uyla belirlenen ayrı tabloda yayımlanır. KDB\'nin "İllere Göre Kira Yardımı '
                     'Tutarları" tablosu (https://kdb.gov.tr/files/finansaldestek/202682515532979086.png) 09.12.2026\'da görüldü ve kitaptaki '
                     'tutarlarla aynıdır: malik aylık İstanbul 8.000, Ankara/Antalya/Bursa/İzmir 6.500, diğer büyükşehirler 5.500, diğer iller '
                     '4.500 TL; kiracı bunun iki katı, sınırlı ayni hak sahibi beş katı, tek seferde. Tablodaki il grupları: '
                     '**Diğer büyükşehirler** (5.500 TL): Adana, Aydın, Balıkesir, Denizli, Diyarbakır, Erzurum, Eskişehir, Gaziantep, Hatay, '
                     'Kahramanmaraş, Kayseri, Kocaeli, Konya, Malatya, Manisa, Mardin, Mersin, Muğla, Ordu, Sakarya, Samsun, Şanlıurfa, '
                     'Tekirdağ, Trabzon, Van. **Diğer iller** (4.500 TL): Adıyaman, Afyonkarahisar, Ağrı, Aksaray, Amasya, Ardahan, Artvin, '
                     'Bartın, Batman, Bayburt, Bilecik, Bingöl, Bitlis, Bolu, Burdur, Çanakkale, Çankırı, Çorum, Düzce, Edirne, Elazığ, '
                     'Erzincan, Giresun, Gümüşhane, Hakkari, Iğdır, Isparta, Karabük, Kastamonu, Karaman, Kars, Kırıkkale, Kırklareli, '
                     'Kırşehir, Kilis, Kütahya, Muş, Nevşehir, Niğde, Osmaniye, Rize, Siirt, Sinop, Sivas, Şırnak, Tokat, Tunceli, Uşak, '
                     'Yalova, Yozgat, Zonguldak. Tutar, riskli yapının bulunduğu ile göre belirlenir, taşınılan ile göre değil (K-168).'),
}

def h(s):
    return re.sub(r'\s+', ' ', str(s)).strip()

s = ['# KDB (Kentsel Dönüşüm Başkanlığı) resmî belgeleri', '',
     'Bu dosya kdb.gov.tr\'de yayımlanan belgelerin skill ile karşılaştırmasıdır (09.12.2026). Belgeler okunup '
     'kitaptaki ve çekirdek tablodaki bilgilerle karşılaştırıldı; aşağıda her belge için çelişkiler, kitapta olmayan '
     'uygulama bilgileri ve doğrulanan noktalar var. Bilgiler kendi cümlelerimizle özetlenmiştir; uygulamadan önce '
     'belgenin güncel sürümünü bağlantıdan aç. Belgelerin çoğunda tarih yazmaz; dosya adlarındaki sayı yükleme yılını gösterir.',
     '', 'Bu dosya `araclar/kdb_uret.py` ile üretilir; elle düzenleme, yorumları betikteki `YORUM` sözlüğüne yaz.', '',
     '**Okunamayan belgeler:** ' + ', '.join(f"{b['ad']} ({b['url']})" for b in belgeler if not b['okundu']) + '.', '']
for b in belgeler:
    if not b['okundu']:
        continue
    s += [f"## {b['ad']}", '', f"- **Bağlantı:** {b['url']}", f"- **Tarih:** {h(b['belge_tarihi'])}", f"- **Kapsam:** {h(b['ozet'])}"]
    if b['key'] in YORUM:
        s.append(f"- **Nasıl okunmalı:** {YORUM[b['key']]}")
    s.append('')
    if b['celiskiler']:
        s += ['**Skill ile farklar**', '']
        for c in b['celiskiler']:
            s.append(f"- ({c['onem']}) {h(c['soru'])}: skill: {h(c['skill_ne_diyor'])} Belge: {h(c['belge_ne_diyor'])}")
        s.append('')
    if b['yeni_bilgiler']:
        s += ['**Kitapta olmayan uygulama bilgileri**', '']
        for y in b['yeni_bilgiler']:
            s.append(f"- **{h(y['konu'])}** ({h(y['belge_yeri'])}; ilgili: {h(y['ilgili_soru'])}): {h(y['bilgi'])}")
        s.append('')
    if b['teyitler']:
        s += ['**Belgeyle doğrulanan**', ''] + [f"- {h(t)}" for t in b['teyitler']] + ['']
open(OUT, 'w', encoding='utf-8').write('\n'.join(s) + '\n')
print(OUT, len(s), 'satır', sum(1 for b in belgeler if b['okundu']), 'belge')
