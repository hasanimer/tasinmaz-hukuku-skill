#!/usr/bin/env python3
"""pdftohtml -xml çıktısından yapısal Markdown üretir (yalnız stdlib).
Kullanım: pdf2md.py <kitap: emlak|kentsel> <xml> <cikti_dizini> <gorselli_sayfalar_csv>
"""
import sys, re, json, html, os, statistics, unicodedata

book, xml_path, outdir, imgpages = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
IMG = {int(x) for x in imgpages.split(',') if x.strip()}
os.makedirs(outdir, exist_ok=True)

CFG = {
    'emlak': dict(
        skip_pages={2, 3, 4},
        drop_fonts={0, 1}, drop_always=set(),
        h1={7}, h1_running={9}, h2={10},
        quote={12, 13, 14},
        cover={3, 4, 5, 6},
        footer_re=r'Av\. Ali Güvenç Kiraz',
    ),
    'kentsel': dict(
        skip_pages=set(range(2, 8)),
        drop_fonts={0}, drop_always={7},
        h1={5}, h1_running=set(), h2={6},
        quote=set(),
        cover=set(),
        footer_re=r'Av\. Ali Güvenç Kiraz',
    ),
}[book]

raw = open(xml_path, encoding='utf-8').read()
sizes = {}
for m in re.finditer(r'<fontspec id="(\d+)" size="(\d+)"', raw):
    sizes.setdefault(int(m.group(1)), int(m.group(2)))

def conv_inline(s):
    s = re.sub(r'<a href="([^"]*)">(.*?)</a>', lambda m: link(m.group(1), m.group(2)), s)
    s = re.sub(r'<b>(.*?)</b>', lambda m: bold(m.group(1)), s)
    s = re.sub(r'<i>(.*?)</i>', lambda m: ital(m.group(1)), s)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s)

def wrap(t, mark):
    if not t.strip():
        return t
    lead = t[:len(t) - len(t.lstrip())]
    trail = t[len(t.rstrip()):]
    return f'{lead}{mark}{t.strip()}{mark}{trail}'

def bold(t): return wrap(t, '**')
def ital(t): return wrap(t, '*')
def link(u, t):
    plain = re.sub(r'<[^>]+>', '', t)
    if not re.search(r'\w', plain):
        return t
    lead = plain[:len(plain) - len(plain.lstrip())]
    trail = plain[len(plain.rstrip()):]
    return f'{lead}[{plain.strip()}]({html.unescape(u)}){trail}'

pages = []
cur = None
for line in raw.splitlines():
    m = re.match(r'<page number="(\d+)".*?height="(\d+)" width="(\d+)"', line)
    if m:
        cur = dict(n=int(m.group(1)), h=int(m.group(2)), w=int(m.group(3)), els=[])
        pages.append(cur)
        continue
    m = re.match(r'<text top="(-?\d+)" left="(-?\d+)" width="(\d+)" height="(\d+)" font="(\d+)">(.*)</text>', line)
    if m and cur is not None:
        t, l, w, h, f, body = m.groups()
        cur['els'].append(dict(top=int(t), left=int(l), w=int(w), h=int(h), f=int(f), raw=body))

import collections
_d = collections.defaultdict(collections.Counter)
for _pg in pages:
    _es = sorted(_pg['els'], key=lambda e: (e['top'], e['left']))
    _last = {}
    for e in _es:
        f = e['f']
        if f in _last and 8 < e['top'] - _last[f] < 40:
            _d[f][e['top'] - _last[f]] += 1
        if f not in _last or e['top'] != _last[f]:
            _last[f] = e['top']
PITCH = {f: c.most_common(1)[0][0] for f, c in _d.items()}
RIGHT = max((e['left'] + e['w']) for _pg in pages for e in _pg['els'] if e['top'] < _pg['h'] * 0.9)

def slug(s):
    tr = str.maketrans('çğıöşüÇĞİÖŞÜâîûÂÎÛ', 'cgiosuCGIOSUaiuAIU')
    s = s.translate(tr)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s[:60].strip('-')

def tidy(s):
    s = re.sub(r'\*\*\s*\*\*', ' ', s)          # komşu kalın parçaları birleştir
    s = re.sub(r'\]\(([^)]+)\)\s*\[([^\]]*)\]\(\1\)', r' \2](\1)', s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r' ([,.;:!?])', r'\1', s)
    return s.strip()

chunks = []      # dict(title, lines[], pdf_pages set, table_pages set, img_pages set)
cur_chunk = None
last_running = None

def new_chunk(title):
    global cur_chunk
    cur_chunk = dict(title=title, out=[], pdf=set(), tables=set(), imgs=set())
    chunks.append(cur_chunk)

new_chunk('Ön kısım')

for pg in pages:
    n = pg['n']
    if n in CFG['skip_pages']:
        continue
    els = pg['els']
    # basılı sayfa numarası
    printed = None
    body = []
    for e in els:
        txt = re.sub(r'<[^>]+>', '', e['raw']).strip()
        if e['top'] > pg['h'] * 0.92:
            if re.fullmatch(r'[0-9ivxlc]+', txt):
                printed = txt
            continue
        if e['f'] in CFG['drop_fonts'] and (e['top'] < pg['h'] * 0.07 or e['top'] > pg['h'] * 0.92):
            continue
        if not txt or e['f'] in CFG['drop_always']:
            continue
        body.append(e)
    if not body and n not in IMG:
        continue
    # satırlara grupla
    body.sort(key=lambda e: (e['top'], e['left']))
    lines = []
    for e in body:
        if lines and abs(e['top'] - lines[-1]['top']) <= 4 and e['left'] >= lines[-1]['els'][-1]['left']:
            lines[-1]['els'].append(e)
        else:
            lines.append(dict(top=e['top'], els=[e]))
    blocks = []   # (kind, text)
    para = None
    prev = None
    page_has_table = False
    for ln in lines:
        es = sorted(ln['els'], key=lambda e: e['left'])
        f0 = es[0]['f']
        # tablo satırı: öğeler arasında geniş yatay boşluk
        gaps = [es[i + 1]['left'] - (es[i]['left'] + es[i]['w']) for i in range(len(es) - 1)]
        is_table = any(g > 22 for g in gaps) or (es[0]['left'] > 99 and sizes.get(f0, 0) <= 14 and book == 'kentsel' and f0 not in (15, 16))
        if f0 in CFG['h1']:
            kind = 'h1'
        elif f0 in CFG['h1_running']:
            kind = 'run'
        elif f0 in CFG['h2']:
            kind = 'h2'
        elif f0 in CFG['cover']:
            kind = 'cover'
        elif is_table:
            kind = 'table'
        elif f0 in CFG['quote']:
            kind = 'quote'
        else:
            kind = 'p'
        if kind == 'table':
            page_has_table = True
            cells = []
            cellbuf = conv_inline(es[0]['raw'])
            for i, g in enumerate(gaps):
                nxt = conv_inline(es[i + 1]['raw'])
                if g > 22:
                    cells.append(cellbuf); cellbuf = nxt
                else:
                    cellbuf += nxt
            cells.append(cellbuf)
            text = f'[x={es[0]["left"]}] ' + ' ¦ '.join(tidy(c) for c in cells)
        else:
            text = ''.join(conv_inline(e['raw']) for e in es)
        gap = (ln['top'] - prev['top']) if prev else 999
        h = max(e['h'] for e in es)
        pitch = PITCH.get(f0, int(h * 1.25))
        def role(f):
            if book == 'kentsel':
                return 'd' if f in (15, 16) else 'a' if f in (9, 10) else 'b'
            return 'b'
        plain = re.sub(r'[*\[\]]', '', text).strip()
        first_w = (len(plain.split(' ')[0]) + 1) * (sum(e['w'] for e in es) / max(1, len(plain)))
        LABEL = r'(YARGI KARARI|KISA ÖRNEK|ÖRNEK|Kararın İlkesi|Bu soru bakımından|UYGULAMA|Uygulama sonucu|SONUÇ|DİKKAT|NOT|MADDE \d+|EK MADDE|GEÇİCİ MADDE|Dayanak|ANA FİKİR)\b'
        same = False
        if prev is not None and prev['kind'] == kind:
            if kind in ('h1', 'h2', 'run', 'cover'):
                same = gap < h * 2.2
            elif kind in ('p', 'quote'):
                same = gap <= pitch + 4
                if role(f0) != role(prev['f']):
                    same = False
                if same and plain.startswith('•'):
                    same = False
                if same and re.match(LABEL, plain):
                    same = False
                if same and prev['plain'] in ('YARGI KARARI',):
                    same = False
                # önceki satır kısa bittiyse ve bu satırın ilk sözcüğü oraya sığardıysa: yeni paragraf
                if same and prev['right'] + first_w < RIGHT - 12 and not prev['bullet_cont']:
                    same = False
                # kalın girişli yeni paragraf (kentsel)
                if same and book == 'kentsel' and f0 == 11 and es[0]['left'] <= 99 and prev['f'] != 11:
                    same = False
        if same:
            blocks[-1][1] += ' ' + text if kind != 'table' else '\n' + text
        else:
            blocks.append([kind, text])
        prev = dict(top=ln['top'], kind=kind, f=es[-1]['f'], right=es[-1]['left'] + es[-1]['w'], plain=plain, bullet_cont=False)
    # bloklari yaz
    wrote_marker = False
    def marker():
        global_marker = f'<!-- s.{printed or "?"} (pdf {n}) -->'
        cur_chunk['out'].append(global_marker)
    table_buf = []
    def flush_table():
        if table_buf:
            cur_chunk['out'].append('<!-- TABLO-HAM: aşağıdaki satırlar PDF sayfasına bakılarak Markdown tablosuna çevrilecek -->\n```\n' + '\n'.join(table_buf) + '\n```')
            table_buf.clear()
    for kind, text in blocks:
        text = tidy(text) if kind != 'table' else text
        if kind == 'run' and book == 'emlak' and n >= 75:
            flush_table()
            if not wrote_marker:
                marker(); wrote_marker = True
            cur_chunk['out'].append('## ' + re.sub(r'\*\*', '', text))
            continue
        if kind == 'run':
            if text != last_running:
                last_running = text
                flush_table()
                new_chunk(text)
                cur_chunk['out'].append('# ' + re.sub(r'\*\*', '', text))
            continue
        if kind == 'h1':
            flush_table()
            t = re.sub(r'\*\*', '', text)
            if book == 'emlak':
                if n < 75:
                    continue            # ara kapak; koşan başlık zaten bölümü açıyor
                if re.match(r'^[IVX]+\. ', t):
                    new_chunk(t); cur_chunk['out'].append(f'# {t}')
                else:
                    if not wrote_marker:
                        marker(); wrote_marker = True
                    cur_chunk['out'].append(f'## {t}')
                continue
            new_chunk(t)
            cur_chunk['out'].append(f'# {t}')
            continue
        if not wrote_marker:
            marker(); wrote_marker = True
        if kind == 'table':
            table_buf.append(text); continue
        flush_table()
        if kind == 'h2':
            cur_chunk['out'].append('## ' + re.sub(r'\*\*', '', text))
        elif kind == 'cover':
            cur_chunk['out'].append('**' + re.sub(r'\*\*', '', text) + '**')
        elif kind == 'quote':
            cur_chunk['out'].append('> ' + text)
        else:
            if text.startswith('•'):
                text = '- ' + text[1:].strip()
            if re.fullmatch(r'\*\*CEVAP\*\*', text):
                continue
            cur_chunk['out'].append(text)
    flush_table()
    if not wrote_marker:
        marker()
    cur_chunk['pdf'].add(n)
    if page_has_table:
        cur_chunk['tables'].add(n)
    if n in IMG:
        cur_chunk['imgs'].add(n)
        cur_chunk['out'].append(f'<!-- ŞEKİL: pdf sayfa {n} bir görsel içeriyor; görseldeki bilgi metne/tabloya dökülecek -->')

manifest = []
i = 0
for c in chunks:
    if not c['out']:
        continue
    name = f'{i:02d}-{slug(c["title"]) or "bolum"}.md'
    o = c['out']; merged = []
    k = 0
    while k < len(o):
        b = o[k]
        if (b.startswith('<!-- s.') and merged and k + 1 < len(o)
                and not merged[-1].startswith(('#', '<!--', '>', '- ', '```'))
                and not re.search(r'[.!?:;”"»)\]]\**$', merged[-1])
                and re.match(r'[a-zçğıöşü(]', o[k + 1])):
            merged[-1] = merged[-1] + ' ' + b + ' ' + o[k + 1]
            k += 2; continue
        merged.append(b); k += 1
    parts = []
    for b in merged:
        if parts and b.startswith('- ') and parts[-1].split('\n')[-1].startswith('- '):
            parts[-1] += '\n' + b
        else:
            parts.append(b)
    text = '\n\n'.join(parts)
    open(os.path.join(outdir, name), 'w', encoding='utf-8').write(text + '\n')
    manifest.append(dict(file=name, title=c['title'], pdf_pages=sorted(c['pdf']), table_pages=sorted(c['tables']), image_pages=sorted(c['imgs']), chars=len(text)))
    i += 1
json.dump(manifest, open(os.path.join(outdir, '_manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for m in manifest:
    print(m['file'], 'pdf', m['pdf_pages'][0] if m['pdf_pages'] else '-', '..', m['pdf_pages'][-1] if m['pdf_pages'] else '-', 'tbl', len(m['table_pages']), 'img', len(m['image_pages']), m['chars'])
