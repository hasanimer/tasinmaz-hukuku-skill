#!/usr/bin/env python3
"""Taşınmaz hukuku skill'i: kitap bölümlerinde soru arama ve soru metni getirme.

Örnekler:
  python3 scripts/ara.py "yer gösterme belgesi komisyon"        # iki kitapta ara
  python3 scripts/ara.py --kitap kentsel "pay satışı rayiç"      # tek kitapta ara
  python3 scripts/ara.py --soru K-46                             # sorunun tam metni
  python3 scripts/ara.py --soru E-Ö4 --soru E-12                 # birden çok soru
  python3 scripts/ara.py --dizin                                 # BAKIM: references/dizin-*.md dosyalarını yeniden yazar

Kimlikler: K-<n> kentsel dönüşüm sorusu (1-219); E-<n> emlak danışmanlığı sorusu (1-50);
E-Ö<n> emlak uygulama örneği (1-20); E-EİDS-<n> EİDS eki (1-16); E-Mevzuat-<harf> mevzuat eki.
Yalnız standart kütüphane kullanır; ağa çıkmaz.
"""
import argparse
import os
import re
import sys

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references')
_TR = str.maketrans({'İ': 'i', 'I': 'ı', 'Ş': 'ş', 'Ğ': 'ğ', 'Ü': 'ü', 'Ö': 'ö', 'Ç': 'ç', 'Â': 'a', 'â': 'a', 'Î': 'i', 'î': 'i', 'Û': 'u', 'û': 'u'})
_DUZ = str.maketrans('çğıöşü', 'cgiosu')


def katla(s):
    """Türkçe küçük harf + aksansız biçim (arama için)."""
    return s.replace('²', '2').translate(_TR).lower().translate(_DUZ)


DURAK = set('mi mu ne nasil icin ile ve veya bir bu su ise da de ki ama hala midir mudur nedir olur olmak var yok '
            'gerekir gerekli zorunda miyim musun misin ben biz bana benim sonra once kadar gibi daha cok en hangi kim'.split())
# sorgu sözcüğü (katlanmış kök) -> kitapta aranacak ek kökler
ESANLAM = {
    'emlakci': ['danisman', 'simsar'], 'komisyon': ['hizmet bedeli', 'ucret'], 'kaparo': ['kapora'], 'kapora': ['kaparo'],
    'muteahhit': ['yuklenici'], 'yuklenici': ['muteahhit'], 'm2': ['metrekare', 'yuzolcum'], 'metrekare': ['m2'],
    'birakti': ['durdu', 'durma', 'yarim'], 'yarida': ['durdu', 'yarim kal'], 'feshed': ['fesih'], 'fesih': ['fesh'],
    'ucte': ['salt cogunluk'], 'cogunluk': ['salt cogunluk'], 'itiraz': ['itiraz'], 'sahibinden': ['malik', 'kimler'],
    'geri': ['iade', 'don'], 'iade': ['geri'], 'devreden': ['saf disi', 'bertaraf'], 'dogrudan': ['devreden cikar', 'saf disi'],
    'rapor': ['tespit'], 'daire': ['bagimsiz bolum'], 'tapu': ['devir'], 'deprem': ['riskli'], 'guclendirme': ['guclendir'],
}


def kokler(sorgu):
    """Sorguyu durak sözcüklerden arındırıp köklere (ilk 5-6 harf) ve eşanlamlılara açar: [(ana, [seçenekler])]."""
    out = []
    for t in re.split(r'[^0-9a-z]+', katla(sorgu)):
        if len(t) < 2 or t in DURAK:
            continue
        kok = t if len(t) <= 5 else t[:max(5, len(t) - 3)]
        sec = [kok]
        for k, v in ESANLAM.items():
            if t.startswith(k) or k.startswith(kok):
                sec += v
        out.append((kok, sec))
    return out


def kimlik(kitap, dosya, baslik):
    m = re.match(r'(\d+)\.\s', baslik)
    no = m.group(1) if m else None
    if kitap == 'kentsel':
        return f'K-{no}' if no else None
    sira = int(dosya[:2])
    if 1 <= sira <= 8:
        return f'E-{no}' if no else None
    if sira == 9:
        return f'E-Ö{no}' if no else None
    if sira == 10:
        m = re.match(r'([A-ZÇĞİÖŞÜ])\.\s', baslik)
        return f'E-Mevzuat-{m.group(1)}' if m else 'E-Mevzuat'
    if sira == 11:
        return f'E-EİDS-{no}' if no else 'E-EİDS-Kaynaklar'
    return None


def sorular():
    """Bütün soruları (kimlik, kitap, bölüm, başlık, dosya, satır, sayfa, metin) olarak verir."""
    out = []
    for kitap in ('emlak', 'kentsel'):
        d = os.path.join(KOK, kitap)
        for dosya in sorted(os.listdir(d)):
            if not dosya.endswith('.md') or dosya.startswith('00'):
                continue
            satirlar = open(os.path.join(d, dosya), encoding='utf-8').read().split('\n')
            bolum = ''
            sayfa = ''
            cur = None
            for i, s in enumerate(satirlar, 1):
                ms = re.search(r'<!-- s\.([^ ]+) ', s)
                if s.startswith('# '):
                    bolum = s[2:].strip()
                    continue
                if s.startswith('## '):
                    if cur:
                        out.append(cur)
                    baslik = s[3:].strip()
                    cur = dict(id=kimlik(kitap, dosya, baslik), kitap=kitap, bolum=bolum, baslik=baslik,
                               dosya=f'{kitap}/{dosya}', satir=i, sayfa=sayfa, govde=[])
                    continue
                if ms:
                    sayfa = ms.group(1)
                    if cur and not cur['govde']:
                        cur['sayfa'] = sayfa
                    if s.strip().startswith('<!-- s.') and s.strip().endswith('-->'):
                        continue
                if cur is not None:
                    cur['govde'].append(s)
            if cur:
                out.append(cur)
    for q in out:
        q['metin'] = '\n'.join(q['govde']).strip()
        del q['govde']
    return out


def alan(q, etiket):
    m = re.search(r'\*\*' + etiket + r':\*\*\s*(.+)', q['metin'])
    if m:
        return m.group(1).strip()
    m = re.search(r'^' + etiket + r':\s*(.+)', q['metin'], re.M)
    return m.group(1).strip() if m else ''


def ara(sorgu, kitap=None, adet=10):
    terimler = kokler(sorgu)
    if not terimler:
        return []
    sonuc = []
    for q in sorular():
        if kitap and q['kitap'] != kitap:
            continue
        b = katla(q['baslik'])
        a = katla(alan(q, 'ANA FİKİR'))
        g = katla(q['metin'])
        puan = 0
        eslesen = 0
        for _, secenekler in terimler:
            n = 0
            for i, t in enumerate(secenekler):
                agirlik = 1.0 if i == 0 else 0.7
                n += agirlik * (b.count(t) * 6 + a.count(t) * 3 + min(g.count(t), 8))
            if n:
                eslesen += 1
            puan += n
        if eslesen == 0:
            continue
        puan *= (eslesen / len(terimler)) ** 2      # bütün terimleri içeren sorular öne
        if q['id'] and q['id'].startswith('E-Mevzuat'):
            puan *= 0.3                               # tam yönetmelik metni her sorguda eşleşir; geri sırala
        sonuc.append((puan, q))
    sonuc.sort(key=lambda x: -x[0])
    return sonuc[:adet]


def kesit(q, sorgu, uzunluk=220):
    g = q['metin'].replace('\n', ' ')
    gk = katla(g)
    for t in [x for _, sec in kokler(sorgu) for x in sec]:
        k = gk.find(t)
        if k >= 0:
            a = max(0, k - 80)
            return ('…' if a else '') + g[a:a + uzunluk].strip() + '…'
    return g[:uzunluk] + '…'


def dizin_uret():
    qs = sorular()
    for kitap, ad, cikti in (('kentsel', "A'dan Z'ye Kentsel Dönüşüm", 'dizin-kentsel.md'),
                             ('emlak', '50 Soruda Emlak Danışmanlığı', 'dizin-emlak.md')):
        s = [f'# Soru dizini: {ad}', '',
             'Bu dosya `python3 scripts/ara.py --dizin` ile üretilir; elle düzenlemeyin.',
             'Sorunun tam metni: `python3 scripts/ara.py --soru <kimlik>`.', '']
        bolum = None
        for q in qs:
            if q['kitap'] != kitap or not q['id']:
                continue
            if q['bolum'] != bolum:
                bolum = q['bolum']
                s += ['', f'## {bolum}', '', f'Dosya: `{q["dosya"]}`', '']
            ana = alan(q, 'ANA FİKİR')
            day = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', alan(q, 'Dayanak'))
            baslik = re.sub(r'^\d+\.\s*', '', q['baslik'])
            satir = f'- **{q["id"]}** (s.{q["sayfa"]}) {baslik}'
            if ana:
                satir += f'\n  - Ana fikir: {ana}'
            if day:
                satir += f'\n  - Dayanak: {day}'
            s.append(satir)
        open(os.path.join(KOK, cikti), 'w', encoding='utf-8').write('\n'.join(s) + '\n')
        print(cikti, sum(1 for q in qs if q['kitap'] == kitap and q['id']), 'kayıt')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('sorgu', nargs='*', help='aranacak sözcükler')
    p.add_argument('--kitap', choices=['emlak', 'kentsel'])
    p.add_argument('--soru', action='append', help='kimlik (K-46, E-12, E-Ö4, E-EİDS-5)')
    p.add_argument('--adet', type=int, default=10)
    p.add_argument('--tam', action='store_true', help='--soru ile uzun mevzuat ekini kısaltmadan bas')
    p.add_argument('--dizin', action='store_true', help='BAKIM: references/dizin-*.md dosyalarını yeniden yazar')
    a = p.parse_args()
    if a.dizin:
        dizin_uret()
        return
    if a.soru:
        qs = {katla(q['id']): q for q in sorular() if q['id']}
        for k in a.soru:
            q = qs.get(katla(k.replace('O', 'Ö') if k.upper().startswith('E-O') else k))
            if not q:
                print(f'Bulunamadı: {k}', file=sys.stderr)
                continue
            metin = q['metin']
            if q['id'].startswith('E-Mevzuat') and len(metin) > 6000 and not a.tam:
                metin = (metin[:3000] + f'\n\n[... kısaltıldı: tam metin {len(metin)} karakter. Madde için: '
                         f'grep -n "MADDE 20 " -A12 references/{q["dosya"]}  ya da  --tam ...]')
            print(f'## [{q["id"]}] {q["baslik"]}\n(Bölüm: {q["bolum"]} | {q["dosya"]}:{q["satir"]} | kitap s.{q["sayfa"]})\n\n{metin}\n')
        return
    if not a.sorgu:
        p.print_help()
        return
    sorgu = ' '.join(a.sorgu)
    bulunan = ara(sorgu, a.kitap, a.adet)
    if not bulunan:
        print('Eşleşme yok. Eşanlamlı sözcük deneyin (ör. müteahhit/yüklenici, komisyon/hizmet bedeli, kapora/kaparo).')
        return
    for puan, q in bulunan:
        print(f'[{q["id"]}] {q["baslik"]}\n    {q["dosya"]}:{q["satir"]} (s.{q["sayfa"]}) puan={puan:.0f}\n    {kesit(q, sorgu)}\n')


if __name__ == '__main__':
    main()
