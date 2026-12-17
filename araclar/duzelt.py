#!/usr/bin/env python3
"""pdf2md sonrası düzeltme: satır genişliği sezgisinin yanlış böldüğü paragrafları birleştirir.
Küçük harfle başlayan ve önceki paragrafı cümle sonu olmadan biten blokları öncekine ekler."""
import os, re, sys, glob
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(KOK, 'skills', 'tasinmaz-hukuku', 'references')
OZEL = ('#', '>', '- ', '|', '<!--', '```', '**ANA FİKİR', 'Dayanak:')
toplam = 0
for f in sorted(glob.glob(os.path.join(REF, 'kentsel', '*.md')) + glob.glob(os.path.join(REF, 'emlak', '*.md'))):
    bloklar = open(f, encoding='utf-8').read().split('\n\n')
    out = []; n = 0
    for b in bloklar:
        s = b.strip()
        if out and s:
            p = out[-1].rstrip()
            duz_p = not p.lstrip().startswith(OZEL[:6]) and '\n' not in p
            if (re.match(r'[a-zçğıöşü]', s) and not re.match(r'[a-zçğıöşü]{1,3}\)', s) and duz_p and not p.startswith(('**ANA FİKİR', 'Dayanak:'))
                    and not re.search(r'[.!?:;…”"»)]\**$', p)):
                out[-1] = p + ' ' + s; n += 1; continue
            if p.startswith('Dayanak:') and not p.endswith('.') and s.startswith('['):
                out[-1] = p + ' ' + s; n += 1; continue
        out.append(b)
    if n:
        open(f, 'w', encoding='utf-8').write('\n\n'.join(out))
        print(os.path.basename(f), n, 'birleştirme')
    toplam += n
print('toplam', toplam)
