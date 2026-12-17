#!/usr/bin/env python3
"""mevzuat.gov.tr yönetmelik çıktısını (pdftotext -layout veya --html iframe) Markdown'a çevirir.

Kullanım:
  yonetmelik2md.py <girdi> <cikti.md> <kaynak_url> <kaynak_tarihi>
                   [--baslik "..."] [--son-degisiklik "..."] [--ek-not "..."] [--html]
"""
import argparse
import html
import re


def parse_layout_text(src):
    lines = open(src, encoding='utf-8').read().replace('\f', '\n').split('\n')
    paras, buf = [], []

    def flush():
        if buf:
            paras.append(re.sub(r'\s+', ' ', ' '.join(buf)).strip())
            buf.clear()

    for raw in lines:
        s = raw.rstrip()
        t = s.strip()
        if not t or re.fullmatch(r'\d{1,3}', t):
            flush()
            continue
        indent = len(s) - len(s.lstrip())
        starts = re.match(r'(MADDE|EK MADDE|GEÇİCİ MADDE|\(\d+\)|[a-zçğıöşü]{1,2}\)|\d+\)|[A-ZÇĞİÖŞÜ]+ BÖLÜM)', t)
        heading = (
            indent >= 5
            and not starts
            and len(t) < 90
            and not t.endswith(('.', ',', ';', ':'))
            and re.match(r'[A-ZÇĞİÖŞÜ]', t)
        )
        if heading or starts or (indent >= 5 and buf and re.search(r'[.:;]$', buf[-1])):
            flush()
        buf.append(t)
    flush()
    return paras


def parse_mevzuat_html(src):
    raw = open(src, encoding='utf-8', errors='replace').read()
    m = re.search(r'id=["\']section-to-print["\'][^>]*>(.*)', raw, flags=re.S | re.I)
    body = m.group(1) if m else raw
    body = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', body, flags=re.S | re.I)
    paras = []
    for p in re.findall(r'<p\b[^>]*>(.*?)</p>', body, flags=re.S | re.I):
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p))).strip()
        if t and t != 'Ekleri için tıklayınız':
            paras.append(t)
    return paras


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src', help='pdftotext -layout metin dosyası veya --html ile mevzuat.gov.tr iframe HTML')
    ap.add_argument('out', help='çıktı Markdown dosyası')
    ap.add_argument('url', help='resmî mevzuat.gov.tr URL')
    ap.add_argument('tarih', help='kaynak dosya veya indirme tarihi (GG.AA.YYYY)')
    ap.add_argument('--baslik', default='6306 Sayılı Kanunun Uygulama Yönetmeliği')
    ap.add_argument('--son-degisiklik', default='04.02.2026 (RG 33158)')
    ap.add_argument(
        '--ek-not',
        default='Ekler (formlar) bu metinde yoktur; resmî sayfadaki "Ekleri" bağlantısındadır.',
    )
    ap.add_argument('--html', action='store_true', help='girdiyi mevzuat.gov.tr HTML olarak ayrıştır')
    a = ap.parse_args()

    paras = parse_mevzuat_html(a.src) if a.html else parse_layout_text(a.src)
    md = [
        f'# {a.baslik}',
        '',
        f'Resmî konsolide metin: mevzuat.gov.tr, {a.url}. Kaynak tarihi: {a.tarih}. '
        f'Son işlenen değişiklik: {a.son_degisiklik}. Yargı kararıyla iptal ya da yürütmesi durdurulan hükümler '
        'metinde "(Danıştay ... kararı ile ...)" notuyla gösterilir. Bu dosya resmî metnin otomatik dönüşümüdür; '
        'alıntı ve dilekçe için resmî sayfadaki metni esas al ve kullanmadan önce `resmi_gazete_ara` ile daha yeni '
        f'değişiklik olup olmadığını denetle. {a.ek_not}'.strip(),
        '',
    ]
    for p in paras:
        if re.match(r'(MADDE|EK MADDE|GEÇİCİ MADDE)\s+\d', p):
            m = re.match(r'((?:EK |GEÇİCİ )?MADDE \d+(?:\s*/\s*[A-Z])?)\s*(?:[–—-]\s*|(?=\())(.*)', p)
            if m:
                baslik_m = re.sub(r'\s*/\s*', '/', m.group(1).strip())
                md += [f'### {baslik_m}', m.group(2).strip()] if m.group(2).strip() else [f'### {baslik_m}']
                continue
        if re.fullmatch(r'[A-ZÇĞİÖŞÜ]+ BÖLÜM', p):
            md.append(f'## {p}')
            continue
        if len(p) < 90 and not re.search(r'[.:;,]$', p) and re.match(r'[A-ZÇĞİÖŞÜ]', p) and not re.match(r'\(', p):
            md.append(f'**{p}**')
            continue
        md.append(p)
    out_text = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(md)).strip() + '\n'
    open(a.out, 'w', encoding='utf-8').write(out_text)
    print(a.out, sum(1 for x in md if x.startswith('### ')), 'madde başlığı')


if __name__ == '__main__':
    main()
