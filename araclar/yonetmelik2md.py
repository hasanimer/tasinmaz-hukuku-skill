#!/usr/bin/env python3
"""mevzuat.gov.tr yönetmelik PDF'ini (pdftotext -layout çıktısı) Markdown'a çevirir.
Kullanım: yonetmelik2md.py <girdi.txt> <cikti.md> <kaynak_url> <kaynak_tarihi>"""
import re, sys
src, out, url, tarih = sys.argv[1:5]
lines = open(src, encoding='utf-8').read().replace('\f', '\n').split('\n')
paras, buf = [], []
def flush():
    if buf:
        paras.append(re.sub(r'\s+', ' ', ' '.join(buf)).strip()); buf.clear()
for raw in lines:
    s = raw.rstrip()
    t = s.strip()
    if not t or re.fullmatch(r'\d{1,3}', t):
        flush(); continue
    indent = len(s) - len(s.lstrip())
    starts = re.match(r'(MADDE|EK MADDE|GEÇİCİ MADDE|\(\d+\)|[a-zçğıöşü]{1,2}\)|\d+\)|[A-ZÇĞİÖŞÜ]+ BÖLÜM)', t)
    heading = indent >= 5 and not starts and len(t) < 90 and not t.endswith(('.', ',', ';', ':')) and re.match(r'[A-ZÇĞİÖŞÜ]', t)
    if heading or starts or (indent >= 5 and buf and re.search(r'[.:;]$', buf[-1])):
        flush()
    buf.append(t)
flush()
md = [f'# 6306 Sayılı Kanunun Uygulama Yönetmeliği', '',
      f'Resmî konsolide metin: mevzuat.gov.tr, {url}. Kaynak dosya tarihi: {tarih}. '
      'Son işlenen değişiklik: 04.02.2026 (RG 33158). Yargı kararıyla iptal ya da yürütmesi durdurulan hükümler '
      'metinde "(Danıştay ... kararı ile ...)" notuyla gösterilir. Bu dosya resmî metnin otomatik dönüşümüdür; '
      'alıntı ve dilekçe için resmî sayfadaki metni esas al ve kullanmadan önce `resmi_gazete_ara` ile daha yeni değişiklik olup olmadığını denetle. '
      'Ekler (formlar, Ek-1 - Ek-13) bu metinde yoktur; resmî sayfadaki "Ekleri" bağlantısındadır.', '']
for p in paras:
    if re.match(r'(MADDE|EK MADDE|GEÇİCİ MADDE) ', p):
        m = re.match(r'((?:EK |GEÇİCİ )?MADDE \d+(?:/[A-Z])?)\s*[–-]\s*(.*)', p)
        if m:
            md += [f'### {m.group(1)}', '', m.group(2)]; continue
    if re.fullmatch(r'[A-ZÇĞİÖŞÜ]+ BÖLÜM', p):
        md.append(f'## {p}'); continue
    if len(p) < 90 and not re.search(r'[.:;,]$', p) and re.match(r'[A-ZÇĞİÖŞÜ]', p) and not re.match(r'\(', p):
        md.append(f'**{p}**'); continue
    md.append(p)
open(out, 'w', encoding='utf-8').write('\n\n'.join(md).replace('\n\n\n', '\n\n') + '\n')
print(sum(1 for x in md if x.startswith('### ')), 'madde başlığı')
