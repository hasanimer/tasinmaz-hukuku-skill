#!/usr/bin/env python3
"""Bölüm dosyalarını kitap başına tek Markdown dosyasında birleştirir (kaynak/ altına)."""
import os, re
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(KOK, 'skills', 'tasinmaz-hukuku', 'references')
KITAPLAR = [
    ('emlak', '50-soruda-emlak-danismanligi.md', 'Yargı Kararları Işığında 50 Soruda Emlak Danışmanlığı'),
    ('kentsel', 'adan-zye-kentsel-donusum.md', 'A’dan Z’ye Kentsel Dönüşüm: Pratik Bilgiler'),
]
for kitap, cikti, ad in KITAPLAR:
    d = os.path.join(REF, kitap)
    parcalar, icindekiler = [], []
    for f in sorted(os.listdir(d)):
        if not f.endswith('.md'):
            continue
        t = open(os.path.join(d, f), encoding='utf-8').read().strip()
        parcalar.append(t)
        for s in t.split('\n'):
            if s.startswith('# '):
                icindekiler.append(f'- **{s[2:].strip()}**')
            elif s.startswith('## '):
                icindekiler.append(f'  - {s[3:].strip()}')
    bas = [f'---', f'title: "{ad}"', 'author: "Av. Ali Güvenç Kiraz"',
           'not: "PDF aslından otomatik dönüştürülmüştür; sayfa işaretleri <!-- s.N --> yorumlarındadır. Görsel kartlar > Şekil bloklarına dökülmüştür. Eser sahibi Av. Ali Güvenç Kiraz’ın 17.12.2026 tarihli izniyle ticari amaç gütmeden, ücretsiz ve kaynak gösterilerek paylaşılmaktadır."',
           '---', '', '## İçindekiler', ''] + icindekiler + ['']
    open(os.path.join(KOK, 'kaynak', cikti), 'w', encoding='utf-8').write('\n'.join(bas) + '\n' + '\n\n'.join(parcalar) + '\n')
    print(cikti, sum(len(p) for p in parcalar), 'karakter')
